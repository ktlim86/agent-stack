# Engineering guardrails

Every playbook that writes, builds, or verifies code follows this file. `references/core-standards.md` still wins if two files disagree. These rules are mechanical: continuous integration (CI) and pre-commit must fail when a check fails. Prose-only compliance is not enough.

Spell the full term first. Continuous integration (CI) means automated checks that run when code changes. Test-Driven Development (TDD) means writing the failing test before the production code. An Abstract Syntax Tree (AST) is the parsed structure of source code.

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
| `src/orders/pricing.ts` | `src/orders/pricing.test.ts` |
| `orders/pricing.go` | `orders/pricing_test.go` |

Integration tests live in `tests/integration/`. End-to-end tests live in `tests/e2e/`. Name those files after the workflow or contract, never after a number or ticket.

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
"""

from __future__ import annotations

import ast
import json
import re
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
}
NON_UNIT_DIR_NAMES = {"integration", "e2e", "end-to-end"}
SCAN_SUFFIXES = {".py", ".pyi", ".ts", ".tsx", ".js", ".jsx", ".go", ".rs"}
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
    r")$",
    re.IGNORECASE,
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
    )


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


def main() -> int:
    files = iter_files()
    waivers, findings = load_waivers()
    findings.extend(check_banned_test_names(files))
    findings.extend(check_python_unit_mirrors(files))
    findings.extend(check_source_bans(files, waivers))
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

### Equivalent hooks for TypeScript, JavaScript, and Go

Keep the same four checks. Change only the parser and the import rule.

- TypeScript and JavaScript: reject the banned filenames above. Require `src/orders/pricing.ts` to have `src/orders/pricing.test.ts` or `tests/orders/pricing.test.ts`. Parse imports with the TypeScript compiler API or `eslint` and fail when the test file does not import the mirrored module. Fail on `eslint-disable`, `@ts-ignore`, `@ts-expect-error`, shortcut markers, and empty `catch {}`. Run `eslint`, `tsc --noEmit`, duplicate-code detection, unused-export detection, and `npm audit`.
- Go: reject banned filenames. Require `orders/pricing.go` to have `orders/pricing_test.go` in the same package. Fail when the test file does not use that package's exported unit. Fail on `//nolint`, shortcut markers, and ignored errors such as `_ = risky()`. Run `golangci-lint` and `govulncheck`.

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

CI runs the full check set on every pull request. Branch protection requires those checks, and it requires a review from a code owner on the protected paths. A coding agent cannot skip this gate, and it cannot auto-merge a change that weakens its own checks.

The workflow runs:

- the full linter and formatter
- the static type-checker
- the test-mirroring and Abstract Syntax Tree (AST) import guardrail from section 4
- unit tests and integration tests, with a diff-coverage floor on the changed lines
- Static Application Security Testing (SAST)
- a secrets scan
- a dependency vulnerability audit
- a pull request size cap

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
      - name: Unit tests
        run: pytest tests --ignore=tests/integration --ignore=tests/e2e
      - name: Integration tests
        run: pytest tests/integration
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
          changed=$(git diff --numstat "$BASE_SHA" "$HEAD_SHA" | awk '{ added += $1; deleted += $2 } END { print added + deleted + 0 }')
          echo "Changed lines: $changed"
          if [ "$changed" -gt 800 ]; then
            echo "Pull request exceeds the 800-line cap."
            exit 1
          fi
```

Replace the Python commands with the commands recorded in `env.md` when the repository is TypeScript, JavaScript, or Go. Keep every check category. Record the size cap in `env.md` if the repository uses a different limit. The 800-line figure is a starter cap, not a reason to split a change that the owner already sized.

For a TypeScript repository, the matching commands are `npx eslint .`, `npx tsc --noEmit`, the language guardrail hook, the unit and integration test commands, `npm audit --omit=dev`, and a CodeQL language of `javascript-typescript`.

Branch protection on `main` must:

- require a pull request
- require the CI checks above to pass
- require branches to be up to date before merge
- require review from Code Owners
- block force pushes and deletion
- disallow bypassing the checks, including for administrators

`.github/CODEOWNERS` protects the files a coding agent could otherwise edit to weaken its own checks or to auto-merge a high-risk path. Replace `@your-org/owners` with the human owner or team. A coding agent is not a code owner.

```
# .github/CODEOWNERS
# A human owner must review changes to these paths.
.github/workflows/          @your-org/owners
.github/CODEOWNERS          @your-org/owners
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

Add the repository's real linter, formatter, and security config paths if they use other filenames. Keep the workflow, `CODEOWNERS`, guardrail script, authentication, authorization, payments, billing, and database migration rules.

## Legend

- **AST:** Abstract Syntax Tree, the parsed structure of source code.
- **CI:** continuous integration, automated checks that run when code changes.
- **SAST:** Static Application Security Testing, a scan of source code for security flaws without running the program.
- **TDD:** Test-Driven Development, writing the failing test before the production code.
- **VS Code:** Visual Studio Code, the editor whose settings files Cursor also reads.
