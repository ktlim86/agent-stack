# Playbook: auto end to end

Run one engineering build through the loop from start to finish, without coming back to the owner between steps. This playbook holds no method of its own. It runs the other playbooks in order. Each playbook's steps, verification gate and output format stay in that playbook.

## Before you start
Do not start this playbook until `init` has run for this workspace: `env.md` and `README.md` exist, runtimes and lockfiles are pinned, lint, type-check and test commands are known, continuous integration (CI) is checked, and secrets hygiene is in place. If any is missing, stop, say so in one line, and run `playbooks/software-engineering/init.md` first. Then read `env.md` and `README.md` and continue. Before the run, run `reflect-and-improve` learn mode and state in the ledger which notes were applied.

## When to use
The owner says `/build`, "build end to end", "run it end to end", or asks for an autonomous build of one slice or one project.

## Inputs
- The owner's goal, a specification, or a repository to build in.
- `env.md` and `README.md` after the init gate.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Work from the Feature Map in `feature-map.yaml`. Then list the small numbered steps, each with one action, one observable check, and what it depends on. Record the plan in the work ledger. The main parts are the playbooks this run will execute.
2. **Init gate check.** Confirm the workspace gate from `playbooks/software-engineering/init.md`. If any part is missing, run `playbooks/software-engineering/init.md` first. If init cannot finish without the owner, stop as a hard blocker.
3. **Spec.** Run `playbooks/software-engineering/spec.md`. Lock the architecture and design before code.
4. **Build.** Run `playbooks/software-engineering/build.md` for one pull-request-sized vertical slice. If more slices remain inside the locked minimal viable product (MVP) scope, repeat `build` one slice at a time. If a slice needs structural cleanup, run `playbooks/shared/refactor.md` as a separate pull request. Never mix that refactor with the feature slice.
5. **Verify.** Run `playbooks/software-engineering/verify.md` on the real artifact. When the repository has a user interface, `verify` runs `playbooks/software-engineering/ui-test.md`. If a check fails or behaviour is unexpected, run `playbooks/software-engineering/debug.md`, then `build` or `verify` again.
6. **Optimize.** When performance targets or bottlenecks exist, run `playbooks/software-engineering/optimize.md`. Then run `verify` again. Skip optimize only when no target or bottleneck exists, and say so.
7. **Ship.** Run `playbooks/software-engineering/ship.md`. If the pull request is Green, the Checker reviews the full diff, merges it under `auto-pr-merge` 1.7, and confirms the tag and release after a version-changing merge. Do not deploy to production.
8. **Stop and report once.** Before the report, run `reflect-and-improve` quality-loop mode, with `deep-review` as part of that loop. Send the owner one final report (see output). Then run `reflect-and-improve` in end-of-task mode. Carry out the numbered steps in order. Mark a step done only when its check passes. If a step is wrong or missing, update the written steps before continuing.

If something fails or behaves unexpectedly at any step, run `playbooks/software-engineering/debug.md` before going on.

## Rules for the whole run
- Follow `references/core-standards.md` in full.
- Obey the init gate above.
- Do not stop to ask the owner between playbooks, except at the production approval gate or a hard blocker.
- Do not copy playbook content here. If a playbook and this one disagree, that playbook and `references/core-standards.md` win.
- Log every playbook start, result and stop in the work ledger, with one task ID for the whole run.
- Use `step-by-step` before execution: big picture first, then numbered steps with one action, one observable check, and what each step depends on.
- Any code written during the run follows `references/core-standards.md` (Code standard).

## Stop conditions
Stop the run only for one of these:

1. **Pull request merged or waiting on a Red stop.** `verify` passed, `optimize` ran when required, and `ship` opened or updated the pull request. A Green pull request was merged by the Checker. A Red pull request stays open for the owner. Production was not deployed.
2. **Hard blocker.** Required access is missing and nothing available covers the task, the only way forward would break a hard rule, or the goal is unclear. Send the owner one message that says what is blocked and what you will assume if there is no reply.

A failed check is not a stop condition. It goes to `debug`.

## Skills used
- `references/core-standards.md`
- The playbooks it runs: `playbooks/software-engineering/init.md`, `playbooks/software-engineering/spec.md`, `playbooks/software-engineering/build.md`, `playbooks/software-engineering/verify.md`, `playbooks/software-engineering/optimize.md`, `playbooks/software-engineering/debug.md`, `playbooks/software-engineering/ship.md`, plus `playbooks/shared/refactor.md` when structural cleanup is required and `playbooks/software-engineering/ui-test.md` when the repository has a user interface
- The `reflect-and-improve` skill in learn mode before the run, in quality-loop mode before the final report, and in end-of-task mode after the final report
- `step-by-step`
- The skills those playbooks list, including `work-ledger`, `delegate-coding-cursor` and `write-clean-codes` for any code, `deep-review`, `git`, and the matching stack skills

## Verification gate
- The `step-by-step` big picture and numbered checkable step list were written before execution, and each step's check was recorded.
- The init gate was met before the first playbook ran.
- Every playbook that ran passed its own verification gate, or the report says which failed and why.
- `debug` ran whenever a check failed or behaviour was unexpected.
- `optimize` ran when performance targets or bottlenecks existed, or the report says why it was skipped.
- The run ended on one of the two stop conditions.
- Nothing was pushed to `main`. Production was not deployed without the owner's explicit approval.
- Code met the Code standard.
- Learn mode ran before the run, the quality loop ran before the final report with `deep-review` as part of that loop, and end-of-task mode ran after the final report.

## Output
One report to the owner:

1. Task ID, the goal in one line, the workspace and commit used, and the stop condition reached.
2. The locked specification in short: problem, MVP scope, and targets.
3. Each slice built, with branch and pull request link.
4. Verify results, including planted-bug and security checks, and user interface test results when the repository has a user interface.
5. Optimize results, if optimize ran, with measured before-and-after figures.
6. Debug notes, if debug ran.
7. Ship status: Green pull request merged, or Red pull request waiting for the owner, rollback plan, and the owner approval gate for production deploy.
8. Known limits, one concrete next step, and what the owner decides next.
9. A legend of every abbreviation.

## Legend

- **CI:** continuous integration, automated checks that run when code changes.
- **MVP:** minimal viable product, the smallest slice that proves the goal.
