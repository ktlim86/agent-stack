#!/usr/bin/env python3
"""Fail when the repository release script drifts from the skill template."""

from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
REPO_SCRIPT = ROOT / ".github/scripts/release_on_version_change.py"
SKILL_SCRIPT = ROOT / ".apm/skills/auto-pr-merge/references/release_on_version_change.py"


class ReleaseScriptDriftTests(unittest.TestCase):
    """Keep one release script body in the repository and the skill."""

    def test_repo_script_matches_skill_template(self) -> None:
        """Require the skill template and the repository script to stay identical."""
        self.assertEqual(
            REPO_SCRIPT.read_text(encoding="utf-8"),
            SKILL_SCRIPT.read_text(encoding="utf-8"),
        )


if __name__ == "__main__":
    unittest.main()
