# Playbook: refactor

Restructure existing code while keeping every external behavior and public contract the same. One refactoring pull request changes structure only. Feature work and behavior changes belong on a different pull request. This single playbook is shared by software engineering and data engineering. Do not copy it into a second data playbook.

This playbook follows `code-refactor` for extraction size, `write-clean-codes` for Single Responsibility, Open-Closed, Liskov Substitution, Interface Segregation, Dependency Inversion (SOLID) and Don't Repeat Yourself (DRY), and `references/engineering-guardrails.md` for the mechanical gates.

## Before you start
Do not start this playbook until the matching init has run for this workspace. For general software engineering, that is `playbooks/software-engineering/init.md`. For data engineering, that is `playbooks/data-engineering/data-init.md`. If `env.md` or `README.md` is missing, run the matching init first. Read `references/core-standards.md` and `references/engineering-guardrails.md`. Load `references/stacks/data.md` when the work is a data pipeline, transformation script, or callable script. Use the Execution Adapter recorded in `env.md`: the host-specific coding, parallel-build, and run paths. Work on a feature branch. Never push to `main`. Log every phase in `work-ledger`.

## When to use
This single playbook is shared by both software engineering and data engineering. It covers application code, data pipelines, transformation scripts, and callable scripts.

The owner says "refactor this", "clean up the structure", "extract the duplicate", "split this module", or `build`, `data-day1`, or `data-day2` finds structural cleanup that would mix with a feature, contract, or business-logic change. Structural cleanup always runs here, on its own pull request.

## Inputs
- The modules, classes, or duplication to restructure, and the public contracts they expose.
- `env.md` check commands, the Execution Adapter, and the matching stack reference.
- The current repository, branch, and existing tests.

## Hard behavior-preservation rule
Never mix feature or behavior changes and structural refactoring in the same pull request. A refactoring pull request preserves 100% of external behavior and public contracts: inputs, outputs, errors, side effects, and published application programming interface (API) shapes stay the same. If a behavior change is required, stop, finish or park the refactor, and open a separate feature pull request through `playbooks/software-engineering/build.md`, or through the matching data playbook when the change is a Data Contract or pipeline business-logic change.

## When refactoring a data pipeline
Apply every normal code-refactoring rule above, then these three data-specific parity checks. Use the real snapshot, contract, and commands recorded in `env.md`. Do not invent a row count, schema, or aggregate.

1. **Shadow-run output parity.** Run the old and refactored pipelines on the same real snapshot. Verify exact row-count, schema, aggregate, and key-level output parity before cutover. Record the command, the date, and the real output.
2. **Data Contract and `certified` tag preservation.** Confirm the refactored pipeline still passes the exact same machine-readable Data Contract, including each rule's `hard-fail` or `quarantine` action, source-to-target reconciliation, and an idempotency rerun. Downstream consumers keep working. Governance metadata stays attached, including the `certified` tag when the asset already holds it.
3. **Never mix code refactoring with Data Contract or business-logic changes** in the same pull request. A contract version bump, a fail-point change, or a transform meaning change belongs on a separate data pull request.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Then list the small numbered steps, each with one action, one observable check, and what it depends on. Name the one structural change this pull request will make. Record the plan in the work ledger.
2. **Lock characterization tests first.** Before touching legacy or under-tested code, add characterization unit or integration tests that lock current observable behavior. These tests are a golden or approval lock: they record what the code does today, including edge cases and error paths. Prove they pass on the current production code *before* changing a single line of production code. Record the command, the date, and the passing output.
3. **Measure the before code-health baseline.** Record cyclomatic complexity, duplication, and function and file length with the commands in `env.md` or `references/engineering-guardrails.md`. If the change touches a performance-sensitive hot path, also record a before benchmark with a reproducible command and identical inputs.
4. **Hand the structural change through the Execution Adapter.** Read the coding path from `env.md`. When the host is Cursor or Grok Bot, the default is `delegate-coding-cursor`. Follow `hand-off` and `hand-back` with the same task ID. The brief includes this playbook, the Code standard, `write-clean-codes`, `code-refactor`, `references/engineering-guardrails.md`, the characterization tests, and the before measurements. Apply SOLID and DRY: one job per module, callers depend on abstractions, one copy of each piece of logic.
5. **Work in small, reversible steps.** Keep the suite green at every commit. Stay inside the pull-request size cap recorded in `env.md`, and at or under 800 changed production lines, excluding tests, lockfiles, generated files, and docs, unless the owner set the `auto-pr-merge` cap to `0`. For a larger structural migration, use Strangler Fig (route callers to the new shape while the old shape still runs) or Branch by Abstraction (put an interface in front of the old implementation, then swap the implementation). Do not land a half-migrated public contract.
6. **Mirror tests and delete dead code.** When splitting, renaming, or moving a production module or class, update or split its mirrored unit test file one-to-one. Delete unreachable dead code. Leave no orphaned test files and no unused modules.
7. **Run the mechanical before-and-after gates.** All of the following must pass:
   - Zero deleted assertions, zero weakened or skipped tests, and zero new linter or type suppressions.
   - Measured after figures for cyclomatic complexity, duplication, and function and file length are lower or equal to the before figures.
   - Strict linter, type-checker, and the one-to-one test-mirroring / Abstract Syntax Tree (AST) import guardrail pass.
   - If a performance-sensitive hot path changed, a before-and-after benchmark proves no unintended regression, with identical inputs and matching outputs.
   Run `python scripts/check_engineering_guardrails.py --base <base-sha> --refactor` (or the language hook recorded in `env.md`). If a gate fails, restore the last green commit or run `playbooks/software-engineering/debug.md`. Do not weaken a test to make a gate pass.
8. **Open or update the pull request** through `git`. The description states that this is a behavior-preserving refactor, lists the characterization tests, and includes the before-and-after code-health figures. If the pull request is Green, `auto-pr-merge` 1.7 merges it. Do not deploy to production.

Carry out the numbered steps in order. Mark a step done only when its check passes. If a step is wrong or missing, update the written steps before continuing.

## Skills used
- `delusion-engineer` references: `core-standards.md`, `engineering-guardrails.md`, and the matching stack file
- `work-ledger`
- `step-by-step`
- `hand-off` and `hand-back`
- `delegate-coding-cursor`, when the Execution Adapter coding path names it
- `write-clean-codes`
- `code-refactor`
- `git`
- The stack skills named in the matching stack reference

## Verification gate
- The `step-by-step` big picture and numbered checkable step list were written before execution, and each step's check was recorded.
- The pull request contains structural change only. External behavior and public contracts are unchanged. No feature or behavior change landed on this branch.
- Characterization tests locked current observable behavior and passed before any production line changed.
- Code was written through the Execution Adapter coding path recorded in `env.md`.
- Each commit stayed green. The pull request stayed inside the size cap. A large migration used Strangler Fig or Branch by Abstraction.
- Mirrored unit tests were updated or split one-to-one with the production modules they cover. No orphaned test files or unused modules remain.
- Zero deleted assertions, zero weakened or skipped tests, and zero new linter or type suppressions.
- Cyclomatic complexity, duplication, and function and file length are lower or equal after the refactor, with commands, dates, and figures recorded.
- Strict linter, type-checker, and the test-mirroring / Abstract Syntax Tree import guardrail passed.
- A hot-path change has a before-and-after benchmark with no unintended regression, or the report says the change did not touch a hot path.
- A data pipeline, transformation script, or callable script refactor ran the old and new pipelines on the same real snapshot and showed exact row-count, schema, aggregate, and key-level output parity before cutover.
- That data refactor still passed the same machine-readable Data Contract, including `hard-fail` versus `quarantine` actions, source-to-target reconciliation, and an idempotency rerun. Downstream consumers were not broken. Governance metadata, including an existing `certified` tag, was preserved.
- The data refactoring pull request contains no Data Contract change and no business-logic change.
- Every phase is logged in `work-ledger`.
- The work is on a feature branch. Nothing was pushed to `main`. No production deploy happened.
- No secret appears in the diff, logs, or ledger.

## Output
A short refactor note: the structural change, the branch, the pull request link if one exists, the characterization-test lock and its passing run, before-and-after code-health figures, the guardrail result, any hot-path benchmark, the data shadow-run parity and Data Contract results when the change is a pipeline, and the next playbook (`verify`, or `debug` if a gate failed).

## Legend

- **API:** application programming interface, the contract a program uses to talk to another program.
- **AST:** Abstract Syntax Tree, the parsed structure of source code.
- **Branch by Abstraction:** put an interface in front of the old implementation, then swap the implementation behind that interface.
- **DRY:** don't repeat yourself; each piece of logic lives in one place.
- **Execution Adapter:** the host-specific coding, parallel-build, and run paths recorded in `env.md`.
- **SOLID:** Single Responsibility, Open-Closed, Liskov Substitution, Interface Segregation, and Dependency Inversion.
- **Strangler Fig:** route callers to the new shape while the old shape still runs, then remove the old shape.
