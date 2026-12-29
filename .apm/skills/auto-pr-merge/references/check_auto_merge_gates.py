#!/usr/bin/env python3
"""Layer 1 deterministic Checker for auto-pr-merge 1.6.

Checks the production-line cap, Continuous Integration (CI) results when a
checks JSON file is supplied, waiver validity, and Maker agent is not Checker
agent when both agent identities are supplied. A matching GitHub login alone
is not proof that Maker and Checker are the same agent.
At least one check must exist, and every check that ran must be green.
A missing CI category is reported and does not make the lane Red. A
missing config file uses defaults. A changed workflow, CODEOWNERS, config,
security, guardrail, migration, or trading file does not by itself make
the lane Red. Copy this starter into the consuming repository as
scripts/check_auto_merge_gates.py.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import os
import subprocess
import sys
from datetime import date
from pathlib import Path
from typing import Any

from check_security_waivers import load_yaml, validate_waiver


DEFAULT_CAP = 800
DEFAULT_EXCLUDES = (
    "tests/**",
    "test_*.py",
    "**/test_*.py",
    "package-lock.json",
    "**/package-lock.json",
    "pnpm-lock.yaml",
    "**/pnpm-lock.yaml",
    "yarn.lock",
    "**/yarn.lock",
    "poetry.lock",
    "**/poetry.lock",
    "uv.lock",
    "**/uv.lock",
    "Cargo.lock",
    "**/Cargo.lock",
    "go.sum",
    "**/go.sum",
    "*.generated.*",
    "**/*.generated.*",
    "generated/**",
    "**/generated/**",
    "docs/**",
    "*.md",
    "**/*.md",
)
DEFAULT_YELLOW_MANIFESTS = (
    "package.json",
    "**/package.json",
    "pyproject.toml",
    "**/pyproject.toml",
    "requirements.txt",
    "**/requirements.txt",
    "requirements*.txt",
    "**/requirements*.txt",
)
DEFAULT_REQUIRED_CI_CATEGORIES = {
    "lint_and_types": [
        "lint-and-types",
        "Lint and type-check",
        "lint and type check",
        "lint",
        "type-check",
        "typecheck",
    ],
    "tests_and_guardrails": [
        "guardrails-and-tests",
        "Tests",
        "tests",
        "test",
        "unit tests",
    ],
    "security": [
        "security",
        "Security",
        "secrets",
        "dependency scan",
    ],
}


def git(*args: str) -> str:
    """Run a git command and return stdout."""
    result = subprocess.run(["git", *args], capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise SystemExit(result.stderr.strip() or "git command failed")
    return result.stdout


def merge_base_diff_args(base_sha: str, head_sha: str) -> list[str]:
    """Return git diff arguments that use the merge-base of two commits."""
    return [f"{base_sha}...{head_sha}"]


def path_matches(path: str, patterns: list[str]) -> bool:
    """Return True when a path matches any glob, including root-level files.

    Python fnmatch does not treat `**/*.md` as a match for `README.md`.
    A leading `**/` is therefore also tried without that prefix.
    """
    normalized = path.replace("\\", "/")
    if normalized.startswith("./"):
        normalized = normalized[2:]
    basename = normalized.rsplit("/", 1)[-1]
    for pattern in patterns:
        candidates = [pattern]
        if pattern.startswith("**/"):
            candidates.append(pattern[3:])
        for candidate in candidates:
            if fnmatch.fnmatch(normalized, candidate) or fnmatch.fnmatch(basename, candidate):
                return True
            if candidate.endswith("/**"):
                prefix = candidate[:-3]
                if normalized == prefix or normalized.startswith(prefix + "/"):
                    return True
    return False


def changed_files(base_sha: str, head_sha: str) -> list[str]:
    """List files changed on the pull request relative to the merge-base."""
    output = git("diff", "--name-only", *merge_base_diff_args(base_sha, head_sha))
    return [line for line in output.splitlines() if line]


def production_line_count(base_sha: str, head_sha: str, excludes: list[str]) -> int:
    """Count added plus deleted production lines from the merge-base diff."""
    output = git("diff", "--numstat", *merge_base_diff_args(base_sha, head_sha))
    total = 0
    for line in output.splitlines():
        parts = line.split("\t")
        if len(parts) != 3:
            continue
        added, deleted, path = parts
        if added == "-" or deleted == "-":
            continue
        if path_matches(path, excludes):
            continue
        total += int(added) + int(deleted)
    return total


def classify_lane(
    production_lines: int,
    cap: int,
    yellow_hit: bool,
) -> str:
    """Return green or yellow. Path changes alone do not make the lane Red."""
    if yellow_hit:
        return "yellow"
    if cap > 0 and production_lines > cap:
        return "yellow"
    return "green"


def yellow_manifests_from_config(config: dict[str, Any]) -> list[str]:
    """Return dependency manifest globs that mark a pull request Yellow."""
    yellow_rules = config.get("yellow_rules") or {}
    if isinstance(yellow_rules, dict):
        manifests = yellow_rules.get("dependency_manifests")
        if isinstance(manifests, list) and manifests:
            return [str(item) for item in manifests]
    return list(DEFAULT_YELLOW_MANIFESTS)


def detect_yellow(
    files: list[str],
    production_lines: int,
    cap: int,
    yellow_manifests: list[str],
) -> bool:
    """Return True when the pull request is Yellow before Red overrides."""
    if cap > 0 and production_lines > cap:
        return True
    return any(path_matches(path, yellow_manifests) for path in files)


SUCCESS_CONCLUSIONS = {"success", "pass", "passed"}
PASSING_CONCLUSIONS = SUCCESS_CONCLUSIONS | {"skipped", "neutral"}
RUNNING_STATUSES = {"queued", "in_progress", "pending", "waiting", "requested"}
DEFAULT_OWN_CHECK_NAME = "triage"


def is_own_triage_check(item: dict[str, Any], own_check_name: str) -> bool:
    """Return True only for the triage job's own check run.

    The name must match exactly. A different failing check is never excluded.
    """
    if not own_check_name:
        return False
    return str(item.get("name") or "") == own_check_name


def check_status(item: dict[str, Any]) -> str:
    """Return the check status, defaulting a concluded check to completed."""
    status = str(item.get("status") or "").lower()
    if status:
        return status
    if item.get("conclusion") or item.get("state"):
        return "completed"
    return ""


def evaluate_ci_runs(
    checks: list[dict[str, Any]],
    own_check_name: str = "",
) -> tuple[list[str], list[str]]:
    """Return CI failures and still-running check names.

    Skipped and neutral conclusions do not fail. At least one remaining check
    must have succeeded. The triage job's own check is ignored and never counts
    as that success. A completed check with no conclusion is a failure.
    """
    visible = [item for item in checks if not is_own_triage_check(item, own_check_name)]
    if not visible:
        return ["repository has zero CI checks"], []
    failures: list[str] = []
    pending: list[str] = []
    successes = 0
    for item in visible:
        name = str(item.get("name") or "") or "(unnamed)"
        status = check_status(item)
        conclusion = str(item.get("conclusion") or item.get("state") or "").lower()
        if status in RUNNING_STATUSES:
            pending.append(name)
            continue
        if conclusion in SUCCESS_CONCLUSIONS:
            successes += 1
            continue
        if conclusion in {"skipped", "neutral"}:
            continue
        failures.append(f"CI check {name} is {conclusion or 'missing'}")
    if not failures and not pending and successes == 0:
        failures.append("no CI check succeeded")
    return failures, pending


def check_ci_runs(checks: list[dict[str, Any]], own_check_name: str = "") -> list[str]:
    """Return failures when checks failed, none succeeded, or the list is empty."""
    failures, _pending = evaluate_ci_runs(checks, own_check_name)
    return failures


def missing_ci_categories(checks: list[dict[str, Any]], required: dict[str, list[str]]) -> list[str]:
    """Return expected CI categories that no check name covers.

    Check names are matched case-insensitively. Names listed for one category
    are accepted aliases. A naming difference is not a missing category.
    """
    by_name = {str(item.get("name") or "").lower() for item in checks}
    missing: list[str] = []
    for category, names in required.items():
        if not names:
            missing.append(category)
            continue
        if not any(name.lower() in by_name for name in names):
            missing.append(category)
    return missing


def identities_collide(maker: str, checker: str) -> bool:
    """Return True when two supplied agent identities are the same.

    GitHub logins are not agent identities. A matching GitHub login alone is
    not proof that Maker and Checker are the same agent.
    """
    left = maker.strip().lower()
    right = checker.strip().lower()
    return bool(left) and bool(right) and left == right


def github_logins_match(maker: str, checker: str) -> bool:
    """Return True when GitHub logins match. This is not a Maker-Checker failure."""
    return identities_collide(maker, checker)


KNOWN_CAP_KEYS = ("max_prod_changed_lines", "production_line_cap")
UNKNOWN_CAP_KEYS = ("max_changed_lines", "max_lines", "prod_cap", "production_cap", "line_cap")


def parse_cap_value(raw: Any) -> int:
    """Return a validated cap integer. 0 disables the cap."""
    if isinstance(raw, bool) or not isinstance(raw, int):
        raise ValueError(f"cap must be an integer, got {raw!r}")
    if raw < 0:
        raise ValueError(f"cap must be 0 or greater, got {raw}")
    return raw


def read_cap(config: dict[str, Any]) -> int:
    """Read max_prod_changed_lines from config. Fail closed on a bad cap key."""
    for section_name in ("limits", "cap"):
        section = config.get(section_name)
        if isinstance(section, dict):
            unknown = [key for key in section if key not in KNOWN_CAP_KEYS]
            if unknown:
                raise ValueError(f"unrecognized cap key {unknown[0]} in {section_name}")
            for key in KNOWN_CAP_KEYS:
                if key in section:
                    return parse_cap_value(section[key])
    for key in UNKNOWN_CAP_KEYS:
        if key in config and "max_prod_changed_lines" not in config:
            raise ValueError(f"unrecognized cap key {key}")
    if "max_prod_changed_lines" in config:
        return parse_cap_value(config["max_prod_changed_lines"])
    if "production_line_cap" in config:
        return parse_cap_value(config["production_line_cap"])
    return DEFAULT_CAP


def load_checks(path: Path) -> list[dict[str, Any]]:
    """Load check objects from a checks JSON file."""
    payload = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(payload, list):
        checks = payload
    elif isinstance(payload, dict):
        checks = payload.get("check_runs", payload.get("checks"))
    else:
        raise ValueError("checks JSON must be a list or an object")
    if not isinstance(checks, list) or any(not isinstance(item, dict) for item in checks):
        raise ValueError("checks JSON must contain a list of check objects")
    return checks


def emit_red(message: str, cap: int = DEFAULT_CAP) -> int:
    """Print a structured Red-lane failure and return exit code 1."""
    print("production_lines=0")
    print(f"cap={cap}")
    print("lane=red")
    print("deterministic Checker failed:")
    print(f"- {message}")
    return 1


def apply_label(pr_number: str, lane: str, labels: dict[str, str]) -> None:
    """Replace traffic-light labels on the pull request."""
    wanted = labels.get(lane, f"merge:{lane}")
    for key in ("green", "yellow", "red", "pending"):
        name = labels.get(key, f"merge:{key}")
        subprocess.run(
            ["gh", "pr", "edit", pr_number, "--remove-label", name],
            capture_output=True,
            text=True,
            check=False,
        )
    subprocess.run(
        ["gh", "pr", "edit", pr_number, "--add-label", wanted],
        capture_output=True,
        text=True,
        check=False,
    )


def main(argv: list[str] | None = None) -> int:
    """Run the Layer 1 Checker. Yellow and Red return 1 until the lane is Green."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default=".github/auto-merge.yml")
    parser.add_argument("--base", default=os.environ.get("BASE_SHA", ""))
    parser.add_argument("--head", default=os.environ.get("HEAD_SHA", "HEAD"))
    parser.add_argument("--checks-json", default=None)
    parser.add_argument("--maker", default=os.environ.get("MAKER", ""))
    parser.add_argument("--checker", default=os.environ.get("CHECKER", ""))
    parser.add_argument("--maker-agent", default=os.environ.get("MAKER_AGENT", ""))
    parser.add_argument("--checker-agent", default=os.environ.get("CHECKER_AGENT", ""))
    parser.add_argument(
        "--own-check-name",
        default=os.environ.get("OWN_CHECK_NAME", ""),
        help="Exact name of the triage job's own check run. That check is ignored.",
    )
    parser.add_argument("--apply-label", action="store_true")
    parser.add_argument("--today", default=None)
    args = parser.parse_args(argv)

    if not args.base:
        print("BASE_SHA or --base is required", file=sys.stderr)
        return 2

    config_path = Path(args.config)
    if config_path.exists():
        try:
            config = load_yaml(config_path)
            cap = read_cap(config)
        except (OSError, SystemExit, ValueError, TypeError) as exc:
            return emit_red(f"could not read config file {args.config}: {exc}")
    else:
        config = {}
        cap = DEFAULT_CAP
    excludes = list(config.get("exclude_from_production_count") or DEFAULT_EXCLUDES)
    files = changed_files(args.base, args.head)
    lines = production_line_count(args.base, args.head, excludes)
    yellow_hit = detect_yellow(files, lines, cap, yellow_manifests_from_config(config))
    lane = classify_lane(lines, cap, yellow_hit)

    failures: list[str] = []
    if identities_collide(args.maker_agent, args.checker_agent):
        failures.append("Maker-Checker violation: Maker agent and Checker agent are the same")
        lane = "red"

    waiver_file = Path(str((config.get("waivers") or {}).get("file") or ".security/waivers.yml"))
    today = date.fromisoformat(args.today) if args.today else date.today()
    if waiver_file.exists():
        loaded = load_yaml(waiver_file)
        for waiver in loaded.get("waivers") or []:
            waiver_problems = validate_waiver(waiver, today)
            failures.extend(waiver_problems)
            if waiver_problems:
                lane = "red"

    missing: list[str] = []
    pending: list[str] = []
    if args.checks_json:
        try:
            checks = load_checks(Path(args.checks_json))
        except (OSError, json.JSONDecodeError, ValueError, TypeError) as exc:
            return emit_red(f"could not read checks JSON {args.checks_json}: {exc}", cap)
        required = config.get("required_ci_categories") or DEFAULT_REQUIRED_CI_CATEGORIES
        own_check_name = args.own_check_name
        ci_failures, pending = evaluate_ci_runs(checks, own_check_name)
        failures.extend(ci_failures)
        if ci_failures:
            lane = "red"
        elif pending and lane != "red":
            lane = "pending"
        visible = [item for item in checks if not is_own_triage_check(item, own_check_name)]
        if visible:
            missing = missing_ci_categories(visible, required)

    print(f"production_lines={lines}")
    print(f"cap={cap}")
    print(f"lane={lane}")
    if github_logins_match(args.maker, args.checker):
        print("github_login_match=true")
        print("matching GitHub login is not proof that Maker and Checker are the same agent")
    if args.checks_json:
        print(f"missing_ci_categories={','.join(missing)}")
        for category in missing:
            print(f"missing CI category: {category}")

    if args.apply_label:
        pr_number = os.environ.get("PR_NUMBER", "")
        if pr_number:
            apply_label(pr_number, lane, config.get("labels") or {})

    if failures:
        print("deterministic Checker failed:")
        for item in failures:
            print(f"- {item}")
        return 1
    if lane == "pending":
        print("checks still running; do not merge yet")
        for name in pending:
            print(f"- pending CI check: {name}")
        return 1
    if lane != "green":
        print(f"lane {lane} is not auto-merge eligible")
        return 1
    print("deterministic Checker passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
