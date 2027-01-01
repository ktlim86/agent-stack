# Playbook: verify

Prove the real artifact works. Untested code is not a result.

## Before you start
Do not start this playbook until `init` has run and a build exists to check. If `init` is missing, run `playbooks/software-engineering/init.md` first. Read `references/core-standards.md`, `references/engineering-guardrails.md`, and the matching stack reference. Also read `auto-pr-merge` 1.7 and `references/ready-to-merge.md`. Run checks in the cloud sandbox unless the owner explicitly asked to use their local computer.

## When to use
The owner says "verify it", "run the full checks", "is it done", or `build` has finished a slice that must be proved before `optimize` or `ship`.

## Inputs
- The locked specification and the built artifact.
- `env.md` check commands.
- The matching stack reference.

## Steps
1a. **Capture the before metrics.** At the start, pick the relevant metrics from `references/core-standards.md` section "How 1000x is measured" for this artifact. Never ask the owner which metrics to use. Measure each relevant metric with a recorded command and input, and save the before figures. If `build` already recorded those before figures for this slice, reuse them when the command and input still match.
1. **Run the full check set on the real artifact.** Strict linter, formatter and static-analysis checks, the mechanical engineering guardrail script from `references/engineering-guardrails.md`, unit tests, integration tests, and end-to-end checks of the user or caller path. When the change touches a user interface, or the repository has a user interface and this is a full proof, run `playbooks/software-engineering/ui-test.md`. Enforce the strict rules enabled in `init`. Never disable or suppress a linter rule as a shortcut. Record each command, its date, and its real output.
2. **Guardrail and comment check.** Confirm the guardrail script passes with zero unwaived suppressions, zero orphaned or generic test files, and a verified import of each unit under test. Confirm every piece of tested production code has a mirrored unit test under `tests/`, never colocated in `src/`. Confirm comments are limited to a brief note on a function's purpose and contract. Fail the check if the change adds extra inline comments, `TODO`s, hack explanations, or change-history notes.
2b. **Pull request Checker preview.** Count changed production lines, excluding tests, lockfiles, generated files, and docs. Fail verify when that count is over 800 unless the owner set the cap to `0` in `.github/auto-merge.yml`. Check the 7 Good Pull Request criteria from `auto-pr-merge` 1.7 and the Maker pre-flight checklist in `references/ready-to-merge.md`: single scope, traceability, complete description, right-sized diff, real tests, safe and reversible change, and docs or version hygiene. Name the expected traffic-light lane: Green, Yellow, or Red. Remind the Maker that a Green pull request merges straight away with no Large Language Model Checker loop, including when it touches a workflow, config, security, guardrail, migration, or trading file, and when a CI category is missing. The Checker reads the full diff first. A Yellow pull request is auto-checked and resolved within the agent. Once the Yellow check is done and CI is green, the Checker merges, even if a dependency manifest, public interface, or additive schema file stays in the diff. If Continuous Integration is not green, the Checker sends the real cause back to the Maker. Only a Red pull request is inspected at `medium` reasoning and flagged out to the human owner for genuine doubt, waiver approval, or a safeguard stop.
3. **Planted-bug check.** For critical logic or invariants (money, authentication, state transitions, data integrity), introduce a deliberate bug, confirm the covering test fails, then restore the code and confirm the test passes again. Re-run this check whenever covered code changes.
4. **Failure-mode and resilience testing.** Exercise crashes, retries, bad input, and concurrency. Record what happened. A check that was not run is listed as not run, with the reason.
5. **Security check.** Run `owasp` on the code path. Run `cloud-security` when cloud accounts, networks, secrets or deploy are in scope.
6. **Stack checks.** Follow the matching stack reference for browser flows, device flows, API contracts, data pipelines, or infrastructure plans.
7. **Run `deep-review`** on the evidence. Fix what you can through `debug` or `build`. List what you could not fix.
7b. **Capture the after metrics and show the table.** At the end, measure the same metrics with the same command and the same input used for the before figures. Show the report table from `references/core-standards.md` section "How 1000x is measured": `Metric | Goal | Before | After | Ratio | Hit?`. If a 1000x goal was missed, show the real ratio and the blocker to the next 10x. Do not round up. Never write "perfect" or "1000x" without a measured number, command and input behind it.
8. **Do not report done** if any required check failed or was skipped without the owner's say-so.

## Skills used
- `delusion-engineer` references: `core-standards.md`, `engineering-guardrails.md`, `ready-to-merge.md`, and the matching stack file
- `playbooks/software-engineering/ui-test.md`, when the change touches a user interface or the repository has a user interface
- `work-ledger`
- `step-by-step`
- `write-clean-codes`
- `owasp`
- `cloud-security`, when cloud or deploy is in scope
- `deep-review`
- The stack skills named in the matching stack reference

## Verification gate
- Strict linter, formatter and static-analysis checks passed. No linter rule was disabled or suppressed.
- The mechanical linter and test-structure guardrail script passed with zero unwaived suppressions, zero orphaned or generic test files, and verified imports of the units under test. Every piece of tested production code has a mirrored unit test under `tests/`.
- Changed production lines are at or under 800, excluding tests, lockfiles, generated files, and docs, unless the configured cap is `0`. The 7 Good Pull Request criteria were checked, and the expected traffic-light lane was named.
- Comments are limited to a brief note on each function's purpose and contract. No extra inline comments, `TODO`s, hack notes, or change-history comments remain.
- Unit, integration and end-to-end checks passed on the real artifact, with commands and output recorded. A user interface change, or a full proof of a repository that has a user interface, also passed `playbooks/software-engineering/ui-test.md`.
- Each critical invariant has a planted-bug check that failed when the bug was present and passed after restore.
- Failure-mode checks for crashes, retries, bad input and concurrency were run, or listed as not run with a reason.
- `owasp` ran. `cloud-security` ran when cloud or deploy was in scope.
- `deep-review` produced a verdict.
- Before metrics were captured at the start and after metrics at the end, with the same command and the same input, for the relevant metrics in `references/core-standards.md` section "How 1000x is measured". The report shows the `Metric | Goal | Before | After | Ratio | Hit?` table. A missed 1000x goal shows the real ratio and the blocker to the next 10x.
- No invented number appears. Every figure has a source, a date, and the command that produced it.

## Output
A verification report: the artifact and commit, each check and its result, the engineering guardrail result, planted-bug results, failure-mode results, security findings, the `deep-review` verdict, the `Metric | Goal | Before | After | Ratio | Hit?` table from `references/core-standards.md` section "How 1000x is measured", open issues, and the next playbook (`optimize` if targets or bottlenecks exist, otherwise `ship`, or `debug` if a check failed).

## Legend

- **OWASP:** a published list of common web security failures, used here through the `owasp` skill.
