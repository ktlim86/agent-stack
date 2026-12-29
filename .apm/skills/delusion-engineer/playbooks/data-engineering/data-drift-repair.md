# Playbook: data drift repair

Day 2 Pillar 3. Repair schema drift and broken pipeline runs on a branch, then verify on staging. Always strive for **1000x faster, better, trusted, and high-quality data**. Take no shortcuts unless the owner explicitly requests a one-off, and even then log the shortcut, reason, accepted risk, and required future improvement in `work-ledger`.

This playbook is standalone. For a full Day 2 automatic run, use `playbooks/data-engineering/data-day2.md`.

## Before you start
Do not start until `playbooks/data-engineering/data-init.md` has run for this workspace. If the data stack is missing from `env.md`, stop, say so in one line, and run `data-init.md` first. Then read `env.md`, `README.md`, `references/core-standards.md`, `references/ready-to-merge.md`, `auto-pr-merge` 1.6, and `references/stacks/data.md`. Use the Execution Adapter recorded in `env.md`. Follow `step-by-step`. Log every step in `work-ledger`. Work in the cloud sandbox unless the owner explicitly asked to use their local computer. Never edit production directly. Never push to `main`.

## When to use
The owner says "schema drift", "broken pipeline", "drift repair", or asks for Day 2 Pillar 3.

## Inputs
- The failing run, the upstream schema change if one exists, and the current data contract.
- Recent run logs with secrets and restricted rows removed.
- The Execution Adapter paths in `env.md`.
- An external configuration file, for example YAML (a human-readable settings format) or JavaScript Object Notation (JSON). Do not hardcode source or target locations.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Then list the small numbered steps, each with one action, one observable check, and what it depends on. Record the plan in the work ledger.
2. **Capture the failing payload.** Mask it if the dataset is restricted or confidential. Never dump raw sensitive rows into plain logs.
3. **Verify upstream behaviour** against official documentation. Never guess.
4. **Write a failing regression test, then fix on a branch.** Use the coding path recorded in `env.md`.
5. **Verify on staging.** Confirm the repaired run and the contract checks pass on a non-production target.
6. **Ready to merge.** Run `references/ready-to-merge.md`, including the data engineering additions, then open a pull request. Schema or contract changes are Yellow: auto-check and resolve within the agent. A database migration is not Red solely because that path changed. If Continuous Integration is green, the owning agent merges. Follow `auto-pr-merge` 1.6.
7. **Carry out the numbered steps in order.** Mark a step done only when its check passes.

## Skills used
- `delusion-engineer` references: `core-standards.md`, `ready-to-merge.md`, and `references/stacks/data.md`
- `auto-pr-merge` 1.6
- `work-ledger`
- `step-by-step`
- `hand-off` and `hand-back`
- `delegate-coding-cursor`, when the Execution Adapter coding path names it
- `write-clean-codes`
- `git`
- `deep-review`

## Verification gate
- A failed run or schema drift captured a masked payload when the data was restricted or confidential.
- Upstream behaviour was verified against official documentation.
- A failing regression test was added. The fix was made on a branch and verified on staging.
- `references/ready-to-merge.md` ran before the pull request opened. Production was not edited directly.

## Output
A Pillar 3 repair report: failure or drift evidence, masked payload path if used, regression test, branch and staging result, pull request link, traffic-light lane, known limits, and the next step.

## Legend

- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **YAML:** a human-readable text format for configuration files.
