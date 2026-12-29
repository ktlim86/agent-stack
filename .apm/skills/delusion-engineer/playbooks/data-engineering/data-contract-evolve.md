# Playbook: data contract evolve

Day 2 Pillar 4. Evolve a data contract and migrate breaking changes with a version bump, a deprecation window, and Maker-Checker sign-off. Always strive for **1000x faster, better, trusted, and high-quality data**. Take no shortcuts unless the owner explicitly requests a one-off, and even then log the shortcut, reason, accepted risk, and required future improvement in `work-ledger`.

This playbook is standalone. For a full Day 2 automatic run, use `playbooks/data-engineering/data-day2.md`.

## Before you start
Do not start until `playbooks/data-engineering/data-init.md` has run for this workspace. If the contract format is missing from `env.md`, stop, say so in one line, and run `data-init.md` first. Then read `env.md`, `README.md`, `references/core-standards.md`, `references/ready-to-merge.md`, `auto-pr-merge` 1.6, and `references/stacks/data.md`. Follow `step-by-step`. Log every step in `work-ledger`. Work in the cloud sandbox unless the owner explicitly asked to use their local computer. Never push to `main`. Do not invent a steward name or email.

## When to use
The owner says "contract evolution", "breaking change", "migrate the contract", or asks for Day 2 Pillar 4.

## Inputs
- The current machine-readable data contract and the proposed change.
- Downstream consumers named in the contract or `README.md`.
- The data steward name and email from the contract.
- An external configuration file, for example YAML (a human-readable settings format) or JavaScript Object Notation (JSON). Do not hardcode the contract path.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Then list the small numbered steps, each with one action, one observable check, and what it depends on. Record the plan in the work ledger.
2. **Classify the change.** A **non-breaking change**, for example adding a nullable column, takes a minor contract version bump and a backward-compatible check. A **breaking change**, such as renaming or removing columns, or changing types or meaning, takes a major contract version bump, a defined deprecation window, downstream consumer notice, a staging migration test, and Maker-Checker governance sign-off through `playbooks/data-governance/data-governance.md`.
3. **Apply the version bump and tests.** Update the contract. Run the recorded validator and the backward-compatible or staging migration check.
4. **Ready to merge.** Before opening a pull request for code, Structured Query Language (SQL), or configuration, run `references/ready-to-merge.md`, including the data engineering additions. Schema or contract changes are Yellow. A database migration is not Red solely because that path changed. If Continuous Integration is green, the owning agent merges. Follow `auto-pr-merge` 1.6.
5. **Carry out the numbered steps in order.** Mark a step done only when its check passes.

## Skills used
- `delusion-engineer` references: `core-standards.md`, `ready-to-merge.md`, and `references/stacks/data.md`
- `delusion-engineer` playbooks: `playbooks/data-governance/data-governance.md` for a breaking change
- `auto-pr-merge` 1.6
- `work-ledger`
- `step-by-step`
- `write-clean-codes`
- `git`
- `deep-review`

## Verification gate
- The change was classified as non-breaking or breaking.
- Non-breaking contract changes used a minor version bump and a backward-compatible check.
- Breaking changes used a major version bump, a deprecation window, downstream consumer notice, a staging migration test, and Maker-Checker sign-off through `playbooks/data-governance/data-governance.md`.
- `references/ready-to-merge.md` ran before any pull request opened.

## Output
A Pillar 4 evolution report: change classification, old and new contract versions, consumer notice if required, migration test result, Maker-Checker result if required, pull request link, known limits, and the next step.

## Legend

- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **Maker-Checker:** a two-role control. The Maker creates or updates the work. The Checker is a different reviewer who verifies it.
- **SQL:** Structured Query Language, the language used to query a relational database.
- **YAML:** a human-readable text format for configuration files.
