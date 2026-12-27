#!/usr/bin/env python3
"""Fail CI when a dependency advisory is unwaived, expired, or now fixable.

This starter wrapper reads pip-audit or npm audit JavaScript Object Notation
(JSON) output and .security/waivers.yml. Copy it into the consuming repository
as scripts/check_security_waivers.py.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date, datetime
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:  # pragma: no cover - the workflow installs PyYAML
    yaml = None


REQUIRED_FIELDS = (
    "id",
    "package",
    "severity",
    "reason",
    "mitigation",
    "approved_by",
    "expires_at",
    "recheck_on_fix",
    "tracking_issue",
)
MAX_EXPIRY_DAYS = {
    "critical": 14,
    "high": 14,
    "medium": 30,
    "low": 30,
}
DEFAULT_EXPIRY_DAYS = 30


def load_yaml(path: Path) -> dict[str, Any]:
    """Load a YAML file and return a mapping.

    Args:
        path: File to read.

    Returns:
        Parsed mapping. An empty file becomes an empty mapping.
    """
    if yaml is None:
        raise SystemExit("PyYAML is required: pip install pyyaml")
    text = path.read_text(encoding="utf-8")
    data = yaml.safe_load(text) or {}
    if not isinstance(data, dict):
        raise SystemExit(f"{path} must contain a mapping")
    return data


def parse_date(value: Any) -> date:
    """Parse an ISO date from a waiver field.

    Args:
        value: Date string or date object.

    Returns:
        A date.
    """
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    return date.fromisoformat(str(value))


def advisory_ids(finding: dict[str, Any]) -> set[str]:
    """Collect advisory identifiers from one finding.

    Args:
        finding: Normalized finding with id and aliases.

    Returns:
        Identifier set.
    """
    ids = {str(finding["id"])}
    for alias in finding.get("aliases", []):
        ids.add(str(alias))
    return ids


def normalize_pip_audit(payload: Any) -> list[dict[str, Any]]:
    """Normalize pip-audit JSON into findings.

    Args:
        payload: Parsed pip-audit JSON.

    Returns:
        List of findings with id, aliases, package, severity, and fix_available.
    """
    findings: list[dict[str, Any]] = []
    dependencies = payload.get("dependencies", payload) if isinstance(payload, dict) else payload
    if not isinstance(dependencies, list):
        raise SystemExit("pip-audit JSON must be a list or an object with dependencies")
    for dep in dependencies:
        package = str(dep.get("name", ""))
        for vuln in dep.get("vulns", []) or []:
            aliases = [str(item) for item in vuln.get("aliases", []) or []]
            vuln_id = str(vuln.get("id") or (aliases[0] if aliases else ""))
            fix_versions = vuln.get("fix_versions") or []
            findings.append(
                {
                    "id": vuln_id,
                    "aliases": aliases,
                    "package": package,
                    "severity": str(vuln.get("severity") or "unknown").lower(),
                    "fix_available": bool(fix_versions),
                }
            )
    return findings


def _npm_advisory_id(via_item: Any) -> str:
    """Return a CVE or GHSA identifier from one npm via entry.

    Args:
        via_item: String or object from npm audit via.

    Returns:
        Advisory identifier, or an empty string.
    """
    if isinstance(via_item, str):
        return via_item
    if not isinstance(via_item, dict):
        return ""
    url = str(via_item.get("url") or "")
    for token in url.rstrip("/").split("/"):
        if token.startswith("GHSA-") or token.startswith("CVE-"):
            return token
    source = via_item.get("source")
    return str(source) if source is not None else ""


def normalize_npm_audit(payload: Any) -> list[dict[str, Any]]:
    """Normalize npm audit JSON into findings.

    Args:
        payload: Parsed npm audit JSON.

    Returns:
        List of findings with id, aliases, package, severity, and fix_available.
    """
    if not isinstance(payload, dict):
        raise SystemExit("npm audit JSON must be an object")
    findings: list[dict[str, Any]] = []
    vulnerabilities = payload.get("vulnerabilities") or {}
    for package, info in vulnerabilities.items():
        if not isinstance(info, dict):
            continue
        severity = str(info.get("severity") or "unknown").lower()
        fix_available = bool(info.get("fixAvailable"))
        via = info.get("via") or []
        ids: list[str] = []
        for item in via:
            advisory = _npm_advisory_id(item)
            if advisory:
                ids.append(advisory)
        if not ids:
            ids = [f"npm:{package}"]
        findings.append(
            {
                "id": ids[0],
                "aliases": ids[1:],
                "package": str(package),
                "severity": severity,
                "fix_available": fix_available,
            }
        )
    return findings


def validate_waiver(waiver: dict[str, Any], today: date) -> list[str]:
    """Return problems with one waiver entry.

    Args:
        waiver: One waiver mapping.
        today: Date used for expiry checks.

    Returns:
        Human-readable problem strings.
    """
    problems: list[str] = []
    missing = [field for field in REQUIRED_FIELDS if field not in waiver or waiver[field] in (None, "")]
    if missing:
        problems.append(f"waiver {waiver.get('id', '<missing id>')} is missing {', '.join(missing)}")
        return problems
    advisory_id = str(waiver["id"])
    if not (advisory_id.startswith("CVE-") or advisory_id.startswith("GHSA-")):
        problems.append(f"waiver {advisory_id} id must start with CVE- or GHSA-")
    severity = str(waiver["severity"]).lower()
    if severity not in MAX_EXPIRY_DAYS:
        problems.append(f"waiver {advisory_id} has unknown severity {waiver['severity']}")
        ceiling = DEFAULT_EXPIRY_DAYS
    else:
        ceiling = MAX_EXPIRY_DAYS[severity]
    try:
        expires = parse_date(waiver["expires_at"])
    except ValueError:
        problems.append(f"waiver {advisory_id} has an invalid expires_at")
        return problems
    if expires < today:
        problems.append(f"waiver {advisory_id} expired on {expires.isoformat()}")
    span = (expires - today).days
    if span > ceiling:
        problems.append(
            f"waiver {advisory_id} expires in {span} days, over the {ceiling}-day ceiling for {severity}"
        )
    return problems


def waiver_index(waivers: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """Index waivers by advisory identifier.

    Args:
        waivers: Waiver entries.

    Returns:
        Mapping of advisory id to waiver.
    """
    indexed: dict[str, dict[str, Any]] = {}
    for waiver in waivers:
        indexed[str(waiver.get("id", ""))] = waiver
    return indexed


def matching_waiver(
    finding: dict[str, Any], indexed: dict[str, dict[str, Any]]
) -> dict[str, Any] | None:
    """Find a waiver that covers one finding.

    Args:
        finding: Normalized finding.
        indexed: Waivers keyed by advisory id.

    Returns:
        The matching waiver, or None.
    """
    for advisory in advisory_ids(finding):
        waiver = indexed.get(advisory)
        if waiver and str(waiver.get("package")) == str(finding["package"]):
            return waiver
    return None


def evaluate(
    findings: list[dict[str, Any]],
    waivers: list[dict[str, Any]],
    today: date,
) -> list[str]:
    """Return every waiver or advisory failure.

    Args:
        findings: Normalized audit findings.
        waivers: Waiver entries.
        today: Date used for expiry checks.

    Returns:
        Failure messages. An empty list means the check passed.
    """
    failures: list[str] = []
    for waiver in waivers:
        failures.extend(validate_waiver(waiver, today))
    indexed = waiver_index(waivers)
    for finding in findings:
        waiver = matching_waiver(finding, indexed)
        label = f"{finding['id']} in {finding['package']}"
        if waiver is None:
            failures.append(f"unwaived vulnerability {label}")
            continue
        recheck = waiver.get("recheck_on_fix")
        if recheck in (True, "true", "yes", 1) and finding.get("fix_available"):
            failures.append(f"waived advisory {label} now has an upstream fix")
    return failures


def load_findings(path: Path, audit_format: str) -> list[dict[str, Any]]:
    """Load and normalize an audit JSON file.

    Args:
        path: Audit JSON path.
        audit_format: pip-audit or npm.

    Returns:
        Normalized findings.
    """
    payload = json.loads(path.read_text(encoding="utf-8"))
    if audit_format == "pip-audit":
        return normalize_pip_audit(payload)
    if audit_format == "npm":
        return normalize_npm_audit(payload)
    raise SystemExit(f"unknown audit format {audit_format}")


def main(argv: list[str] | None = None) -> int:
    """Run the waiver check from the command line.

    Args:
        argv: Optional argument list.

    Returns:
        Process exit code.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit-json", required=True, help="pip-audit or npm audit JSON file")
    parser.add_argument("--format", choices=("pip-audit", "npm"), required=True)
    parser.add_argument("--waivers", default=".security/waivers.yml")
    parser.add_argument("--today", default=None, help="ISO date override for tests")
    args = parser.parse_args(argv)

    today = date.fromisoformat(args.today) if args.today else date.today()
    waiver_path = Path(args.waivers)
    waivers: list[dict[str, Any]] = []
    if waiver_path.exists():
        loaded = load_yaml(waiver_path)
        raw = loaded.get("waivers") or []
        if not isinstance(raw, list):
            print("waivers.yml must contain a waivers list", file=sys.stderr)
            return 1
        waivers = raw
    findings = load_findings(Path(args.audit_json), args.format)
    failures = evaluate(findings, waivers, today)
    if failures:
        print("security waiver check failed:")
        for item in failures:
            print(f"- {item}")
        return 1
    print("security waiver check passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
