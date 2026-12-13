---
name: write-clean-codes
description: >-
  Enforce clean, modular, SOLID/DRY engineering and mandatory unit/E2E testing
  whenever writing, refactoring, or reviewing application or research code.
  Use when implementing features, building modules, fixing bugs, or when
  delegated by workflow skills such as quant-mode. Do NOT trigger
  for pure Q&A, documentation-only edits, or non-code tasks.
---
# write-clean-codes

Version: 1.1 (2026-12-13)

## 1. Reusability & Architecture (SOLID / DRY)
- **Search Before Writing:** Inspect the repository for existing loaders, utilities, helpers, and base abstractions. Reuse or extend them instead of reimplementing.
- **Single Responsibility (SRP):** Keep modules, classes, and functions small and focused on one clear job. Use shallow nesting and early returns.
- **No Duplication (DRY):** If two code blocks share the same logic, extract a single parameterized helper.
- **Detailed Comments & Docstrings:**
  - Add clear docstrings to every module, class, and public function (purpose, parameters, return values, and exceptions raised).
  - Add detailed inline comments for non-obvious business logic, invariants, edge-case guards, and *why* a design choice was made.
- **SOLID & Static Linting Gate:** Run the project's linter, formatter, and type-checker (e.g., `uv run ruff check`, `uv run mypy` / `pyright`, or complexity checks) to catch unused imports, overly complex functions, and SOLID/style violations before running tests.

## 2. Testing & Zero-Bypass Rule
- **Test One Thing at a Time:** Every unit test and E2E test must verify **one specific behavior or scenario** with a descriptive name and focused assertions—never bundle unrelated behaviors into a single test.
- **Unit Tests (with Stubs & Mocks):** Isolate the unit under test from external dependencies (network, APIs, databases, filesystem, system clock) using **test stubs and mocks**. Cover normal behavior plus specific boundary conditions (empty inputs, nulls/`NaN`, zero/negative values, divide-by-zero, malformed schemas).
- **E2E Tests:** Test **one specific end-to-end flow** per test case on representative inputs from ingestion to output.
- **Environment Check:** Verify the project's test runner is available (e.g., `uv run pytest` or `pytest`) before running checks; do not assume tools are globally installed.
- **Zero-Bypass Rule:** Never mark a task complete or proceed to downstream execution if any unit or E2E test fails. Fix the root cause and re-run until green.

## 3. Pre-Completion Verification Checklist
Before finishing or handing off code:
- [ ] Existing codebase helpers reused where applicable; no duplicated logic added.
- [ ] Functions are small, type-annotated, and free of dead/debug code.
- [ ] Detailed docstrings and inline comments added for all non-obvious logic and public interfaces.
- [ ] Linter and type-checker pass with zero errors/warnings.
- [ ] Unit tests (isolated with stubs/mocks) and E2E tests added/updated, each testing one specific behavior.
- [ ] Full relevant test suite executed after the final edit and passing.

## Change log
- 1.0 (2026-11-29): Initial release extracted as a reusable engineering & testing standard.
- 1.1 (2026-12-13): Point the description at `quant-mode` instead of the removed `quant-autonomous-research`.
