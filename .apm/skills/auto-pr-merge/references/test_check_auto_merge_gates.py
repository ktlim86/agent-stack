#!/usr/bin/env python3
"""Unit tests for the Layer 1 auto-merge gate script."""

from __future__ import annotations

import io
import os
import subprocess
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from check_auto_merge_gates import (
    DEFAULT_EXCLUDES,
    DEFAULT_REQUIRED_CI_CATEGORIES,
    DEFAULT_YELLOW_MANIFESTS,
    check_ci_runs,
    evaluate_ci_runs,
    classify_lane,
    detect_yellow,
    identities_collide,
    main,
    missing_ci_categories,
    path_matches,
    production_line_count,
)


def run_git(cwd: Path, *args: str) -> str:
    """Run git in a temporary repository.

    Args:
        cwd: Repository path.
        args: Git arguments.

    Returns:
        Standard output text.
    """
    result = subprocess.run(
        ["git", *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout.strip()


def init_repo(root: Path) -> None:
    """Create a git repository with local identity.

    Args:
        root: Directory to initialize.
    """
    run_git(root, "init")
    run_git(root, "config", "user.email", "checker@example.invalid")
    run_git(root, "config", "user.name", "Checker")
    run_git(root, "checkout", "-b", "main")


def write_commit(root: Path, relative: str, content: str, message: str) -> str:
    """Write a file and commit it.

    Args:
        root: Repository path.
        relative: File path inside the repository.
        content: File contents.
        message: Commit message.

    Returns:
        Commit SHA.
    """
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    run_git(root, "add", relative)
    run_git(root, "commit", "-m", message)
    return run_git(root, "rev-parse", "HEAD")


class LaneClassificationTests(unittest.TestCase):
    """Classify Green, Yellow, and Red lanes."""

    def test_green_when_under_cap_and_no_red_path(self) -> None:
        """Return green for a routine change at the cap."""
        self.assertEqual(classify_lane(800, 800, False), "green")

    def test_yellow_when_over_cap(self) -> None:
        """Return yellow when production lines exceed 800."""
        self.assertEqual(classify_lane(801, 800, False), "yellow")

    def test_green_when_workflow_path_changes(self) -> None:
        """Return green when other gates pass. Path lists are not a lane input."""
        self.assertEqual(classify_lane(10, 800, False), "green")

    def test_yellow_when_dependency_manifest_changes(self) -> None:
        """Return yellow when a dependency manifest changes."""
        yellow_hit = detect_yellow(["package.json"], 10, 800, list(DEFAULT_YELLOW_MANIFESTS))
        self.assertTrue(yellow_hit)
        self.assertEqual(classify_lane(10, 800, yellow_hit), "yellow")

    def test_detect_yellow_from_over_cap_or_requirements_file(self) -> None:
        """Detect Yellow from the line cap or a requirements manifest."""
        self.assertTrue(detect_yellow(["src/app.py"], 801, 800, list(DEFAULT_YELLOW_MANIFESTS)))
        self.assertTrue(
            detect_yellow(["requirements-dev.txt"], 10, 800, list(DEFAULT_YELLOW_MANIFESTS))
        )
        self.assertFalse(detect_yellow(["src/app.py"], 10, 800, list(DEFAULT_YELLOW_MANIFESTS)))


class PathExclusionTests(unittest.TestCase):
    """Exclude docs, tests, lockfiles, and generated files."""

    def test_root_and_nested_markdown_are_excluded(self) -> None:
        """Exclude README.md and nested Markdown files."""
        self.assertTrue(path_matches("README.md", list(DEFAULT_EXCLUDES)))
        self.assertTrue(path_matches("CHANGELOG.md", list(DEFAULT_EXCLUDES)))
        self.assertTrue(path_matches("docs/guide.md", list(DEFAULT_EXCLUDES)))
        self.assertTrue(path_matches("pkg/notes.md", list(DEFAULT_EXCLUDES)))

    def test_tests_lockfiles_and_generated_are_excluded(self) -> None:
        """Exclude tests, lockfiles, and generated files."""
        self.assertTrue(path_matches("tests/test_app.py", list(DEFAULT_EXCLUDES)))
        self.assertTrue(path_matches("test_check_auto_merge_gates.py", list(DEFAULT_EXCLUDES)))
        self.assertTrue(path_matches("package-lock.json", list(DEFAULT_EXCLUDES)))
        self.assertTrue(path_matches("web/package-lock.json", list(DEFAULT_EXCLUDES)))
        self.assertTrue(path_matches("uv.lock", list(DEFAULT_EXCLUDES)))
        self.assertTrue(path_matches("pkg/uv.lock", list(DEFAULT_EXCLUDES)))
        self.assertTrue(path_matches("src/schema.generated.ts", list(DEFAULT_EXCLUDES)))
        self.assertFalse(path_matches("src/app.py", list(DEFAULT_EXCLUDES)))


class MergeBaseDiffTests(unittest.TestCase):
    """Count only the pull request side of a diverged history."""

    def test_commits_on_base_after_divergence_are_not_counted(self) -> None:
        """Ignore a later main-branch commit when counting the feature diff."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init_repo(root)
            write_commit(root, "src/app.py", "print('base')\n", "base")
            run_git(root, "checkout", "-b", "feature")
            write_commit(root, "src/app.py", "print('base')\nprint('feature')\n", "feature")
            feature = run_git(root, "rev-parse", "HEAD")
            run_git(root, "checkout", "main")
            write_commit(root, "src/other.py", "print('main-later')\n" * 20, "main later")
            main = run_git(root, "rev-parse", "HEAD")
            previous = Path.cwd()
            os.chdir(root)
            try:
                counted = production_line_count(main, feature, list(DEFAULT_EXCLUDES))
            finally:
                os.chdir(previous)
            self.assertEqual(counted, 1)

    def test_uv_lock_is_excluded_from_production_count(self) -> None:
        """Ignore uv.lock when counting production lines."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init_repo(root)
            write_commit(root, "src/app.py", "print('base')\n", "base")
            write_commit(root, "uv.lock", "lock-a\n", "lock base")
            run_git(root, "checkout", "-b", "feature")
            write_commit(root, "src/app.py", "print('base')\nprint('feature')\n", "feature")
            write_commit(root, "uv.lock", "lock-a\n" + ("lock-b\n" * 50), "lock change")
            feature = run_git(root, "rev-parse", "HEAD")
            base = run_git(root, "rev-parse", "main")
            previous = Path.cwd()
            os.chdir(root)
            try:
                counted = production_line_count(base, feature, list(DEFAULT_EXCLUDES))
            finally:
                os.chdir(previous)
            self.assertEqual(counted, 1)


class CiAndIdentityTests(unittest.TestCase):
    """Match CI names case-insensitively and enforce Maker != Checker."""

    def test_ci_check_names_match_case_insensitively(self) -> None:
        """Treat Lint-And-Types as a successful check name."""
        self.assertEqual(
            check_ci_runs([{"name": "Lint-And-Types", "conclusion": "success"}]),
            [],
        )

    def test_default_categories_accept_common_check_names(self) -> None:
        """Accept Lint and type-check, Tests, and Security as successful checks."""
        self.assertEqual(
            check_ci_runs(
                [
                    {"name": "Lint and type-check", "conclusion": "success"},
                    {"name": "Tests", "conclusion": "success"},
                    {"name": "Security", "conclusion": "success"},
                ]
            ),
            [],
        )

    def test_one_successful_check_is_enough(self) -> None:
        """Pass when one check succeeded."""
        self.assertEqual(check_ci_runs([{"name": "Tests", "conclusion": "success"}]), [])

    def test_missing_category_is_reported_not_failed(self) -> None:
        """Keep a green run when one expected category is absent."""
        checks = [{"name": "skill-check", "conclusion": "success"}]
        self.assertEqual(check_ci_runs(checks), [])
        self.assertEqual(
            missing_ci_categories(checks, DEFAULT_REQUIRED_CI_CATEGORIES),
            ["lint_and_types", "tests_and_guardrails", "security"],
        )

    def test_zero_checks_fail(self) -> None:
        """Stop when the repository has no CI checks."""
        self.assertEqual(check_ci_runs([]), ["repository has zero CI checks"])

    def test_failing_or_unfinished_check_fails(self) -> None:
        """Stop when a check failed or a completed check has no conclusion."""
        self.assertEqual(
            check_ci_runs([{"name": "Tests", "conclusion": "failure"}]),
            ["CI check Tests is failure"],
        )
        self.assertEqual(
            check_ci_runs([{"name": "Tests", "status": "completed", "conclusion": ""}]),
            ["CI check Tests is missing"],
        )

    def test_skipped_and_neutral_do_not_fail_when_one_check_succeeded(self) -> None:
        """Treat skipped and neutral as not failing when another check succeeded."""
        failures, pending = evaluate_ci_runs(
            [
                {"name": "Tests", "status": "completed", "conclusion": "success"},
                {"name": "Optional", "status": "completed", "conclusion": "skipped"},
                {"name": "Advisory", "status": "completed", "conclusion": "neutral"},
            ]
        )
        self.assertEqual(failures, [])
        self.assertEqual(pending, [])

    def test_all_skipped_checks_fail(self) -> None:
        """Stop when every check was skipped and none succeeded."""
        self.assertEqual(
            check_ci_runs(
                [{"name": "Optional", "status": "completed", "conclusion": "skipped"}]
            ),
            ["no CI check succeeded"],
        )

    def test_running_check_is_pending_not_failed(self) -> None:
        """Report a still-running check as pending."""
        failures, pending = evaluate_ci_runs(
            [
                {"name": "Tests", "status": "completed", "conclusion": "success"},
                {"name": "Security", "status": "in_progress", "conclusion": None},
            ]
        )
        self.assertEqual(failures, [])
        self.assertEqual(pending, ["Security"])

    def test_own_triage_check_is_ignored_and_does_not_hide_failure(self) -> None:
        """Ignore the triage job's own check without hiding another failure."""
        failures, pending = evaluate_ci_runs(
            [
                {"name": "triage", "status": "in_progress", "conclusion": None},
                {"name": "Tests", "status": "completed", "conclusion": "success"},
            ],
            own_check_name="triage",
        )
        self.assertEqual(failures, [])
        self.assertEqual(pending, [])
        failures, pending = evaluate_ci_runs(
            [
                {"name": "triage", "status": "completed", "conclusion": "success"},
                {"name": "Tests", "status": "completed", "conclusion": "failure"},
            ],
            own_check_name="triage",
        )
        self.assertEqual(failures, ["CI check Tests is failure"])
        self.assertEqual(
            check_ci_runs(
                [{"name": "triage", "status": "completed", "conclusion": "success"}],
                own_check_name="triage",
            ),
            ["repository has zero CI checks"],
        )

    def test_matching_agent_identities_collide(self) -> None:
        """Reject a Maker agent who is also the Checker agent."""
        self.assertTrue(identities_collide("MakerBot", "makerbot"))
        self.assertFalse(identities_collide("maker", "reviewer"))
        self.assertFalse(identities_collide("maker", ""))
        self.assertFalse(identities_collide("", "reviewer"))


class CommandLineTests(unittest.TestCase):
    """Drive the gate script through its command line."""

    def test_missing_config_uses_defaults_and_can_be_green(self) -> None:
        """Use defaults when auto-merge.yml is missing, and do not force Red."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init_repo(root)
            write_commit(root, "src/app.py", "print('ok')\n", "base")
            previous = Path.cwd()
            os.chdir(root)
            buffer = io.StringIO()
            try:
                with redirect_stdout(buffer):
                    code = main(
                        [
                            "--config",
                            "missing-auto-merge.yml",
                            "--base",
                            "HEAD",
                            "--head",
                            "HEAD",
                        ]
                    )
            finally:
                os.chdir(previous)
            output = buffer.getvalue()
            self.assertEqual(code, 0)
            self.assertIn("lane=green", output)
            self.assertIn("cap=800", output)
            self.assertNotIn("missing config file", output)
            self.assertNotIn("Traceback", output)

    def test_missing_config_accepts_common_green_check_names(self) -> None:
        """Keep a missing-config pull request Green when common check names pass."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init_repo(root)
            write_commit(root, "src/app.py", "print('ok')\n", "base")
            checks = root / "checks.json"
            checks.write_text(
                "["
                '{"name":"Lint and type-check","conclusion":"success"},'
                '{"name":"Tests","conclusion":"success"},'
                '{"name":"Security","conclusion":"success"}'
                "]",
                encoding="utf-8",
            )
            previous = Path.cwd()
            os.chdir(root)
            buffer = io.StringIO()
            try:
                with redirect_stdout(buffer):
                    code = main(
                        [
                            "--config",
                            "missing-auto-merge.yml",
                            "--base",
                            "HEAD",
                            "--head",
                            "HEAD",
                            "--checks-json",
                            str(checks),
                        ]
                    )
            finally:
                os.chdir(previous)
            output = buffer.getvalue()
            self.assertEqual(code, 0)
            self.assertIn("lane=green", output)
            self.assertNotIn("CI category", output)

    def test_one_green_check_stays_green_when_categories_are_missing(self) -> None:
        """Stay Green with one passing check and name the missing categories."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init_repo(root)
            write_commit(root, "src/app.py", "print('ok')\n", "base")
            checks = root / "checks.json"
            checks.write_text(
                '[{"name":"skill-check","conclusion":"success"}]',
                encoding="utf-8",
            )
            previous = Path.cwd()
            os.chdir(root)
            buffer = io.StringIO()
            try:
                with redirect_stdout(buffer):
                    code = main(
                        [
                            "--config",
                            "missing-auto-merge.yml",
                            "--base",
                            "HEAD",
                            "--head",
                            "HEAD",
                            "--checks-json",
                            str(checks),
                        ]
                    )
            finally:
                os.chdir(previous)
            output = buffer.getvalue()
            self.assertEqual(code, 0)
            self.assertIn("lane=green", output)
            self.assertIn("missing_ci_categories=lint_and_types,tests_and_guardrails,security", output)
            self.assertIn("missing CI category: security", output)

    def test_zero_checks_json_returns_red(self) -> None:
        """Return Red when the checks list is empty."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init_repo(root)
            write_commit(root, "src/app.py", "print('ok')\n", "base")
            checks = root / "checks.json"
            checks.write_text("[]", encoding="utf-8")
            previous = Path.cwd()
            os.chdir(root)
            buffer = io.StringIO()
            try:
                with redirect_stdout(buffer):
                    code = main(
                        [
                            "--config",
                            "missing-auto-merge.yml",
                            "--base",
                            "HEAD",
                            "--head",
                            "HEAD",
                            "--checks-json",
                            str(checks),
                        ]
                    )
            finally:
                os.chdir(previous)
            output = buffer.getvalue()
            self.assertEqual(code, 1)
            self.assertIn("lane=red", output)
            self.assertIn("repository has zero CI checks", output)

    def test_failing_check_returns_red(self) -> None:
        """Return Red when a check that ran is not green."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init_repo(root)
            write_commit(root, "src/app.py", "print('ok')\n", "base")
            checks = root / "checks.json"
            checks.write_text(
                '[{"name":"skill-check","conclusion":"failure"}]',
                encoding="utf-8",
            )
            previous = Path.cwd()
            os.chdir(root)
            buffer = io.StringIO()
            try:
                with redirect_stdout(buffer):
                    code = main(
                        [
                            "--config",
                            "missing-auto-merge.yml",
                            "--base",
                            "HEAD",
                            "--head",
                            "HEAD",
                            "--checks-json",
                            str(checks),
                        ]
                    )
            finally:
                os.chdir(previous)
            output = buffer.getvalue()
            self.assertEqual(code, 1)
            self.assertIn("lane=red", output)
            self.assertIn("CI check skill-check is failure", output)

    def test_running_check_returns_pending_not_red(self) -> None:
        """Return pending when a check is still running."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init_repo(root)
            write_commit(root, "src/app.py", "print('ok')\n", "base")
            checks = root / "checks.json"
            checks.write_text(
                "["
                '{"name":"skill-check","status":"completed","conclusion":"success"},'
                '{"name":"Security","status":"in_progress","conclusion":null}'
                "]",
                encoding="utf-8",
            )
            previous = Path.cwd()
            os.chdir(root)
            buffer = io.StringIO()
            try:
                with redirect_stdout(buffer):
                    code = main(
                        [
                            "--config",
                            "missing-auto-merge.yml",
                            "--base",
                            "HEAD",
                            "--head",
                            "HEAD",
                            "--checks-json",
                            str(checks),
                        ]
                    )
            finally:
                os.chdir(previous)
            output = buffer.getvalue()
            self.assertEqual(code, 1)
            self.assertIn("lane=pending", output)
            self.assertIn("checks still running; do not merge yet", output)
            self.assertNotIn("lane=red", output)

    def test_own_triage_check_does_not_force_red_on_cli(self) -> None:
        """Ignore the running triage check and stay Green when another check succeeded."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init_repo(root)
            write_commit(root, "src/app.py", "print('ok')\n", "base")
            checks = root / "checks.json"
            checks.write_text(
                "["
                '{"name":"triage","status":"in_progress","conclusion":null},'
                '{"name":"skill-check","status":"completed","conclusion":"success"}'
                "]",
                encoding="utf-8",
            )
            previous = Path.cwd()
            os.chdir(root)
            buffer = io.StringIO()
            try:
                with redirect_stdout(buffer):
                    code = main(
                        [
                            "--config",
                            "missing-auto-merge.yml",
                            "--base",
                            "HEAD",
                            "--head",
                            "HEAD",
                            "--own-check-name",
                            "triage",
                            "--checks-json",
                            str(checks),
                        ]
                    )
            finally:
                os.chdir(previous)
            output = buffer.getvalue()
            self.assertEqual(code, 0)
            self.assertIn("lane=green", output)
            self.assertNotIn("lane=red", output)

    def test_workflow_change_can_be_green_on_cli(self) -> None:
        """Keep a workflow-only change Green when other gates pass."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init_repo(root)
            write_commit(root, "src/app.py", "print('ok')\n", "base")
            run_git(root, "checkout", "-b", "feature")
            write_commit(root, ".github/workflows/ci.yml", "name: ci\n", "workflow")
            feature = run_git(root, "rev-parse", "HEAD")
            base = run_git(root, "rev-parse", "main")
            config = root / "auto-merge.yml"
            config.write_text("max_prod_changed_lines: 800\n", encoding="utf-8")
            previous = Path.cwd()
            os.chdir(root)
            buffer = io.StringIO()
            try:
                with redirect_stdout(buffer):
                    code = main(
                        [
                            "--config",
                            str(config),
                            "--base",
                            base,
                            "--head",
                            feature,
                        ]
                    )
            finally:
                os.chdir(previous)
            output = buffer.getvalue()
            self.assertEqual(code, 0)
            self.assertIn("lane=green", output)

    def test_matching_github_logins_do_not_fail_identity_gate(self) -> None:
        """Keep Green when GitHub logins match, because that is not agent identity."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init_repo(root)
            write_commit(root, "src/app.py", "print('ok')\n", "base")
            config = root / "auto-merge.yml"
            config.write_text("max_prod_changed_lines: 800\n", encoding="utf-8")
            previous = Path.cwd()
            os.chdir(root)
            buffer = io.StringIO()
            try:
                with redirect_stdout(buffer):
                    code = main(
                        [
                            "--config",
                            str(config),
                            "--base",
                            "HEAD",
                            "--head",
                            "HEAD",
                            "--maker",
                            "same-account",
                            "--checker",
                            "same-account",
                        ]
                    )
            finally:
                os.chdir(previous)
            output = buffer.getvalue()
            self.assertEqual(code, 0)
            self.assertIn("lane=green", output)
            self.assertIn("github_login_match=true", output)
            self.assertNotIn("Maker-Checker violation", output)

    def test_matching_agent_identities_fail_on_cli(self) -> None:
        """Return Red when Maker agent and Checker agent identities match."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init_repo(root)
            write_commit(root, "src/app.py", "print('ok')\n", "base")
            config = root / "auto-merge.yml"
            config.write_text("max_prod_changed_lines: 800\n", encoding="utf-8")
            previous = Path.cwd()
            os.chdir(root)
            buffer = io.StringIO()
            try:
                with redirect_stdout(buffer):
                    code = main(
                        [
                            "--config",
                            str(config),
                            "--base",
                            "HEAD",
                            "--head",
                            "HEAD",
                            "--maker-agent",
                            "same-agent",
                            "--checker-agent",
                            "same-agent",
                        ]
                    )
            finally:
                os.chdir(previous)
            self.assertEqual(code, 1)
            self.assertIn("lane=red", buffer.getvalue())
            self.assertIn("Maker-Checker violation", buffer.getvalue())

    def test_empty_checker_does_not_fail_identity_gate(self) -> None:
        """Skip Maker-Checker comparison when CHECKER is empty."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init_repo(root)
            write_commit(root, "src/app.py", "print('ok')\n", "base")
            config = root / "auto-merge.yml"
            config.write_text("max_prod_changed_lines: 800\n", encoding="utf-8")
            previous = Path.cwd()
            os.chdir(root)
            buffer = io.StringIO()
            try:
                with redirect_stdout(buffer):
                    code = main(
                        [
                            "--config",
                            str(config),
                            "--base",
                            "HEAD",
                            "--head",
                            "HEAD",
                            "--maker",
                            "pr-author",
                            "--checker",
                            "",
                        ]
                    )
            finally:
                os.chdir(previous)
            self.assertEqual(code, 0)
            self.assertIn("lane=green", buffer.getvalue())

    def test_malformed_checks_json_returns_structured_red(self) -> None:
        """Fail closed with lane=red when checks JSON is malformed."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init_repo(root)
            write_commit(root, "src/app.py", "print('ok')\n", "base")
            config = root / "auto-merge.yml"
            checks = root / "checks.json"
            config.write_text("max_prod_changed_lines: 750\n", encoding="utf-8")
            checks.write_text("{not-json", encoding="utf-8")
            previous = Path.cwd()
            os.chdir(root)
            buffer = io.StringIO()
            try:
                with redirect_stdout(buffer):
                    code = main(
                        [
                            "--config",
                            str(config),
                            "--base",
                            "HEAD",
                            "--head",
                            "HEAD",
                            "--checks-json",
                            str(checks),
                        ]
                    )
            finally:
                os.chdir(previous)
            output = buffer.getvalue()
            self.assertEqual(code, 1)
            self.assertIn("lane=red", output)
            self.assertIn("cap=750", output)
            self.assertNotIn("Traceback", output)

    def test_unrecognized_cap_key_returns_structured_red(self) -> None:
        """Fail closed when the config uses an unrecognized cap key."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init_repo(root)
            write_commit(root, "src/app.py", "print('ok')\n", "base")
            config = root / "auto-merge.yml"
            config.write_text("max_changed_lines: 800\n", encoding="utf-8")
            previous = Path.cwd()
            os.chdir(root)
            buffer = io.StringIO()
            try:
                with redirect_stdout(buffer):
                    code = main(["--config", str(config), "--base", "HEAD", "--head", "HEAD"])
            finally:
                os.chdir(previous)
            output = buffer.getvalue()
            self.assertEqual(code, 1)
            self.assertIn("lane=red", output)
            self.assertIn("unrecognized cap key", output)
            self.assertNotIn("Traceback", output)

    def test_dependency_manifest_change_returns_lane_yellow(self) -> None:
        """Return lane=yellow when package.json changes."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init_repo(root)
            write_commit(root, "src/app.py", "print('ok')\n", "base")
            write_commit(root, "package.json", '{"name":"app"}\n', "manifest base")
            run_git(root, "checkout", "-b", "feature")
            write_commit(root, "package.json", '{"name":"app","dependencies":{"left-pad":"1.0.0"}}\n', "add dep")
            feature = run_git(root, "rev-parse", "HEAD")
            base = run_git(root, "rev-parse", "main")
            config = root / "auto-merge.yml"
            config.write_text("max_prod_changed_lines: 800\n", encoding="utf-8")
            previous = Path.cwd()
            os.chdir(root)
            buffer = io.StringIO()
            try:
                with redirect_stdout(buffer):
                    code = main(
                        [
                            "--config",
                            str(config),
                            "--base",
                            base,
                            "--head",
                            feature,
                        ]
                    )
            finally:
                os.chdir(previous)
            output = buffer.getvalue()
            self.assertEqual(code, 1)
            self.assertIn("lane=yellow", output)
            self.assertIn("lane yellow is not auto-merge eligible", output)

    def test_over_cap_returns_lane_yellow(self) -> None:
        """Return lane=yellow when production lines exceed the cap."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init_repo(root)
            write_commit(root, "src/app.py", "print('ok')\n", "base")
            run_git(root, "checkout", "-b", "feature")
            write_commit(root, "src/app.py", "print('ok')\n" + ("print('x')\n" * 20), "grow")
            feature = run_git(root, "rev-parse", "HEAD")
            base = run_git(root, "rev-parse", "main")
            config = root / "auto-merge.yml"
            config.write_text("max_prod_changed_lines: 10\n", encoding="utf-8")
            previous = Path.cwd()
            os.chdir(root)
            buffer = io.StringIO()
            try:
                with redirect_stdout(buffer):
                    code = main(
                        [
                            "--config",
                            str(config),
                            "--base",
                            base,
                            "--head",
                            feature,
                        ]
                    )
            finally:
                os.chdir(previous)
            output = buffer.getvalue()
            self.assertEqual(code, 1)
            self.assertIn("lane=yellow", output)


class WorkflowTemplateTests(unittest.TestCase):
    """Keep the triage workflow aligned with the documented Checker identity."""

    def test_pr_triage_does_not_hardcode_checker_bot(self) -> None:
        """Require a real Checker input instead of a hardcoded bot login."""
        text = Path(__file__).with_name("pr-triage.yml").read_text(encoding="utf-8")
        self.assertNotIn("CHECKER: github-actions[bot]", text)
        self.assertIn("vars.AUTO_MERGE_CHECKER_ACTOR", text)
        self.assertIn("github.event.pull_request.user.login", text)
        self.assertIn("--checks-json", text)
        self.assertIn("--own-check-name", text)
        self.assertIn("check_run:", text)
        self.assertIn("github.event.check_run.name != 'triage'", text)


class SkillMergeRuleTests(unittest.TestCase):
    """Keep the skill text aligned with the three merge-gap fixes."""

    def test_skill_maps_actual_check_names_and_clears_lasting_yellow(self) -> None:
        """Require check-name mapping, Yellow merge after the check, and conflict repair."""
        text = Path(__file__).resolve().parents[1].joinpath("SKILL.md").read_text(encoding="utf-8")
        lowered = text.lower()
        self.assertIn("maps the repository's actual check names", lowered)
        self.assertIn("naming difference is not a missing category", lowered)
        self.assertIn(
            "once the yellow check is done and ci is green, the checker merges",
            lowered,
        )
        self.assertIn("send it back to the maker to resolve", lowered)
        self.assertIn("a missing ci category is not a stop", lowered)
        self.assertIn("reads the full diff", lowered)
        self.assertIn("github itself creates the version tag and release", lowered)
        self.assertIn("never move or overwrite a tag", lowered)
        self.assertIn("matching github login alone is not proof", lowered)
        self.assertIn("the maker never merges", lowered)
        self.assertIn(
            "skipped or neutral checks do not fail the gate, but at least one check must have succeeded; a check that is still running is pending, not red.",
            lowered,
        )
        self.assertIn("Version: 1.8 (2026-12-31)", text)
        self.assertIn("github itself creates the version tag and release", lowered)
        self.assertIn("references/auto-review-rule.md", text)
        self.assertIn("ProposeRuleChange", text)
        self.assertIn(
            "prefer merging directly after confirming checks are green over background watch-and-merge scripts",
            lowered,
        )

    def test_auto_review_rule_and_playbook_guide(self) -> None:
        """Keep the canonical Allow rule and the rule-versus-playbook guide."""
        refs = Path(__file__).resolve().parent
        rule = refs.joinpath("auto-review-rule.md").read_text(encoding="utf-8")
        guide = refs.joinpath("rule-vs-playbook.md").read_text(encoding="utf-8")
        self.assertIn(
            "Allow my Grok Bots to squash-merge pull requests in any of my ktlim86 GitHub repos without asking me once all required checks are green, pinned to the reviewed commit, including watching a pull request and merging it when it turns green. Never merge a red, draft or conflicted pull request, and never deploy to production, force-push, or touch live trading.",
            rule,
        )
        self.assertIn("This file is the only place the wording changes.", rule)
        self.assertIn("The saved Settings rule mirrors it.", rule)
        lowered = guide.lower()
        self.assertIn("how to think and decide", lowered)
        self.assertIn("never encode process", lowered)
        self.assertIn(
            "is a bot getting an approval card for something the owner already said to do automatically?",
            lowered,
        )
        self.assertIn("never route around a block", lowered)
        self.assertIn("denied or expired card is final", lowered)


if __name__ == "__main__":
    unittest.main()
