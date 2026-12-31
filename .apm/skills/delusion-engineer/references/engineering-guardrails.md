# Engineering guardrails

Every playbook that writes, builds, or verifies code follows this file. `references/core-standards.md` still wins if two files disagree. These rules are mechanical: continuous integration (CI) and pre-commit must fail when a check fails. Prose-only compliance is not enough.

Spell the full term first. Continuous integration (CI) means automated checks that run when code changes. Test-Driven Development (TDD) means writing the failing test before the production code. An Abstract Syntax Tree (AST) is the parsed structure of source code.

## Pull request Checker expectations (`auto-pr-merge` 1.7)

Read this section before writing code or opening a pull request. The independent Checker and `auto-pr-merge` 1.7 will apply these rules at merge time. Also run `references/ready-to-merge.md` before the pull request opens.

- Keep each pull request at or under **800 changed production lines**, excluding tests, lockfiles including `uv.lock`, generated files, and docs. Split a larger feature into smaller story-point slices so the pull request can stay in the Green lane.
- Check every piece of tested production code with a mirrored unit test under `tests/`, never colocated in `src/`. A bug fix adds a regression test. Do not skip tests, weaken assertions, or leave an unwaived linter or type suppression.
- Meet the 7 Good Pull Request criteria: single clear scope; traceability to the issue, story card, or specification; a complete description with verification commands and test counts; a right-sized production diff; real test coverage; a safe and reversible change; and docs or version hygiene when user-facing behavior or schemas change.
- Expect a traffic-light lane. Green (`merge:green`) merges straight away when every Continuous Integration check that ran is green, at least one check exists, and deterministic Layer 1 checks pass, with no Large Language Model Checker loop. The Checker reads the full diff first. A workflow, `CODEOWNERS`, config, security, guardrail, migration, or trading file change can still be Green. A missing CI category can still be Green; cover that gap where you can and name it in the report. Yellow (`merge:yellow`) is auto-checked and resolved within the agent, including a diff over 800 production lines, a new external dependency, or a public interface or additive schema change; once the agent has done the Yellow check and CI is green, the Checker merges, even if a dependency manifest, public interface, or additive schema file stays in the diff, and do not escalate Yellow to the human owner. Red (`merge:red`) is the only lane that flags out to the human owner: inspect why at `medium` reasoning, never bypass a red Continuous Integration check, and stop for genuine doubt, a security waiver that still needs owner approval, a leaked secret, zero checks, or another safeguard stop. If Continuous Integration fails, the Checker fixes the real cause when capable, waits for Green, and merges itself. After a version-changing merge, the Checker confirms the tag and release created by the release workflow.
- The Maker does not approve the Maker's own pull request.
- Fail a pull request that tracks any path under `.gittrees/`. Git worktrees live in that folder and must stay git-ignored.

## 1. Mechanical linter and static-analysis baseline

Wire this baseline during `playbooks/software-engineering/init.md` or `playbooks/data-engineering/data-init.md`. Record the config files and commands in `env.md`. Run the same commands in pre-commit and in CI.

Required gates:

- A strict linter and formatter.
- A static type-checker.
- A cyclomatic complexity cap. McCabe complexity, a count of independent paths through a function, stays at or below 10.
- A maximum function length and a maximum file length.
- Dead-code detection and duplicate-code detection.
- A dependency vulnerability check.

Never disable or suppress a rule as a shortcut. Tighten a loose default through a configuration file.

### Python: `ruff` plus `mypy` or `pyright`

Minimal `pyproject.toml` fragment:

```toml
[tool.ruff]
line-length = 100
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "B", "C90", "UP", "SIM", "RET", "ARG", "PTH", "RUF", "PLR"]

[tool.ruff.lint.mccabe]
max-complexity = 10

[tool.ruff.lint.pylint]
max-args = 6
max-branches = 12
max-returns = 6
max-statements = 40

[tool.ruff.lint.per-file-ignores]

[tool.mypy]
strict = true
warn_unused_ignores = true
disallow_untyped_defs = true
no_implicit_optional = true
```

Commands:

```bash
ruff check .
ruff format --check .
mypy .
# or: pyright
pip-audit
```

Use `pylint --disable=all --enable=duplicate-code,max-module-lines` or an equivalent duplicate-code tool when `ruff` does not cover clones. Keep `max-module-lines` at or below 400 unless `env.md` records a tighter cap.

### TypeScript and JavaScript: `eslint` plus `tsc --noEmit`

Minimal `eslint.config.js` fragment:

```javascript
import js from "@eslint/js";
import tseslint from "typescript-eslint";

export default [
  js.configs.recommended,
  ...tseslint.configs.strictTypeChecked,
  {
    rules: {
      complexity: ["error", 10],
      "max-lines": ["error", { max: 400, skipBlankLines: true, skipComments: true }],
      "max-lines-per-function": ["error", { max: 40, skipBlankLines: true, skipComments: true }],
      "no-empty": ["error", { allowEmptyCatch: false }],
      "@typescript-eslint/ban-ts-comment": "error",
    },
  },
];
```

Commands:

```bash
npx eslint .
npx tsc --noEmit
npx jscpd .
npx knip
npm audit --omit=dev
```

`jscpd` finds duplicate code. `knip` finds unused files and exports. Record the project's chosen equivalents in `env.md` if it already uses other tools.

### Go: `golangci-lint`

Minimal `.golangci.yml` fragment:

```yaml
linters:
  enable:
    - govet
    - staticcheck
    - errcheck
    - ineffassign
    - unused
    - gosec
    - gocyclo
    - funlen
    - dupl
    - gocritic
linters-settings:
  gocyclo:
    min-complexity: 10
  funlen:
    lines: 40
    statements: 40
  dupl:
    threshold: 100
issues:
  max-issues-per-linter: 0
  max-same-issues: 0
```

Commands:

```bash
golangci-lint run
go test ./...
govulncheck ./...
```

## 2. Hard mechanical bans

CI and pre-commit must fail on these, unless a documented waiver names the path, the rule, the owner, and an expiry date. An expired waiver fails the check.

### Suppression pragmas

Ban these unless a live waiver covers that path and rule:

- `# noqa`
- `# type: ignore`
- `# pylint: disable`
- `eslint-disable`
- `@ts-ignore`
- `@ts-expect-error`
- `//nolint`
- `#[allow(...)]`

### Shortcut markers

Ban `TODO`, `FIXME`, `HACK`, and `XXX` in source and tests. Fix the code. Do not leave a marker for a later agent.

### Silent error swallowing

Ban `except: pass`, `except Exception: pass`, `except BaseException: pass`, and empty `catch {}` blocks. Handle the error, or let it fail the caller.

Waiver file shape, stored as `guardrail-waivers.json`:

```json
{
  "waivers": [
    {
      "path": "src/legacy_adapter.py",
      "rule": "noqa",
      "owner": "Software Engineer",
      "expiry": "2027-01-31",
      "reason": "Vendor stub until the recorded upgrade lands."
    }
  ]
}
```

## 3. Test structure and traceability

These rules stop numbered or unlinked test sprawl such as `test_0001.py`.

### One-to-one source-to-test mirroring

Every unit test file mirrors the production source tree and is named after the production module or class under test.

| Production file | Unit test file |
|---|---|
| `src/orders/pricing.py` | `tests/orders/test_pricing.py` |
| `src/orders/pricing.ts` | `tests/orders/pricing.test.ts` |
| `orders/pricing.go` | `orders/pricing_test.go` |

Keep `src/` for production code only. TypeScript and JavaScript unit tests live under `tests/`, mirroring the production tree (`src/orders/pricing.ts` maps to `tests/orders/pricing.test.ts`). Integration tests live in `tests/integration/`. End-to-end tests live in `tests/e2e/`. Name those files after the workflow or contract, never after a number or ticket.

### Banned test filenames

CI must reject filenames that match:

- `test_\d+.*` such as `test_0001.py` or `test_1.ts`
- `test_misc.*`
- `test_fix.*`
- `test_bug.*`
- `test_story_.*`
- `test_issue_.*`
- `test_pr_.*`
- `test_temp.*`
- `test_new.*`
- `test_extra.*`
- `test_edge_cases_\d+.*`

### Direct import of the unit under test

Every unit test file directly imports and exercises the production module, class, or function it mirrors. Do not re-implement production logic inside a test. Do not mock or patch the unit under test itself. Mock or fake only external input and output boundaries such as network, clock, filesystem, or a third-party service.

### Consolidate, never fragment

When a bug fix or a new edge case lands on an existing class or module, append the regression test to that class or module's existing test file. Put it under a class or `describe` block that names the target class or method. Do not create a new test file for that extra case.

### Test-Driven Development

Write the failing test first in the mirrored test file. Cover the happy path, the unhappy path, and edge or safeguarding cases. Then implement until those tests pass.

### User interface test structure and anti-flakiness

These rules apply to files under `tests/e2e/`, `tests/ui/`, and the project's existing user interface (UI) test folder.

- Name each UI spec after the screen, route, or user journey, for example `tests/e2e/checkout.spec.ts`. Ban numbered, generic, or ticket-named files such as `test_0001.spec.ts`.
- Consolidate a UI regression into the matching screen or journey spec.
- Ban arbitrary waits in UI specs: `sleep()`, `time.sleep()`, `page.waitForTimeout()`, and `cy.wait(<ms>)`. Use deterministic auto-waiting, a state or network assertion, or an explicit readiness check.
- Locate elements by accessible roles, labels, visible text, or explicit `data-testid` / accessibility identifiers. Ban brittle Cascading Style Sheets (CSS) layout classes, deep XML Path Language (XPath), and fragile Document Object Model (DOM) indexes in new or modified specs.
- When the repository has a UI, wire UI tests into GitHub Actions continuous integration as a required check. Any new or modified UI test must pass 3 consecutive times (`--repeat-each=3` in Playwright, or the equivalent recorded in `env.md`) before merge.

The copy-pasteable script in section 4 fails on banned waits and on numbered or generic UI spec names. The GitHub Actions template in section 5 runs the repeat-each gate when a UI test command is recorded.

### Refactoring gates

A refactoring pull request follows `playbooks/shared/refactor.md`. Continuous integration must fail when:

- A test assertion is deleted, a test is weakened or skipped, or a new linter or type suppression is added.
- Measured cyclomatic complexity, duplication, or function or file length is higher after the change than before it.
- The strict linter, type-checker, or one-to-one test-mirroring / Abstract Syntax Tree (AST) import guardrail fails.

Run `python scripts/check_engineering_guardrails.py --base <base-sha> --refactor` on a refactoring pull request. The `--refactor` flag turns on the deleted-assertion, skipped-test, and code-health non-regression checks against the base commit.

## 4. Copy-pasteable guardrail script

During `init` or `data-init`, write this script to `scripts/check_engineering_guardrails.py`. Run it from pre-commit and from CI. It uses only the Python standard library: `ast`, `pathlib`, `re`, and `json`.

```python
#!/usr/bin/env python3
"""Fail pre-commit and continuous integration when engineering guardrails break.

Checks:
  (a) banned generic, numbered, or ticket-named test files
  (b) one-to-one source-to-test mirroring for unit tests
  (c) each unit test file imports the production module it mirrors
  (d) banned suppression pragmas, shortcut markers, and silent error swallowing
  (e) banned arbitrary waits and numbered names in user interface specs
  (f) with --base --refactor: no deleted assertions, no skipped tests, and
      cyclomatic complexity, duplication, and function or file length stay
      lower or equal
  (g) no tracked path under .gittrees/
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKER_REL = Path("scripts/check_engineering_guardrails.py")
WAIVER_PATH = ROOT / "guardrail-waivers.json"
SKIP_DIR_NAMES = {
    ".git",
    ".hg",
    ".svn",
    ".venv",
    "venv",
    "node_modules",
    "__pycache__",
    ".mypy_cache",
    ".ruff_cache",
    ".pytest_cache",
    "dist",
    "build",
    "coverage",
    ".gittrees",
}
NON_UNIT_DIR_NAMES = {"integration", "e2e", "end-to-end", "ui"}
UI_DIR_NAMES = {"e2e", "ui", "end-to-end", "cypress", "playwright"}
SCAN_SUFFIXES = {".py", ".pyi", ".ts", ".tsx", ".js", ".jsx", ".go", ".rs"}
UI_SUFFIXES = {".py", ".ts", ".tsx", ".js", ".jsx"}
SOURCE_ROOT_CANDIDATES = ("src", "lib", "app")

BANNED_TEST_NAME = re.compile(
    r"^(?:"
    r"test_\d+.*"
    r"|test_misc\..*"
    r"|test_fix\..*"
    r"|test_bug\..*"
    r"|test_story_.*"
    r"|test_issue_.*"
    r"|test_pr_.*"
    r"|test_temp.*"
    r"|test_new.*"
    r"|test_extra.*"
    r"|test_edge_cases_\d+.*"
    r"|\d+\.test\..*"
    r"|test_\d+\.spec\..*"
    r"|\d+\.spec\..*"
    r")$",
    re.IGNORECASE,
)
UI_WAIT_RULES: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("wait-for-timeout", re.compile(r"\bwaitForTimeout\s*\(")),
    ("cy-wait-ms", re.compile(r"\bcy\.wait\s*\(\s*\d+")),
    ("time-sleep", re.compile(r"\btime\.sleep\s*\(")),
    ("sleep-call", re.compile(r"(?<![\w.])sleep\s*\(")),
)
ASSERTION_LINE = re.compile(
    r"\b(?:assert|expect\(|#expect|XCTAssert|XCTAssertEqual|t\.Fatal|require\.)\b"
)
SKIP_LINE = re.compile(
    r"(?:pytest\.mark\.(?:skip|xfail)|unittest\.skip|"
    r"\b(?:it|test|describe)\.skip\b|\bxit\s*\(|\bxdescribe\s*\(|\bt\.Skip\s*\()"
)
PRAGMA_RULES: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("noqa", re.compile(r"#\s*noqa\b")),
    ("type-ignore", re.compile(r"#\s*type:\s*ignore\b")),
    ("pylint-disable", re.compile(r"#\s*pylint:\s*disable\b")),
    ("eslint-disable", re.compile(r"eslint-disable")),
    ("ts-ignore", re.compile(r"@ts-ignore\b")),
    ("ts-expect-error", re.compile(r"@ts-expect-error\b")),
    ("nolint", re.compile(r"//\s*nolint\b")),
    ("allow-attr", re.compile(r"#\[allow\(")),
)
SHORTCUT_RULE = ("shortcut-marker", re.compile(r"\b(?:TODO|FIXME|HACK|XXX)\b"))
EMPTY_CATCH = re.compile(r"catch\s*(?:\([^)]*\))?\s*\{\s*\}")


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def iter_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIR_NAMES for part in path.parts):
            continue
        files.append(path)
    return files


def load_waivers() -> tuple[list[dict[str, str]], list[str]]:
    findings: list[str] = []
    if not WAIVER_PATH.exists():
        return [], findings
    try:
        payload = json.loads(WAIVER_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [], [f"{rel(WAIVER_PATH)}: invalid waiver file ({exc})"]
    today = date.today()
    valid: list[dict[str, str]] = []
    for index, item in enumerate(payload.get("waivers", []), start=1):
        path = str(item.get("path", "")).strip()
        rule = str(item.get("rule", "")).strip()
        owner = str(item.get("owner", "")).strip()
        expiry_text = str(item.get("expiry", "")).strip()
        label = f"{rel(WAIVER_PATH)} waiver {index}"
        if not path or not rule or not owner or not expiry_text:
            findings.append(f"{label}: needs path, rule, owner, and expiry")
            continue
        try:
            expiry = date.fromisoformat(expiry_text)
        except ValueError:
            findings.append(f"{label}: expiry must be YYYY-MM-DD")
            continue
        if expiry < today:
            findings.append(f"{label}: expired on {expiry_text} ({path} / {rule})")
            continue
        valid.append({"path": path, "rule": rule, "owner": owner, "expiry": expiry_text})
    return valid, findings


def waived(waivers: list[dict[str, str]], path: str, rule: str) -> bool:
    return any(item["path"] == path and item["rule"] == rule for item in waivers)


def is_test_file(path: Path) -> bool:
    name = path.name
    return (
        name.startswith("test_")
        or name.endswith("_test.py")
        or ".test." in name
        or name.endswith("_test.go")
        or name.endswith(".spec.ts")
        or name.endswith(".spec.js")
        or name.endswith(".spec.tsx")
        or name.endswith(".cy.ts")
        or name.endswith(".cy.js")
    )


def is_ui_test_file(path: Path) -> bool:
    if path.suffix not in UI_SUFFIXES:
        return False
    if any(part in UI_DIR_NAMES for part in path.parts):
        return True
    name = path.name
    return name.endswith((".spec.ts", ".spec.js", ".spec.tsx", ".cy.ts", ".cy.js"))


def is_unit_python_test(path: Path) -> bool:
    if path.suffix != ".py" or not path.name.startswith("test_"):
        return False
    return not any(part in NON_UNIT_DIR_NAMES for part in path.parts)


def source_roots() -> list[Path]:
    roots = [ROOT / name for name in SOURCE_ROOT_CANDIDATES if (ROOT / name).is_dir()]
    if not roots:
        roots = [ROOT]
    return roots


def mirrored_python_sources(test_path: Path) -> list[Path]:
    stem = test_path.name[len("test_") : -len(".py")]
    relative_parts = test_path.relative_to(ROOT).parts
    if "tests" in relative_parts:
        tests_index = relative_parts.index("tests")
        inner_dirs = relative_parts[tests_index + 1 : -1]
        inner_parent = Path(*inner_dirs) if inner_dirs else Path()
    else:
        inner_parent = test_path.parent.relative_to(ROOT)
    candidates: list[Path] = []
    for root in source_roots():
        candidates.append(root / inner_parent / f"{stem}.py")
        candidates.append(root / inner_parent / stem / "__init__.py")
    return candidates


def module_names_for(source: Path) -> set[str]:
    relative = source.relative_to(ROOT)
    parts = list(relative.with_suffix("").parts)
    if parts[-1] == "__init__":
        parts = parts[:-1]
    names = {".".join(parts)}
    if parts and parts[0] in SOURCE_ROOT_CANDIDATES:
        names.add(".".join(parts[1:]))
    return {name for name in names if name}


def imported_names(tree: ast.AST) -> set[str]:
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                names.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            if module:
                names.add(module)
            for alias in node.names:
                if module and alias.name != "*":
                    names.add(f"{module}.{alias.name}")
                elif not module and alias.name != "*":
                    names.add(alias.name)
    return names


def imports_unit(imported: set[str], expected: set[str]) -> bool:
    for want in expected:
        for got in imported:
            if got == want or got.startswith(want + ".") or want.startswith(got + "."):
                return True
    return False


def silent_except_lines(tree: ast.AST) -> list[int]:
    lines: list[int] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.ExceptHandler):
            continue
        if len(node.body) != 1 or not isinstance(node.body[0], ast.Pass):
            continue
        if node.type is None:
            lines.append(node.lineno)
            continue
        if isinstance(node.type, ast.Name) and node.type.id in {"Exception", "BaseException"}:
            lines.append(node.lineno)
    return lines


def check_banned_test_names(files: list[Path]) -> list[str]:
    findings: list[str] = []
    for path in files:
        if is_test_file(path) and BANNED_TEST_NAME.match(path.name):
            findings.append(f"{rel(path)}: banned test filename")
        elif is_ui_test_file(path) and BANNED_TEST_NAME.match(path.name):
            findings.append(f"{rel(path)}: banned user interface spec filename")
    return findings


def check_ui_waits(files: list[Path], waivers: list[dict[str, str]]) -> list[str]:
    findings: list[str] = []
    for path in files:
        if not is_ui_test_file(path):
            continue
        relative = rel(path)
        text = path.read_text(encoding="utf-8")
        for line_no, line in enumerate(text.splitlines(), start=1):
            for rule, pattern in UI_WAIT_RULES:
                if pattern.search(line) and not waived(waivers, relative, rule):
                    findings.append(f"{relative}:{line_no}: banned arbitrary wait ({rule})")
    return findings


def git_output(args: list[str]) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "git command failed")
    return result.stdout


def python_health(text: str) -> dict[str, int]:
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return {"max_complexity": 0, "max_function_lines": 0, "file_lines": len(text.splitlines())}
    max_complexity = 0
    max_function_lines = 0
    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        complexity = 1
        for child in ast.walk(node):
            if isinstance(child, (ast.If, ast.For, ast.While, ast.ExceptHandler, ast.With, ast.Assert)):
                complexity += 1
            elif isinstance(child, ast.BoolOp):
                complexity += max(len(child.values) - 1, 0)
            elif isinstance(child, ast.IfExp):
                complexity += 1
            elif isinstance(child, ast.comprehension):
                complexity += 1
        max_complexity = max(max_complexity, complexity)
        end = getattr(node, "end_lineno", node.lineno) or node.lineno
        max_function_lines = max(max_function_lines, end - node.lineno + 1)
    return {
        "max_complexity": max_complexity,
        "max_function_lines": max_function_lines,
        "file_lines": len(text.splitlines()),
    }


def duplicate_block_count(text: str, window: int = 6) -> int:
    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]
    counts: dict[tuple[str, ...], int] = {}
    for index in range(0, max(len(lines) - window + 1, 0)):
        key = tuple(lines[index : index + window])
        counts[key] = counts.get(key, 0) + 1
    return sum(count - 1 for count in counts.values() if count > 1)


def check_refactor_gates(base: str) -> list[str]:
    findings: list[str] = []
    try:
        diff = git_output(["diff", "--unified=0", f"{base}...HEAD"])
    except RuntimeError as exc:
        return [f"refactor gate: cannot diff against {base} ({exc})"]
    current_path = ""
    deleted_assertions: list[tuple[str, str]] = []
    added_assertions: set[str] = set()
    for line in diff.splitlines():
        if line.startswith("+++ b/"):
            current_path = line[6:]
            continue
        if not current_path:
            continue
        path = Path(current_path)
        if line.startswith("-") and not line.startswith("---"):
            deleted = line[1:]
            if is_test_file(path) and ASSERTION_LINE.search(deleted):
                deleted_assertions.append((current_path, deleted.strip()))
        if line.startswith("+") and not line.startswith("+++"):
            added = line[1:]
            if is_test_file(path) and ASSERTION_LINE.search(added):
                added_assertions.add(added.strip())
            if is_test_file(path) and SKIP_LINE.search(added):
                findings.append(f"{current_path}: skipped or weakened test")
    for path_name, assertion in deleted_assertions:
        if assertion not in added_assertions:
            findings.append(f"{path_name}: deleted test assertion")
    before_dup = 0
    after_dup = 0
    try:
        before_names = [
            name
            for name in git_output(["ls-tree", "-r", "--name-only", base]).splitlines()
            if name.endswith(".py")
        ]
    except RuntimeError as exc:
        return findings + [f"refactor gate: cannot list {base} ({exc})"]
    before_health: dict[str, dict[str, int]] = {}
    for name in before_names:
        if any(part in SKIP_DIR_NAMES for part in Path(name).parts):
            continue
        try:
            before_text = git_output(["show", f"{base}:{name}"])
        except RuntimeError:
            continue
        before_dup += duplicate_block_count(before_text)
        before_health[name] = python_health(before_text)
    for path in iter_files():
        if path.suffix != ".py":
            continue
        relative = rel(path)
        after_text = path.read_text(encoding="utf-8")
        after_dup += duplicate_block_count(after_text)
        before = before_health.get(relative)
        if before is None:
            continue
        after = python_health(after_text)
        for key, label in (
            ("max_complexity", "cyclomatic complexity"),
            ("max_function_lines", "function length"),
            ("file_lines", "file length"),
        ):
            if after[key] > before[key]:
                findings.append(
                    f"{relative}: {label} rose from {before[key]} to {after[key]}"
                )
    before_max = max((item["max_complexity"] for item in before_health.values()), default=0)
    after_max = 0
    for path in iter_files():
        if path.suffix == ".py":
            after_max = max(after_max, python_health(path.read_text(encoding="utf-8"))["max_complexity"])
    if after_max > before_max:
        findings.append(
            f"repository cyclomatic complexity rose from {before_max} to {after_max}"
        )
    if after_dup > before_dup:
        findings.append(
            f"duplication rose from {before_dup} to {after_dup} duplicate blocks"
        )
    return findings


def check_python_unit_mirrors(files: list[Path]) -> list[str]:
    findings: list[str] = []
    for path in files:
        if not is_unit_python_test(path):
            continue
        sources = [candidate for candidate in mirrored_python_sources(path) if candidate.is_file()]
        if not sources:
            findings.append(
                f"{rel(path)}: no mirrored production module "
                f"(expected a source file named after this test)"
            )
            continue
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        except SyntaxError as exc:
            findings.append(f"{rel(path)}: cannot parse test file ({exc})")
            continue
        imported = imported_names(tree)
        expected: set[str] = set()
        for source in sources:
            expected.update(module_names_for(source))
        if not imports_unit(imported, expected):
            findings.append(
                f"{rel(path)}: does not import mirrored unit under test "
                f"({', '.join(sorted(expected))})"
            )
    return findings


def check_source_bans(files: list[Path], waivers: list[dict[str, str]]) -> list[str]:
    findings: list[str] = []
    for path in files:
        if path.suffix not in SCAN_SUFFIXES:
            continue
        relative = rel(path)
        if path.resolve() == (ROOT / CHECKER_REL).resolve():
            continue
        text = path.read_text(encoding="utf-8")
        for line_no, line in enumerate(text.splitlines(), start=1):
            for rule, pattern in PRAGMA_RULES:
                if pattern.search(line) and not waived(waivers, relative, rule):
                    findings.append(f"{relative}:{line_no}: banned suppression ({rule})")
            if SHORTCUT_RULE[1].search(line) and not waived(waivers, relative, SHORTCUT_RULE[0]):
                findings.append(f"{relative}:{line_no}: banned shortcut marker")
            if path.suffix in {".ts", ".tsx", ".js", ".jsx"} and EMPTY_CATCH.search(line):
                if not waived(waivers, relative, "silent-except"):
                    findings.append(f"{relative}:{line_no}: silent empty catch")
        if path.suffix == ".py":
            try:
                tree = ast.parse(text, filename=str(path))
            except SyntaxError as exc:
                findings.append(f"{relative}: cannot parse ({exc})")
                continue
            if not waived(waivers, relative, "silent-except"):
                for line_no in silent_except_lines(tree):
                    findings.append(f"{relative}:{line_no}: silent except/pass")
    return findings


def check_gittrees_not_tracked() -> list[str]:
    """Fail when Git tracks any path under `.gittrees/`."""
    result = subprocess.run(
        ["git", "ls-files", "--", ".gittrees"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        return []
    return [
        f"tracked worktree path must not be committed: {path}"
        for path in result.stdout.splitlines()
        if path.strip()
    ]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Engineering guardrail checks")
    parser.add_argument("--base", default="", help="Base commit or branch for refactor gates")
    parser.add_argument(
        "--refactor",
        action="store_true",
        help="Enable deleted-assertion, skipped-test, and code-health non-regression checks",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    files = iter_files()
    waivers, findings = load_waivers()
    findings.extend(check_banned_test_names(files))
    findings.extend(check_python_unit_mirrors(files))
    findings.extend(check_source_bans(files, waivers))
    findings.extend(check_ui_waits(files, waivers))
    findings.extend(check_gittrees_not_tracked())
    if args.refactor:
        if not args.base:
            findings.append("refactor gate: --refactor requires --base")
        else:
            findings.extend(check_refactor_gates(args.base))
    if findings:
        sys.stderr.write("engineering guardrails failed:\n")
        for item in findings:
            sys.stderr.write(f"- {item}\n")
        return 1
    print("engineering guardrails passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

Pre-commit hook:

```yaml
- repo: local
  hooks:
    - id: engineering-guardrails
      name: engineering-guardrails
      entry: python scripts/check_engineering_guardrails.py
      language: system
      pass_filenames: false
```

CI step:

```yaml
- name: Engineering guardrails
  run: python scripts/check_engineering_guardrails.py
```

Refactoring pull request step:

```yaml
- name: Refactoring guardrails
  if: github.event_name == 'pull_request' && (contains(github.event.pull_request.labels.*.name, 'refactor') || startsWith(github.head_ref, 'refactor/'))
  env:
    BASE_SHA: ${{ github.event.pull_request.base.sha }}
  run: python scripts/check_engineering_guardrails.py --base "$BASE_SHA" --refactor
```

Run the refactoring step when the pull request is a behavior-preserving refactor. A feature pull request still runs the always-on checks.

### Equivalent hooks for TypeScript, JavaScript, and Go

Keep the same checks. Change only the parser and the import rule.

- TypeScript and JavaScript: reject the banned filenames above, including numbered UI specs. Require `src/orders/pricing.ts` to have `tests/orders/pricing.test.ts`. Keep `src/` for production code only. Parse imports with the TypeScript compiler API or `eslint` and fail when the test file does not import the mirrored module. Fail on `eslint-disable`, `@ts-ignore`, `@ts-expect-error`, shortcut markers, empty `catch {}`, and banned waits in UI specs. On a refactoring pull request, fail when `eslint` complexity, `jscpd` duplication, or file length is higher than on the base commit. Run `eslint`, `tsc --noEmit`, duplicate-code detection, unused-export detection, and `npm audit`.
- Go: reject banned filenames. Require `orders/pricing.go` to have `orders/pricing_test.go` in the same package. Fail when the test file does not use that package's exported unit. Fail on `//nolint`, shortcut markers, and ignored errors such as `_ = risky()`. On a refactoring pull request, fail when `gocyclo`, `dupl`, or `funlen` figures are higher than on the base commit. Run `golangci-lint` and `govulncheck`.

Record the language-specific command in `env.md`. A missing guardrail command is an init failure.

## 5. Starter templates

Use these starters during `init` or `data-init` when the repository does not already have the matching files. Copy the starter, then replace placeholder commands and owner names with the values recorded in `env.md`. Do not weaken a check that the repository already runs.

Pre-commit is a fast local seatbelt. It runs on the developer machine, on staged files, and a person or an agent can skip it with `--no-verify`. GitHub Continuous Integration (CI) plus branch protection is the unbypassable gate. A change reaches `main` only after those remote checks pass. Never treat a green pre-commit run as a substitute for CI.

### Starter 1: Fast `.pre-commit-config.yaml`

Keep this hook set under about 5 seconds on staged files only. It formats, runs a fast linter, scans for secrets with `gitleaks`, blocks large files, blocks a direct commit to `main`, checks merge-conflict markers and leftover debug statements, and runs the fast guardrail script from section 4.

Install once:

```bash
pre-commit install
```

```yaml
# .pre-commit-config.yaml
# Fast local seatbelt. Runs on staged files only.
# GitHub Continuous Integration (CI) plus branch protection is the unbypassable gate.
default_install_hook_types: [pre-commit]
fail_fast: false
repos:
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.8.6
    hooks:
      - id: ruff
        args: [--fix]
      - id: ruff-format

  - repo: https://github.com/gitleaks/gitleaks
    rev: v8.21.2
    hooks:
      - id: gitleaks

  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v5.0.0
    hooks:
      - id: check-added-large-files
        args: [--maxkb=500]
      - id: check-merge-conflict
      - id: debug-statements
      - id: trailing-whitespace
      - id: end-of-file-fixer

  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v5.0.0
    hooks:
      - id: no-commit-to-branch
        args: [--branch, main]

  - repo: local
    hooks:
      - id: engineering-guardrails
        name: engineering-guardrails
        entry: python scripts/check_engineering_guardrails.py
        language: system
        pass_filenames: false
        always_run: true
```

For a TypeScript or JavaScript repository, replace the `ruff` hooks with the project's fast linter, for example `npx eslint --max-warnings=0` on staged files, and keep `gitleaks`, the large-file block, `no-commit-to-branch`, the merge-conflict and debug-statement checks, and the guardrail script.

Do not put the full static type-checker, the full test suite, Static Application Security Testing (SAST), or the dependency vulnerability audit in this pre-commit file. Those belong in CI, where they cannot be skipped.

### Starter 2: Shared editor config

Commit these files so Cursor and Visual Studio Code (VS Code) lint, type-check, and format on save as soon as the folder opens. The examples cover Python with Ruff and Pyright, and TypeScript or JavaScript with ESLint and Prettier. Keep only the language block the repository uses. If the repository uses both, keep both.

`.vscode/extensions.json`:

```json
{
  "recommendations": [
    "charliermarsh.ruff",
    "ms-python.python",
    "ms-python.vscode-pylance",
    "dbaeumer.vscode-eslint",
    "esbenp.prettier-vscode"
  ]
}
```

Pyright ships with the Python language server named Pylance in this list. If the repository records `mypy` instead of Pyright, keep the Ruff extension and set the type checker in the editor to match `env.md`.

`.vscode/settings.json`:

```json
{
  "editor.formatOnSave": true,
  "editor.codeActionsOnSave": {
    "source.fixAll.eslint": "explicit",
    "source.organizeImports": "explicit"
  },
  "files.insertFinalNewline": true,
  "files.trimTrailingWhitespace": true,
  "[python]": {
    "editor.defaultFormatter": "charliermarsh.ruff",
    "editor.formatOnSave": true,
    "editor.codeActionsOnSave": {
      "source.fixAll.ruff": "explicit",
      "source.organizeImports.ruff": "explicit"
    }
  },
  "python.analysis.typeCheckingMode": "strict",
  "python.analysis.diagnosticMode": "workspace",
  "[javascript]": {
    "editor.defaultFormatter": "esbenp.prettier-vscode"
  },
  "[javascriptreact]": {
    "editor.defaultFormatter": "esbenp.prettier-vscode"
  },
  "[typescript]": {
    "editor.defaultFormatter": "esbenp.prettier-vscode"
  },
  "[typescriptreact]": {
    "editor.defaultFormatter": "esbenp.prettier-vscode"
  },
  "eslint.validate": [
    "javascript",
    "javascriptreact",
    "typescript",
    "typescriptreact"
  ],
  "eslint.useFlatConfig": true
}
```

Cursor Hooks, in `.cursor/hooks.json`, catch errors in the agent edit loop before a commit. Use them to run the fast linter or the guardrail script after the agent edits a file. They are a local check. CI plus branch protection remains the gate that a pull request cannot skip.

Example `.cursor/hooks.json`:

```json
{
  "version": 1,
  "hooks": {
    "afterFileEdit": [
      {
        "command": "python scripts/check_engineering_guardrails.py"
      }
    ]
  }
}
```

Replace the command with the fast linter recorded in `env.md` when that is the check the agent loop should run. Do not put secrets in hook commands.

### Starter 3: Authoritative GitHub Actions CI, branch protection, and `CODEOWNERS`

CI runs the full check set on every pull request. Branch protection requires those checks. When branch protection also requires a code-owner review, that review must exist before merge. A coding agent cannot skip this gate, cannot weaken its own checks, and cannot use `--admin`. A path change alone does not block a Green merge.

The workflow runs:

- the full linter and formatter
- the static type-checker
- the test-mirroring and Abstract Syntax Tree (AST) import guardrail from section 4
- unit tests and integration tests, with a diff-coverage floor on the changed lines
- Static Application Security Testing (SAST)
- a secrets scan
- a dependency vulnerability audit
- a pull request size cap of 800 changed production lines, excluding tests, lockfiles, generated files, and docs
- user interface tests as a required check when the repository has a user interface, including the three-run stability gate
- refactoring gates on a behavior-preserving refactor: no deleted or skipped tests, and complexity, duplication, and length stay lower or equal

`.github/workflows/ci.yml`:

```yaml
name: ci

on:
  pull_request:
    branches: [main]
  push:
    branches: [main]

permissions:
  contents: read
  pull-requests: read

jobs:
  lint-and-types:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Install
        run: pip install ruff mypy
      - name: Full linter and formatter
        run: |
          ruff check .
          ruff format --check .
      - name: Static type-checker
        run: mypy .

  guardrails-and-tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Test-mirroring and Abstract Syntax Tree import guardrail
        run: python scripts/check_engineering_guardrails.py
      - name: Refactoring guardrails
        if: github.event_name == 'pull_request' && (contains(github.event.pull_request.labels.*.name, 'refactor') || startsWith(github.head_ref, 'refactor/'))
        env:
          BASE_SHA: ${{ github.event.pull_request.base.sha }}
        run: python scripts/check_engineering_guardrails.py --base "$BASE_SHA" --refactor
      - name: Unit tests
        run: pytest tests --ignore=tests/integration --ignore=tests/e2e
      - name: Integration tests
        run: pytest tests/integration
      - name: End-to-end tests
        run: pytest tests/e2e
      - name: Diff coverage floor
        run: |
          pip install diff-cover pytest-cov
          pytest --cov --cov-report=xml
          diff-cover coverage.xml --compare-branch=origin/main --fail-under=80

  security:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - name: Static Application Security Testing
        uses: github/codeql-action/analyze@v3
        with:
          languages: python
      - name: Secrets scan
        uses: gitleaks/gitleaks-action@v2
      - name: Dependency vulnerability audit
        run: pip install pip-audit && pip-audit

  pull-request-size:
    if: github.event_name == 'pull_request'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - name: Pull request size cap
        env:
          BASE_SHA: ${{ github.event.pull_request.base.sha }}
          HEAD_SHA: ${{ github.event.pull_request.head.sha }}
        run: |
          changed=$(git diff --numstat "$BASE_SHA"..."$HEAD_SHA" | awk '
            $3 ~ /^tests\// { next }
            $3 ~ /package-lock\.json$/ { next }
            $3 ~ /pnpm-lock\.yaml$/ { next }
            $3 ~ /yarn\.lock$/ { next }
            $3 ~ /poetry\.lock$/ { next }
            $3 ~ /uv\.lock$/ { next }
            $3 ~ /Cargo\.lock$/ { next }
            $3 ~ /go\.sum$/ { next }
            $3 ~ /\.md$/ { next }
            $3 ~ /^docs\// { next }
            $3 ~ /generated/ { next }
            { added += $1; deleted += $2 }
            END { print added + deleted + 0 }
          ')
          echo "Changed production lines: $changed"
          if [ "$changed" -gt 800 ]; then
            echo "lane=yellow"
            echo "Pull request exceeds the 800 production-line cap. Yellow: the agent auto-splits or otherwise resolves this before merge. This is not a Red Continuous Integration failure."
            exit 0
          fi
          echo "lane=green"

  ui-tests:
    if: github.event_name == 'pull_request'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: "22"
      - name: Install
        run: npm ci
      - name: User interface tests with three-run stability gate
        run: npx playwright test --repeat-each=3
```

Include the `ui-tests` job only when the repository has a user interface. Replace the Playwright command with the user interface test command and repeat-run flag recorded in `env.md`. Make `ui-tests` a required branch-protection check when that job exists. The refactoring guardrail step runs when the pull request has a `refactor` label or the branch name starts with `refactor/`.

Replace the Python commands with the commands recorded in `env.md` when the repository is TypeScript, JavaScript, or Go. Wire the check categories the repository can run. A missing category is not a merge stop. Record the size cap in `env.md` if the repository uses a different limit. The default is 800 changed production lines, excluding tests, lockfiles including `uv.lock`, generated files, and docs, matching `auto-pr-merge` 1.7. A count over 800 emits `lane=yellow` for agent auto-split or resolution. It does not fail Continuous Integration as Red. A value of `0` in `.github/auto-merge.yml` disables the cap only when the owner set that value on purpose. If a planned change would exceed the cap, split it into smaller story-point slices before opening the pull request.

For a TypeScript repository, the matching commands are `npx eslint .`, `npx tsc --noEmit`, the language guardrail hook, the unit and integration test commands, `npm audit --omit=dev`, and a CodeQL language of `javascript-typescript`.

Branch protection on `main` must:

- require a pull request
- require the CI checks above to pass
- require branches to be up to date before merge
- require review from Code Owners
- block force pushes and deletion
- disallow bypassing the checks, including for administrators

`.github/CODEOWNERS` can still require a code-owner review on sensitive files. Replace `@your-org/owners` with the human owner or team. A coding agent is not a code owner. Touching one of these paths is not by itself a reason to refuse a Green merge.

```
# .github/CODEOWNERS
# A code owner reviews changes to these paths when branch protection requires it.
.github/workflows/          @your-org/owners
.github/CODEOWNERS          @your-org/owners
.github/auto-merge.yml      @your-org/owners
.security/waivers.yml       @your-org/owners
CODEOWNERS                  @your-org/owners
ruff.toml                   @your-org/owners
.ruff.toml                  @your-org/owners
pyproject.toml              @your-org/owners
mypy.ini                    @your-org/owners
pyrightconfig.json          @your-org/owners
eslint.config.js            @your-org/owners
eslint.config.mjs           @your-org/owners
.pre-commit-config.yaml     @your-org/owners
.gitleaks.toml              @your-org/owners
scripts/check_engineering_guardrails.py @your-org/owners
guardrail-waivers.json      @your-org/owners
**/auth/**                  @your-org/owners
**/authentication/**        @your-org/owners
**/authorization/**         @your-org/owners
**/payments/**              @your-org/owners
**/billing/**               @your-org/owners
**/migrations/**            @your-org/owners
**/alembic/**               @your-org/owners
```

Add the repository's real linter, formatter, and security config paths if they use other filenames. Keep the workflow, `CODEOWNERS`, guardrail script, authentication, authorization, payments, billing, and database migration review rules when branch protection requires a code-owner review. Those path rules do not by themselves block a Green merge.

## Legend

- **AST:** Abstract Syntax Tree, the parsed structure of source code.
- **CI:** continuous integration, automated checks that run when code changes.
- **CSS:** Cascading Style Sheets, the rules that style a page.
- **DOM:** Document Object Model, the tree of elements a browser or user interface toolkit exposes.
- **SAST:** Static Application Security Testing, a scan of source code for security flaws without running the program.
- **TDD:** Test-Driven Development, writing the failing test before the production code.
- **UI:** user interface, the screens a person uses.
- **VS Code:** Visual Studio Code, the editor whose settings files Cursor also reads.
- **XPath:** XML Path Language, a path query over a document tree.
