#!/usr/bin/env python3
"""Layer 1 deterministic Checker for auto-pr-merge 1.2.

Checks traffic-light paths, the production-line cap, required Continuous
Integration (CI) categories when a checks JSON file is supplied, waiver
validity, and Maker is not Checker. Copy this starter into the consuming
repository as scripts/check_auto_merge_gates.py.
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


DEFAULT_EXCLUDES = (
    "tests/**",
    "**/package-lock.json",
    "**/pnpm-lock.yaml",
    "**/yarn.lock",
    "**/poetry.lock",
    "**/Cargo.lock",
    "**/go.sum",
    "**/*.generated.*",
    "**/generated/**",
    "docs/**",
    "**/*.md",
)


def git(*args: str) -> str:
    """Run a git command and return stdout.

    Args:
        args: Git arguments.

    Returns:
        Standard output text.
    """
    result = subprocess.run(["git", *args], capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise SystemExit(result.stderr.strip() or "git command failed")
    return result.stdout


def path_matches(path: str, patterns: list[str]) -> bool:
    """Return True when a path matches any glob.

    Args:
        path: Repository-relative path.
        patterns: Glob patterns.

    Returns:
        Whether any pattern matches.
    """
    normalized = path.replace("\\", "/")
    for pattern in patterns:
        if fnmatch.fnmatch(normalized, pattern) or fnmatch.fnmatch(normalized, pattern.rstrip("/")):
            return True
        if pattern.endswith("/**") and (
            normalized == pattern[:-3] or normalized.startswith(pattern[:-2])
        ):
            return True
    return False


def changed_files(base_sha: str, head_sha: str) -> list[str]:
    """List files changed between two commits.

    Args:
        base_sha: Base commit.
        head_sha: Head commit.

    Returns:
        Changed paths.
    """
    output = git("diff", "--name-only", base_sha, head_sha)
    return [line for line in output.splitlines() if line]


def production_line_count(base_sha: str, head_sha: str, excludes: list[str]) -> int:
    """Count added plus deleted production lines.

    Args:
        base_sha: Base commit.
        head_sha: Head commit.
        excludes: Globs that do not count toward the production cap.

    Returns:
        Changed production line count.
    """
    output = git("diff", "--numstat", base_sha, head_sha)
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
    files: list[str],
    production_lines: int,
    cap: int,
    red_paths: list[str],
    yellow_hit: bool,
) -> str:
    """Return green, yellow, or red.

    Args:
        files: Changed paths.
        production_lines: Counted production lines.
        cap: Configured cap. 0 disables the cap.
        red_paths: Protected path globs.
        yellow_hit: True when a Yellow rule already fired.

    Returns:
        Lane name.
    """
    if any(path_matches(path, red_paths) for path in files):
        return "red"
    if yellow_hit:
        return "yellow"
    if cap > 0 and production_lines > cap:
        return "yellow"
    return "green"


def check_ci_categories(checks: list[dict[str, Any]], required: dict[str, list[str]]) -> list[str]:
    """Return missing or failing CI category problems.

    Args:
        checks: Check objects with name and conclusion.
        required: Category name to required check names.

    Returns:
        Failure messages.
    """
    by_name = {str(item.get("name")): str(item.get("conclusion") or item.get("state") or "") for item in checks}
    failures: list[str] = []
    if not required:
        failures.append("required CI categories are empty")
        return failures
    for category, names in required.items():
        if not names:
            failures.append(f"CI category {category} has no check names")
            continue
        present = [name for name in names if name in by_name]
        if not present:
            failures.append(f"CI category {category} is missing")
            continue
        for name in names:
            conclusion = by_name.get(name, "")
            if conclusion.lower() not in {"success", "pass", "passed"}:
                failures.append(f"CI check {name} in category {category} is {conclusion or 'missing'}")
    return failures


def apply_label(pr_number: str, lane: str, labels: dict[str, str]) -> None:
    """Replace traffic-light labels on the pull request.

    Args:
        pr_number: Pull request number.
        lane: green, yellow, or red.
        labels: Configured label names.
    """
    wanted = labels.get(lane, f"merge:{lane}")
    for key in ("green", "yellow", "red"):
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
    """Run the Layer 1 Checker.

    Args:
        argv: Optional argument list.

    Returns:
        Process exit code. Yellow and Red return 1 so auto-merge stays blocked.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default=".github/auto-merge.yml")
    parser.add_argument("--base", default=os.environ.get("BASE_SHA", ""))
    parser.add_argument("--head", default=os.environ.get("HEAD_SHA", "HEAD"))
    parser.add_argument("--checks-json", default=None)
    parser.add_argument("--maker", default=os.environ.get("MAKER", ""))
    parser.add_argument("--checker", default=os.environ.get("CHECKER", ""))
    parser.add_argument("--apply-label", action="store_true")
    parser.add_argument("--today", default=None)
    args = parser.parse_args(argv)

    if not args.base:
        print("BASE_SHA or --base is required", file=sys.stderr)
        return 2

    config = load_yaml(Path(args.config))
    cap = int(config.get("production_line_cap", 600))
    excludes = list(config.get("exclude_from_production_count") or DEFAULT_EXCLUDES)
    red_paths = list(config.get("red_paths") or [])
    files = changed_files(args.base, args.head)
    lines = production_line_count(args.base, args.head, excludes)
    yellow_hit = False
    lane = classify_lane(files, lines, cap, red_paths, yellow_hit)

    failures: list[str] = []
    if args.maker and args.checker and args.maker == args.checker:
        failures.append("Maker-Checker violation: Maker and Checker are the same")
        lane = "red"

    waiver_file = Path(str((config.get("waivers") or {}).get("file") or ".security/waivers.yml"))
    today = date.fromisoformat(args.today) if args.today else date.today()
    if waiver_file.exists():
        loaded = load_yaml(waiver_file)
        for waiver in loaded.get("waivers") or []:
            failures.extend(validate_waiver(waiver, today))
            if failures:
                lane = "red"

    if args.checks_json:
        checks_payload = json.loads(Path(args.checks_json).read_text(encoding="utf-8"))
        checks = checks_payload if isinstance(checks_payload, list) else checks_payload.get("checks", [])
        ci_failures = check_ci_categories(checks, config.get("required_ci_categories") or {})
        failures.extend(ci_failures)
        if ci_failures:
            lane = "red"

    print(f"production_lines={lines}")
    print(f"cap={cap}")
    print(f"lane={lane}")

    if args.apply_label:
        pr_number = os.environ.get("PR_NUMBER", "")
        if pr_number:
            apply_label(pr_number, lane, config.get("labels") or {})

    if failures:
        print("deterministic Checker failed:")
        for item in failures:
            print(f"- {item}")
        return 1
    if lane != "green":
        print(f"lane {lane} is not auto-merge eligible")
        return 1
    print("deterministic Checker passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
