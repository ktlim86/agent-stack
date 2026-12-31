# Ready to merge

The Maker runs this pre-flight checklist before opening any Pull Request (PR), the review request that asks to bring a branch into the default branch. Every item must pass, or the Maker records the exact gap and fixes it before the PR opens.

Spell the full term first. Continuous Integration (CI) means automated checks that run when code changes. Static Application Security Testing (SAST) means a scan of source code for security flaws without running the program. An Architecture Decision Record (ADR) is a short written note of a design choice and why it was made. End-to-End (E2E) testing means exercising the real user or caller path on the real artifact. Structured Query Language (SQL) is the language used to query a relational database. Maker-Checker means the agent that wrote the change cannot approve that same change.

## Software engineering

1. **Lint, format, and type-check pass.** No new suppressions without a live waiver in `guardrail-waivers.json`. No `TODO`, `FIXME`, or `HACK`. No swallowed errors.
2. **Clean and secure code.** SAST, secrets scan, and dependency audit pass. Any unfixable vulnerability requires a human-approved, time-bound waiver in `.security/waivers.yml` (max 14 days for critical or high, max 30 days for medium or low, default 30 days, never permanent).
3. **Documentation up to date.** Update `README.md`, config examples, and `CHANGELOG.md` or version entries whenever user-facing behavior or schemas change. Update ADRs if the repository keeps them.
4. **Engineering principles strictly followed.** SOLID (single responsibility, open for extension, substitutable parts, small interfaces, depend on abstractions) and DRY (don't repeat yourself), modular code, cyclomatic complexity at or below 10, and a passing duplicate-code check. TypeScript unit tests live in `tests/` mirroring `src/` (for example `tests/orders/pricing.test.ts`). Refactors go on their own PR.
5. **Thorough testing.** Unit, integration, and E2E tests pass. A bug fix includes a regression test. User Interface (UI) changes pass `playbooks/software-engineering/ui-test.md` (3 consecutive passes, desktop and mobile viewports, accessibility). Reproduce a flaky test and fix it at the root cause. Never skip or weaken a test.
6. **Dependency hygiene.** Justify any new dependency and keep lockfiles synced.
7. **Rollback and reversibility.** Test schema or database migrations with apply plus rollback on a non-production database. Keep the PR safely revertible with `git revert`.
8. **Worktrees stay untracked.** The pull request must not add or change any path under `.gittrees/`. `.gittrees/` must be listed in the project's `.gitignore`. A tracked worktree path is a safeguard stop.

## Data engineering additions

Apply these extra checks when the PR changes a pipeline, contract, schema, SQL, or data job:

- SQL lint and format pass, using the tool recorded in `env.md` (for example `sqlfluff`).
- Schema and migration tests: apply plus rollback on a non-production database, plus a schema backward-compatibility check.
- Data contract validation plus data quality checks: freshness, nulls, uniqueness, ranges, and reconciliation.
- Idempotency rerun plus a resumable backfill test.
- Lineage and runbook updated.
- Config-driven settings and thresholds. No hardcoded credentials, paths, or magic numbers.
- No unpartitioned full-table scans or N+1 lookups.
- Masked fixtures for confidential or restricted data.
- Day 1 observability: logging and alerting checks before certification.
- Schema or contract changes are Yellow (the agent auto-checks and resolves). A database migration is not Red solely because that path changed. If Continuous Integration is green, the Checker merges.

## Traffic-light merge alignment

Keep the PR at or under **800 changed production lines**, excluding tests, lockfiles including `uv.lock`, generated files, and docs.

- **Green** (every CI check that ran is green, at least one check exists, and deterministic Layer 1 checks pass): the Checker reads the full diff, then merges straight away. No Large Language Model (LLM) Checker loop. A workflow, `CODEOWNERS`, config, security, guardrail, migration, or trading file change can still be Green. A missing CI category can still be Green; cover that gap where you can and name it in the report.
- **Yellow** (for example more than 800 production lines, a new dependency, or an additive schema or public interface change): auto-check and resolve within the agent (split the PR, verify or justify the dependency, run the internal check and fix). Once the Yellow check is done and CI is green, the Checker merges, even if the dependency, schema, or interface file stays in the diff. An over-cap Yellow still needs a split first. Do not escalate Yellow to the human owner.
- **Red** (genuine doubt, a security waiver that still needs owner approval, a leaked secret, zero CI checks, or another safeguard stop; or failed CI the agent cannot fix): inspect why at `medium` reasoning, never bypass red CI, and flag out to the human owner with the PR link, the exact question, and a recommendation. Red is the only lane that escalates to the human. After the owner gives guidance and CI is green, the Checker merges.

Follow `auto-pr-merge` 1.7 for the merge gates after this checklist passes. A missing `.github/auto-merge.yml` does not make the lane Red. After a version-changing merge, the Checker confirms the tag and release created by the release workflow.

## Legend

- **ADR:** Architecture Decision Record, a short written note of a design choice and why it was made.
- **CI:** Continuous Integration, automated checks that run when code changes.
- **DRY:** don't repeat yourself; each piece of logic lives in one place.
- **E2E:** End-to-End, exercising the real user or caller path on the real artifact.
- **LLM:** Large Language Model, used here only when a Red or failed PR must be inspected.
- **Maker-Checker:** a two-role control. The Maker creates or updates the work. The Checker is a different reviewer who verifies it.
- **PR:** Pull Request, the review request that asks to bring a branch into the default branch.
- **SAST:** Static Application Security Testing, a scan of source code for security flaws without running the program.
- **SOLID:** five design rules named in the software engineering checklist.
- **SQL:** Structured Query Language, the language used to query a relational database.
- **UI:** User Interface, the screens a person uses.
