# Playbook: Day 1 data engineering

**End-to-end automatic runs only.** Use this playbook when the owner wants the full Day 1 loop in one automatic run. If only one stage is needed, open the matching standalone playbook instead of this orchestrator.

This playbook holds no stage method of its own. It calls the smaller playbooks in order and enforces each stage gate. Each playbook's steps, verification gate, and output format stay in that playbook. Always strive for **1000x faster, better, trusted, and high-quality data**. Take no shortcuts unless the owner explicitly requests a one-off, and even then log the shortcut, reason, accepted risk, and required future improvement in `work-ledger`.

## Before you start
Do not start this playbook until both `playbooks/data-engineering/data-init.md` gates have passed. If Gate 1 or Gate 2 failed or has not run, this run starts at Stage 1 and must pass both gates before Stage 2. Then read `env.md`, `README.md`, `references/core-standards.md`, `references/engineering-guardrails.md`, `references/ready-to-merge.md`, and `references/stacks/data.md`. Use the data tooling and the Execution Adapter recorded in `env.md`. Do not guess a platform, command, or host capability. Follow `step-by-step`. Log every stage in `work-ledger`. Work in the cloud sandbox unless the owner explicitly asked to use their local computer.

## When to use
The owner says "day 1 data", "build a data pipeline", "ingest dataset", "data day 1 end to end", or asks for a first trusted load of a dataset as one automatic run.

If the owner names one stage only, use that stage playbook:

| Stage | Playbook |
|---|---|
| Stage 1 | `playbooks/data-engineering/data-init.md` |
| Stage 2 | `playbooks/data-engineering/data-profile.md` |
| Stage 3 | `playbooks/data-engineering/data-contract.md` |
| Stage 4 | `playbooks/data-governance/data-governance.md` |
| Stage 5 | `playbooks/data-engineering/data-spec.md` |
| Stage 6 | `playbooks/data-engineering/data-build.md` |
| Stage 7 | `playbooks/data-engineering/data-verify.md` |
| Stage 8 | `playbooks/data-engineering/data-certify.md` |

## Inputs
- The real dataset, or the path and access method named in `env.md`.
- The owner's goal from `README.md`.
- The data steward contact the owner supplies. Do not invent a name or email.
- An external configuration file, for example YAML (a human-readable settings format) or JavaScript Object Notation (JSON), plus optional command-line flag overrides.

## Steps
1. **Write the `step-by-step` plan before executing.** The main parts are Stages 1 through 8. Record the plan in the work ledger.
2. **Stage 1 — `playbooks/data-engineering/data-init.md`.** Both gates must pass. If either gate fails, stop.
3. **Stage 2 — `playbooks/data-engineering/data-profile.md`.** The profile report must exist before later stages.
4. **Stage 3 — `playbooks/data-engineering/data-contract.md`.** The machine-readable contract must start as `draft` and pass its validator.
5. **Stage 4 — `playbooks/data-governance/data-governance.md`.** Run the Maker-Checker gate on the draft contract and tags. The Checker is never the Maker.
6. **Stage 5 — `playbooks/data-engineering/data-spec.md`.** The Data Product Requirements Document, story cards, and Feature Map must exist before build fan-out.
7. **Stage 6 — `playbooks/data-engineering/data-build.md`.** The pipeline, incremental load, and callable script must pass. Any code, Structured Query Language (SQL), or configuration pull request runs `references/ready-to-merge.md`.
8. **Stage 7 — `playbooks/data-engineering/data-verify.md`.** This stage includes the pass/fail **Data-Quality Check**: freshness, null rates, uniqueness / primary keys, value ranges / referential integrity, and source-to-target reconciliation, plus contract validation, backfill, idempotency, and Day 1 observability. A failed Data-Quality Check fails Stage 7. Do not certify.
9. **Stage 8 — `playbooks/data-engineering/data-certify.md`.** Certify only after Stage 7 passed. Stage 8 runs the Maker-Checker gate again, `references/ready-to-merge.md`, and `auto-pr-merge` 1.4, then tags `certified` / `production-ready`.
10. **Carry out the numbered steps in order.** Mark a step done only when that stage's verification gate passes. Do not copy stage instructions into this file. If a stage playbook and this orchestrator disagree, that stage playbook and `references/core-standards.md` win.

## Skills used
- The stage playbooks named above
- `delusion-engineer` references: `core-standards.md`, `engineering-guardrails.md`, `ready-to-merge.md`, `references/stacks/data.md`, and `references/agile-templates.md`
- `work-ledger`
- `step-by-step`
- The skills those stage playbooks list

## Verification gate
- The `step-by-step` plan was written before execution.
- Stages 1 through 8 ran in order. Each stage passed its own verification gate, or the report says which failed and why.
- Stage 7 ran `data-verify.md`, including the pass/fail Data-Quality Check, before Stage 8.
- The asset is tagged `certified` / `production-ready` only after Stage 8 passed.
- No shortcut was taken unless the owner explicitly requested a one-off, and that one-off is in `work-ledger`.

## Output
A Day 1 data report assembled from the stage outputs: init gates, profile path, contract version, Stage 4 governance result, Data Product Requirements Document and Feature Map paths, build and scaling results, Stage 7 Data-Quality Check results, Stage 8 certification status, callable script path, any logged shortcut, known limits, and the next step.

## Legend

- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **Maker-Checker:** a two-role control. The Maker creates or updates the work. The Checker is a different reviewer who verifies it.
- **SQL:** Structured Query Language, the language used to query a relational database.
- **YAML:** a human-readable text format for configuration files.
