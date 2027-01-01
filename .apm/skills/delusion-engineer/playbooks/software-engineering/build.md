# Playbook: build

Implement one vertical slice that a user or caller can exercise end to end. One slice is one pull-request-sized change.

## Before you start
Do not start this playbook until `init` has run and a locked specification exists. If either is missing, stop, say so in one line, and run `playbooks/software-engineering/init.md` or `playbooks/software-engineering/spec.md` first. Read `references/core-standards.md`, `references/engineering-guardrails.md`, and the matching stack reference. Also read `auto-pr-merge` 1.7 and `references/ready-to-merge.md`: the 7 Good Pull Request criteria, the traffic-light lanes, and the 800-line production diff cap. Use the Execution Adapter recorded in `env.md`: the host-specific coding, parallel-build, and run paths. Work on a feature branch. Never push to `main`.

## When to use
The owner says "build this", "implement the slice", "write the code", or `spec` has locked the design and the next step is implementation.

## Inputs
- The locked specification.
- `env.md` check commands, the Execution Adapter, and the matching stack reference.
- The current repository and branch.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Work from the Feature Map in `feature-map.yaml`. Then list the small numbered steps, each with one action, one observable check, and what it depends on. Record the plan in the work ledger.
1b. **Capture the before metrics.** At the start, pick the relevant metrics from `references/core-standards.md` section "How 1000x is measured" for this slice. Never ask the owner which metrics to use. Measure each relevant metric with a recorded command and input, and save the before figures.
2. **Name the slice from the Feature Map.** One user-visible or caller-visible path, small enough for one pull request. Keep the production diff at or under 800 changed production lines, excluding tests, lockfiles, generated files, and docs. If the slice would exceed that cap, stop and split it into smaller story-point slices before writing more code. Write what "done" means for this slice, taken from the specification. Always follow `references/agile-templates.md`: use `docs/prd/prd_XXXX.md`, `docs/stories/story_YYYY.md`, and `feature-map.yaml`. A single-part slice still uses its one-story map. Run independent story cards in the recorded sprint order. Give each worker non-overlapping `owned_paths`. Record real `started_at`, `completed_at`, and `actual_duration` from command or run timestamps. Never invent a duration. Include the story points versus actual completion duration table in the build note.
2b. **Create worktrees under `.gittrees/` when the host uses Git worktrees.** Read the parallel build path from `env.md`. When that path uses Git worktrees, first confirm `.gittrees/` is listed in the project's `.gitignore`. If it is missing, add it idempotently and do not create any worktree until that ignore is in place. Create every worktree at `<project root>/.gittrees/<name>`, where `<name>` is the Feature Map story id or sprint id. Record that path on the matching Feature Map entry so the map shows which worktree owns which feature. After that worktree's branch is merged, run `git worktree remove` on that path and then `git worktree prune`, and set the Feature Map `worktree` field back to `null`. When the host has no local Git, including a cloud agent or a query-only host, do not create worktrees. Use separate branches or sequential sprints, as recorded in `env.md`.
3. **Write the failing tests first.** Follow Test-Driven Development, writing the failing test before the code (TDD). Put each unit test in the mirrored test file named after the production module or class, under `tests/`, never colocated in `src/`. Import the real target class or module. Cover the happy path, the unhappy path, and edge or safeguarding cases. Append a regression test to the existing mirrored file. Check every piece of tested code before opening a pull request. Do not create `test_0001.py` or another numbered, generic, or ticket-named test file. Follow `references/engineering-guardrails.md`.
4. **Hand the code through the Execution Adapter.** Read the coding path from `env.md`. When the host is Cursor or Grok Bot, the default is `delegate-coding-cursor`. Follow `hand-off` and `hand-back` with the same task ID. The brief includes the specification slice, the Code standard, `references/engineering-guardrails.md`, the matching stack reference, the strict linter rules, the minimal-comment rule, the Test-Driven Development tests, the `step-by-step` plan, and the tests that must pass. Do not write the production code yourself in chat when the recorded coding path delegates it.
5. **Hold the code to `write-clean-codes` and the Code standard.** Clean modular SOLID (single responsibility, open for extension, substitutable parts, small interfaces, depend on abstractions) and DRY (don't repeat yourself) architecture, static linting, unit tests and end-to-end tests. If the slice needs structural cleanup, stop and run `playbooks/shared/refactor.md` as a separate pull request. Never mix feature or behavior changes and structural refactoring on this branch. Comments stay minimal: a brief note on a function's purpose and contract only. No extra inline comments, `TODO`s, hack explanations, or change-history notes. If `write-clean-codes` asks for extra comments, `references/core-standards.md` wins.
6. **Follow the stack reference.** Load `references/stacks/web.md`, `mobile.md`, `backend.md`, `data.md` or `infra.md` as the work requires. Do not copy those skills' content into the brief; name them.
7. **Run the checks.** Lint, formatter, static analysis, type-check, the mechanical engineering guardrail script, unit tests, integration tests, and an end-to-end check of the slice on the real artifact. When the slice changes a user interface, also follow `playbooks/software-engineering/ui-test.md` for the changed screens. Enforce the strict linter rules from `init`. Never disable or suppress a linter rule as a shortcut. Do not claim the slice is built until the linter and the test-structure guardrail check both pass. If a check fails, run `playbooks/software-engineering/debug.md`. Carry out the numbered steps in order. Mark a step done only when its check passes. If a step is wrong or missing, update the written steps before continuing.
7b. **Capture the after metrics and show the table.** At the end, measure the same metrics with the same command and the same input used for the before figures. Show the report table from `references/core-standards.md` section "How 1000x is measured": `Metric | Goal | Before | After | Ratio | Hit?`. If a 1000x goal was missed, show the real ratio and the blocker to the next 10x. Do not round up. Never write "perfect" or "1000x" without a measured number, command and input behind it.
8. **Open or update the pull request** through `git`. Fill a complete description: what changed, why, exact verification commands and test counts, and any user-facing or configuration impact. Link the story card or specification. Do not deploy to production. Run the Maker pre-flight checklist in `references/ready-to-merge.md` before the pull request opens. The Maker opens the pull request and never merges, never arms auto-merge, and never approves. If the pull request is Green, the Checker follows `auto-pr-merge` 1.7: read the full diff and merge straight away, with no Large Language Model Checker loop. A workflow, config, security, guardrail, migration, or trading file change can still be Green. A missing CI category is not a stop. After a version-changing merge, the Checker confirms the tag and release created by the release workflow. If it is Yellow, the Checker sends the work back to the Maker (split, justify a new dependency, or fix). Once the Yellow check is done and CI is green, the Checker merges, even if the dependency, schema, or interface file stays in the diff. If Continuous Integration is not green, the Maker fixes the real cause, then the Checker waits for Green and merges. If it is Red, inspect why at `medium` reasoning, never bypass a red check, and flag out to the human owner only for genuine doubt, waiver approval, or a safeguard stop. After owner guidance and Green Continuous Integration, the Checker merges.

## Skills used
- `delusion-engineer` references: `core-standards.md`, `engineering-guardrails.md`, `ready-to-merge.md`, `references/agile-templates.md`, and the matching stack file
- `work-ledger`
- `step-by-step`
- `hand-off` and `hand-back`
- `delegate-coding-cursor`, when the Execution Adapter coding path names it
- `write-clean-codes`
- `code-refactor`, when eliminating duplication
- `playbooks/shared/refactor.md`, when structural cleanup must land as a separate pull request
- `playbooks/software-engineering/ui-test.md`, when the slice changes a user interface
- `git`
- The stack skills named in the matching stack reference

## Verification gate
- The `step-by-step` big picture and numbered checkable step list were written before execution, and each step's check was recorded.
- The build used `prd_XXXX.md`, `story_YYYY.md`, and `feature-map.yaml` from `references/agile-templates.md`. Parallel workers owned non-overlapping paths. Each story card and sprint has real `started_at`, `completed_at`, and `actual_duration` values. The build note includes the story points versus actual completion duration table. No duration was invented.
- When the host used Git worktrees, every worktree lived under `<project root>/.gittrees/`, `.gittrees/` was ignored before any worktree was created, each Feature Map entry named the worktree that owned it, and a merged worktree was removed with `git worktree remove` and `git worktree prune`. When the host had no local Git, the build used separate branches or sequential sprints.
- The slice matches the locked specification. Any difference is a new specification version or a listed gap.
- Code was written through the Execution Adapter coding path recorded in `env.md` and reviewed against `write-clean-codes` and the Code standard. In Cursor or Grok Bot, that path was `delegate-coding-cursor` unless `env.md` recorded a different host capability.
- Failing tests were written first in the mirrored test file under `tests/`, imported the real target class or module, and covered the happy path, the unhappy path, and edge or safeguarding cases. Every piece of tested production code has that mirrored test.
- The production diff is at or under 800 changed production lines, excluding tests, lockfiles, generated files, and docs, or the slice was split before the pull request opened.
- Strict linter, formatter and static-analysis rules passed. The mechanical engineering guardrail check passed. No linter rule was disabled or suppressed.
- Comments are limited to a brief note on each function's purpose and contract. No `TODO`s, hack notes, or change-history comments remain.
- Lint, type-check, guardrail, unit, integration and end-to-end checks passed, with the commands and output recorded. A user interface change also passed `playbooks/software-engineering/ui-test.md`. Structural cleanup, if any, landed on a separate refactoring pull request.
- Before metrics were captured at the start and after metrics at the end, with the same command and the same input, for the relevant metrics in `references/core-standards.md` section "How 1000x is measured". The report shows the `Metric | Goal | Before | After | Ratio | Hit?` table. A missed 1000x goal shows the real ratio and the blocker to the next 10x.
- The work is on a feature branch. Nothing was pushed to `main`. No production deploy happened.
- No secret appears in the diff, logs or ledger.

## Output
A short build note: the slice, the branch, the pull request link if one exists, the checks that ran and their results, the `Metric | Goal | Before | After | Ratio | Hit?` table from `references/core-standards.md` section "How 1000x is measured", any gap against the specification, the Feature Map sprint plan, any `.gittrees/` worktree paths, and the story points versus actual completion duration table, and the next playbook (`verify`, or `debug` if a check failed).

## Legend

- **DAG:** Directed Acyclic Graph, a graph of dependencies with no loops.
- **DRY:** don't repeat yourself; each piece of logic lives in one place.
- **PRD:** Product Requirements Document, the written specification of what the product or change must deliver and why.
- **Execution Adapter:** the host-specific coding, parallel-build, and run paths recorded in `env.md`.
- **SOLID:** five design rules named in step 5.
- **TDD:** Test-Driven Development, writing the failing test before the code.
