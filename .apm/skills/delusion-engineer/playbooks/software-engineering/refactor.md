# Playbook: refactor

Restructure existing code while keeping every external behavior and public contract the same. One refactoring pull request changes structure only. Feature work and behavior changes belong on a different pull request.

This playbook follows `code-refactor` for extraction size, `write-clean-codes` for Single Responsibility, Open-Closed, Liskov Substitution, Interface Segregation, Dependency Inversion (SOLID) and Don't Repeat Yourself (DRY), and `references/engineering-guardrails.md` for the mechanical gates.

## Before you start
Do not start this playbook until `init` has run for this workspace. If `env.md` or `README.md` is missing, run `playbooks/software-engineering/init.md` first. Read `references/core-standards.md` and `references/engineering-guardrails.md`. Use the Execution Adapter recorded in `env.md`: the host-specific coding, parallel-build, and run paths. Work on a feature branch. Never push to `main`. Log every phase in `work-ledger`.

## When to use
The owner says "refactor this", "clean up the structure", "extract the duplicate", "split this module", or `build` finds structural cleanup that would mix with a feature slice. Structural cleanup always runs here, on its own pull request.

## Inputs
- The modules, classes, or duplication to restructure, and the public contracts they expose.
- `env.md` check commands, the Execution Adapter, and the matching stack reference.
- The current repository, branch, and existing tests.

## Hard behavior-preservation rule
Never mix feature or behavior changes and structural refactoring in the same pull request. A refactoring pull request preserves 100% of external behavior and public contracts: inputs, outputs, errors, side effects, and published application programming interface (API) shapes stay the same. If a behavior change is required, stop, finish or park the refactor, and open a separate feature pull request through `playbooks/software-engineering/build.md`.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Then list the small numbered steps, each with one action, one observable check, and what it depends on. Name the one structural change this pull request will make. Record the plan in the work ledger.
2. **Lock characterization tests first.** Before touching legacy or under-tested code, add characterization unit or integration tests that lock current observable behavior. These tests are a golden or approval lock: they record what the code does today, including edge cases and error paths. Prove they pass on the current production code *before* changing a single line of production code. Record the command, the date, and the passing output.
3. **Measure the before code-health baseline.** Record cyclomatic complexity, duplication, and function and file length with the commands in `env.md` or `references/engineering-guardrails.md`. If the change touches a performance-sensitive hot path, also record a before benchmark with a reproducible command and identical inputs.
4. **Hand the structural change through the Execution Adapter.** Read the coding path from `env.md`. When the host is Cursor or Grok Bot, the default is `delegate-coding-cursor`. Follow `hand-off` and `hand-back` with the same task ID. The brief includes this playbook, the Code standard, `write-clean-codes`, `code-refactor`, `references/engineering-guardrails.md`, the characterization tests, and the before measurements. Apply SOLID and DRY: one job per module, callers depend on abstractions, one copy of each piece of logic.
5. **Work in small, reversible steps.** Keep the suite green at every commit. Stay inside the pull-request size cap recorded in `env.md`. For a larger structural migration, use Strangler Fig (route callers to the new shape while the old shape still runs) or Branch by Abstraction (put an interface in front of the old implementation, then swap the implementation). Do not land a half-migrated public contract.
6. **Mirror tests and delete dead code.** When splitting, renaming, or moving a production module or class, update or split its mirrored unit test file one-to-one. Delete unreachable dead code. Leave no orphaned test files and no unused modules.
7. **Run the mechanical before-and-after gates.** All of the following must pass:
   - Zero deleted assertions, zero weakened or skipped tests, and zero new linter or type suppressions.
   - Measured after figures for cyclomatic complexity, duplication, and function and file length are lower or equal to the before figures.
   - Strict linter, type-checker, and the one-to-one test-mirroring / Abstract Syntax Tree (AST) import guardrail pass.
   - If a performance-sensitive hot path changed, a before-and-after benchmark proves no unintended regression, with identical inputs and matching outputs.
   Run `python scripts/check_engineering_guardrails.py --base <base-sha> --refactor` (or the language hook recorded in `env.md`). If a gate fails, restore the last green commit or run `playbooks/software-engineering/debug.md`. Do not weaken a test to make a gate pass.
8. **Open or update the pull request** through `git`. The description states that this is a behavior-preserving refactor, lists the characterization tests, and includes the before-and-after code-health figures. Do not merge. Do not deploy to production.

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
- Every phase is logged in `work-ledger`.
- The work is on a feature branch. Nothing was pushed to `main`. No production deploy happened.
- No secret appears in the diff, logs, or ledger.

## Output
A short refactor note: the structural change, the branch, the pull request link if one exists, the characterization-test lock and its passing run, before-and-after code-health figures, the guardrail result, any hot-path benchmark, and the next playbook (`verify`, or `debug` if a gate failed).

## Legend

- **API:** application programming interface, the contract a program uses to talk to another program.
- **AST:** Abstract Syntax Tree, the parsed structure of source code.
- **Branch by Abstraction:** put an interface in front of the old implementation, then swap the implementation behind that interface.
- **DRY:** don't repeat yourself; each piece of logic lives in one place.
- **Execution Adapter:** the host-specific coding, parallel-build, and run paths recorded in `env.md`.
- **SOLID:** Single Responsibility, Open-Closed, Liskov Substitution, Interface Segregation, and Dependency Inversion.
- **Strangler Fig:** route callers to the new shape while the old shape still runs, then remove the old shape.
