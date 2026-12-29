# Playbook: data certify

Day 1 Stage 8. Certify the asset for production only after every earlier gate passed. Always strive for **1000x faster, better, trusted, and high-quality data**. Take no shortcuts unless the owner explicitly requests a one-off, and even then log the shortcut, reason, accepted risk, and required future improvement in `work-ledger`.

This playbook is standalone. For a full Day 1 automatic run, use `playbooks/data-engineering/data-day1.md`.

## Before you start
Do not start until Day 1 Stage 7 `playbooks/data-engineering/data-verify.md` passed, including the pass/fail Data-Quality Check. If Stage 7 failed or has not run, stop and say so. Then read `env.md`, `README.md`, `references/core-standards.md`, `references/ready-to-merge.md`, `auto-pr-merge` 1.7, and `references/stacks/data.md`. Follow `step-by-step`. Log every step in `work-ledger`. Work in the cloud sandbox unless the owner explicitly asked to use their local computer. Never push to `main`.

## When to use
The owner says "data certify", "production certification", "sign off the data asset", "tag certified", or asks for Stage 8 of a Day 1 data build.

## Inputs
- Stage 7 verification evidence, including the Data-Quality Check results.
- The machine-readable data contract, tags, and callable script.
- The Maker: the engineer or pipeline author. The Checker is a different reviewer. Do not invent a steward name or email.
- An external configuration file, for example YAML (a human-readable settings format) or JavaScript Object Notation (JSON). Do not hardcode governance audit rules.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Then list the small numbered steps, each with one action, one observable check, and what it depends on. Record the plan in the work ledger.
2. **Confirm Stage 7 passed.** Freshness, null rates, uniqueness / primary keys, value ranges / referential integrity, source-to-target reconciliation, contract validation, idempotency, and Day 1 observability all passed with zero unresolved failures.
3. **Run the Maker-Checker gate.** Run `playbooks/data-governance/data-governance.md`. The Maker submits the contract, tags, and verification evidence. The Checker confirms every mandatory setting is present, valid, and tested. The Checker is never the Maker approving their own work.
4. **Ready to merge.** Before opening or merging a pull request for code, Structured Query Language (SQL), or configuration, run `references/ready-to-merge.md`, including the data engineering additions. Follow `auto-pr-merge` 1.7 for merge gates after that checklist passes.
5. **Certify and tag.** Only after the Maker-Checker gate and `ready-to-merge.md` pass, tag the data asset as **`certified` / `production-ready`**. Attach the quality scorecard (freshness, completeness, and the standard metrics), classification tag, steward name and email, contract version, and Service Level Agreement (SLA).
6. **Carry out the numbered steps in order.** Mark a step done only when its check passes.

## Skills used
- `delusion-engineer` references: `core-standards.md`, `ready-to-merge.md`, and `references/stacks/data.md`
- `delusion-engineer` playbooks: `playbooks/data-governance/data-governance.md`
- `auto-pr-merge` 1.7
- `work-ledger`
- `step-by-step`
- `git`
- `deep-review`

## Verification gate
- Stage 7 passed, including the Data-Quality Check, before certification started.
- `playbooks/data-governance/data-governance.md` ran as the Maker-Checker gate. The Checker was not the Maker.
- `references/ready-to-merge.md` passed before any pull request opened or merged. `auto-pr-merge` 1.7 gates were followed.
- The asset is tagged `certified` / `production-ready` only after every gate passed with zero unresolved failures.
- The attached scorecard includes freshness, completeness, classification tag, steward name and email, contract version, and SLA.

## Output
A Stage 8 certification report: Stage 7 evidence path, Maker-Checker result, `ready-to-merge.md` result, certification status, attached scorecard and governance fields, pull request link if one was opened, known limits, and the next step.

## Legend

- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **Maker-Checker:** a two-role control. The Maker creates or updates the work. The Checker is a different reviewer who verifies it.
- **SLA:** Service Level Agreement, the promised time to keep data fresh and to triage and resolve a failure.
- **SQL:** Structured Query Language, the language used to query a relational database.
- **YAML:** a human-readable text format for configuration files.
