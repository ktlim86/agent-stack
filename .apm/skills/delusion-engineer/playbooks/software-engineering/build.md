# Playbook: build

Implement one vertical slice that a user or caller can exercise end to end. One slice is one pull-request-sized change.

## Before you start
Do not start this playbook until `init` has run and a locked specification exists. If either is missing, stop, say so in one line, and run `playbooks/software-engineering/init.md` or `playbooks/software-engineering/spec.md` first. Read `references/core-standards.md` and the matching stack reference. Work on a feature branch. Never push to `main`.

## When to use
The owner says "build this", "implement the slice", "write the code", or `spec` has locked the design and the next step is implementation.

## Inputs
- The locked specification.
- `env.md` check commands and the matching stack reference.
- The current repository and branch.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Then list the small numbered steps, each with one action, one observable check, and what it depends on. Use a task-based list by default. Show a feature map only when the user asks for one. Record the plan in the work ledger.
2. **Name the slice.** One user-visible or caller-visible path, small enough for one pull request. Write what "done" means for this slice, taken from the specification. When the locked specification is a multi-part build, follow `references/agile-templates.md`: use `docs/prd/prd_XXXX.md`, `docs/stories/story_YYYY.md`, and `feature-map.yaml` for parallel execution. Run independent story cards in the recorded wave order. Give each worker non-overlapping `owned_paths`. Record real `started_at`, `completed_at`, and `actual_duration` from command or run timestamps. Never invent a duration. Include the story points versus actual completion duration table in the build note.
3. **Hand the code to a Cursor coding agent.** Follow `delegate-coding-cursor`, `hand-off` and `hand-back`, with the same task ID. The brief includes the specification slice, the Code standard, the matching stack reference, the strict linter rules, the minimal-comment rule, the `step-by-step` plan, and the tests that must pass. Do not write the production code yourself in chat.
4. **Hold the code to `write-clean-codes` and the Code standard.** Clean modular SOLID (single responsibility, open for extension, substitutable parts, small interfaces, depend on abstractions) and DRY (don't repeat yourself) architecture, static linting, unit tests and end-to-end tests. Use `code-refactor` if the slice would copy existing logic. Comments stay minimal: a brief note on a function's purpose and contract only. No extra inline comments, `TODO`s, hack explanations, or change-history notes. If `write-clean-codes` asks for extra comments, `references/core-standards.md` wins.
5. **Follow the stack reference.** Load `references/stacks/web.md`, `mobile.md`, `backend.md`, `data.md` or `infra.md` as the work requires. Do not copy those skills' content into the brief; name them.
6. **Run the checks.** Lint, formatter, static analysis, type-check, unit tests, integration tests, and an end-to-end check of the slice on the real artifact. Enforce the strict linter rules from `init`. Never disable or suppress a linter rule as a shortcut. If a check fails, run `playbooks/software-engineering/debug.md`. Carry out the numbered steps in order. Mark a step done only when its check passes. If a step is wrong or missing, update the written steps before continuing.
7. **Open or update the pull request** through `git`. Do not merge. Do not deploy to production.

## Skills used
- `delusion-engineer` references: `core-standards.md`, `references/agile-templates.md` when the build has more than one part, and the matching stack file
- `work-ledger`
- `step-by-step`
- `hand-off` and `hand-back`
- `delegate-coding-cursor`
- `write-clean-codes`
- `code-refactor`, when eliminating duplication
- `git`
- The stack skills named in the matching stack reference

## Verification gate
- The `step-by-step` big picture and numbered checkable step list were written before execution, and each step's check was recorded.
- A multi-part build used `prd_XXXX.md`, `story_YYYY.md`, and `feature-map.yaml` from `references/agile-templates.md`. Parallel workers owned non-overlapping paths. Each story card and wave has real `started_at`, `completed_at`, and `actual_duration` values. The build note includes the story points versus actual completion duration table. No duration was invented.
- The slice matches the locked specification. Any difference is a new specification version or a listed gap.
- Code was written through `delegate-coding-cursor` and reviewed against `write-clean-codes` and the Code standard.
- Strict linter, formatter and static-analysis rules passed. No linter rule was disabled or suppressed.
- Comments are limited to a brief note on each function's purpose and contract. No `TODO`s, hack notes, or change-history comments remain.
- Lint, type-check, unit, integration and end-to-end checks passed, with the commands and output recorded.
- The work is on a feature branch. Nothing was pushed to `main`. No production deploy happened.
- No secret appears in the diff, logs or ledger.

## Output
A short build note: the slice, the branch, the pull request link if one exists, the checks that ran and their results, any gap against the specification, the Feature Map wave plan and the story points versus actual completion duration table when the build had more than one part, and the next playbook (`verify`, or `debug` if a check failed).

## Legend

- **DAG:** Directed Acyclic Graph, a graph of dependencies with no loops.
- **DRY:** don't repeat yourself; each piece of logic lives in one place.
- **PRD:** Product Requirements Document, the written specification of what the product or change must deliver and why.
- **SOLID:** five design rules named in step 4.
