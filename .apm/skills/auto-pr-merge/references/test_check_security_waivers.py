#!/usr/bin/env python3
"""Unit tests for the security waiver wrapper."""

from __future__ import annotations

import json
import tempfile
import unittest
from datetime import date
from pathlib import Path

from check_security_waivers import (
    evaluate,
    main,
    normalize_npm_audit,
    normalize_pip_audit,
    validate_waiver,
)


TODAY = date(2026, 12, 27)


def valid_waiver(**overrides: object) -> dict[str, object]:
    """Return a complete waiver, with optional field overrides.

    Args:
        overrides: Fields to replace on the base waiver.

    Returns:
        Waiver mapping.
    """
    waiver: dict[str, object] = {
        "id": "CVE-2026-0001",
        "package": "example-lib",
        "severity": "high",
        "reason": "No patch yet.",
        "mitigation": "Vulnerable function is unused.",
        "approved_by": "repository-owner",
        "expires_at": "2027-01-05",
        "recheck_on_fix": True,
        "tracking_issue": "https://github.com/example/example/issues/1",
    }
    waiver.update(overrides)
    return waiver


class WaiverValidationTests(unittest.TestCase):
    """Validate required fields and expiry ceilings."""

    def test_valid_high_waiver_within_fourteen_days(self) -> None:
        """Accept a high-severity waiver that expires within 14 days."""
        self.assertEqual(validate_waiver(valid_waiver(), TODAY), [])

    def test_missing_field_fails(self) -> None:
        """Reject a waiver that omits mitigation."""
        waiver = valid_waiver()
        del waiver["mitigation"]
        problems = validate_waiver(waiver, TODAY)
        self.assertTrue(any("missing" in item for item in problems))

    def test_expired_waiver_fails(self) -> None:
        """Reject a waiver whose expires_at is before today."""
        problems = validate_waiver(valid_waiver(expires_at="2026-12-01"), TODAY)
        self.assertTrue(any("expired" in item for item in problems))

    def test_high_waiver_over_fourteen_days_fails(self) -> None:
        """Reject a high-severity waiver that lasts longer than 14 days."""
        problems = validate_waiver(valid_waiver(expires_at="2027-01-20"), TODAY)
        self.assertTrue(any("14-day" in item for item in problems))

    def test_medium_waiver_allows_thirty_days(self) -> None:
        """Accept a medium-severity waiver that expires within 30 days."""
        problems = validate_waiver(
            valid_waiver(severity="medium", expires_at="2027-01-20"),
            TODAY,
        )
        self.assertEqual(problems, [])


class AuditNormalizationTests(unittest.TestCase):
    """Normalize pip-audit and npm audit JSON."""

    def test_pip_audit_reads_aliases_and_fix_versions(self) -> None:
        """Read package, alias, and fix availability from pip-audit JSON."""
        payload = {
            "dependencies": [
                {
                    "name": "example-lib",
                    "vulns": [
                        {
                            "id": "PYSEC-1",
                            "aliases": ["CVE-2026-0001"],
                            "fix_versions": ["1.2.3"],
                        }
                    ],
                }
            ]
        }
        findings = normalize_pip_audit(payload)
        self.assertEqual(findings[0]["package"], "example-lib")
        self.assertTrue(findings[0]["fix_available"])
        self.assertIn("CVE-2026-0001", findings[0]["aliases"])

    def test_npm_audit_reads_ghsa_from_url(self) -> None:
        """Read a GHSA identifier from an npm advisory URL."""
        payload = {
            "vulnerabilities": {
                "left-pad": {
                    "severity": "high",
                    "fixAvailable": True,
                    "via": [
                        {
                            "url": "https://github.com/advisories/GHSA-xxxx-yyyy-zzzz",
                            "severity": "high",
                        }
                    ],
                }
            }
        }
        findings = normalize_npm_audit(payload)
        self.assertEqual(findings[0]["id"], "GHSA-xxxx-yyyy-zzzz")
        self.assertTrue(findings[0]["fix_available"])


class EvaluateTests(unittest.TestCase):
    """Apply waiver rules to normalized findings."""

    def test_unwaived_finding_fails(self) -> None:
        """Fail when a finding has no matching waiver."""
        findings = [
            {
                "id": "CVE-2026-0001",
                "aliases": [],
                "package": "example-lib",
                "severity": "high",
                "fix_available": False,
            }
        ]
        failures = evaluate(findings, [], TODAY)
        self.assertTrue(any("unwaived" in item for item in failures))

    def test_waived_finding_without_fix_passes(self) -> None:
        """Pass when a valid waiver covers a finding that still has no fix."""
        findings = [
            {
                "id": "CVE-2026-0001",
                "aliases": [],
                "package": "example-lib",
                "severity": "high",
                "fix_available": False,
            }
        ]
        self.assertEqual(evaluate(findings, [valid_waiver()], TODAY), [])

    def test_waived_finding_with_fix_fails(self) -> None:
        """Fail when a waived advisory now has an upstream fix."""
        findings = [
            {
                "id": "PYSEC-1",
                "aliases": ["CVE-2026-0001"],
                "package": "example-lib",
                "severity": "high",
                "fix_available": True,
            }
        ]
        failures = evaluate(findings, [valid_waiver()], TODAY)
        self.assertTrue(any("upstream fix" in item for item in failures))


class CommandLineTests(unittest.TestCase):
    """Drive the wrapper through its command line."""

    def test_cli_passes_on_waived_unfixed_finding(self) -> None:
        """Return 0 when the JSON finding is covered by a valid waiver."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            audit = root / "audit.json"
            waivers = root / "waivers.yml"
            audit.write_text(
                json.dumps(
                    {
                        "dependencies": [
                            {
                                "name": "example-lib",
                                "vulns": [
                                    {
                                        "id": "CVE-2026-0001",
                                        "aliases": [],
                                        "fix_versions": [],
                                    }
                                ],
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            waivers.write_text(
                "\n".join(
                    [
                        "waivers:",
                        "  - id: CVE-2026-0001",
                        "    package: example-lib",
                        "    severity: high",
                        "    reason: No patch yet.",
                        "    mitigation: Vulnerable function is unused.",
                        "    approved_by: repository-owner",
                        "    expires_at: 2027-01-05",
                        "    recheck_on_fix: true",
                        "    tracking_issue: https://github.com/example/example/issues/1",
                    ]
                ),
                encoding="utf-8",
            )
            code = main(
                [
                    "--audit-json",
                    str(audit),
                    "--format",
                    "pip-audit",
                    "--waivers",
                    str(waivers),
                    "--today",
                    "2026-12-27",
                ]
            )
            self.assertEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
