# Playbook: data contract

Day 1 Stage 3. Write a machine-readable data contract and Service Level Agreement (SLA), the promised time to keep data fresh and to triage and resolve a failure. A standard pipeline must ingest and enforce the contract without custom one-off glue. Always strive for **1000x faster, better, trusted, and high-quality data**. Take no shortcuts unless the owner explicitly requests a one-off, and even then log the shortcut, reason, accepted risk, and required future improvement in `work-ledger`.

This playbook is standalone. For a full Day 1 automatic run, use `playbooks/data-engineering/data-day1.md`.

## Before you start
Do not start until both `playbooks/data-engineering/data-init.md` gates have passed and a Stage 2 profile report exists, or the owner asked to write a contract from an existing profile. If the profile is missing, run `playbooks/data-engineering/data-profile.md` first. Then read `env.md`, `README.md`, `references/core-standards.md`, and `references/stacks/data.md`. Use the contract format and validator recorded in `env.md`. Follow `step-by-step`. Log every step in `work-ledger`. Work in the cloud sandbox unless the owner explicitly asked to use their local computer. Do not invent a steward name or email.

## When to use
The owner says "data contract", "write the SLA", "contract and SLA", or asks for Stage 3 of a Day 1 data build.

## Inputs
- The Stage 2 profile report.
- The data steward contact the owner supplies. Do not invent a name or email. Do not put unrelated personal details in logs.
- The contract format and validator recorded in `env.md`.
- An external configuration file, for example YAML (a human-readable settings format) or JavaScript Object Notation (JSON), plus optional command-line flag overrides. Do not hardcode the contract path, quality thresholds, or SLA limits.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Then list the small numbered steps, each with one action, one observable check, and what it depends on. Record the plan in the work ledger.
2. **Write the machine-readable contract.** Include strict schema, types, allowed values and ranges, and data quality checks tied to the profile.
3. **Name a fail-point action per rule.** Use `hard-fail` (halt the pipeline) or `quarantine` (route bad rows to a dead-letter table and alert within the SLA).
4. **Record mandatory governance and trust fields.** Include the **data classification tag** (for example Public, Internal, Confidential, Restricted), **data steward name and email**, **SLA** for freshness, triage, and resolution, **contract version**, and **certification status** (starts as `draft`).
5. **Enforce classification safety.** Restricted or confidential datasets must use masked or synthetic fixtures in tests, and must never dump raw sensitive rows into plain logs.
6. **Validate the contract.** Run the recorded validator. A failed validation fails this playbook.
7. **Carry out the numbered steps in order.** Mark a step done only when its check passes.

## Skills used
- `delusion-engineer` references: `core-standards.md` and `references/stacks/data.md`
- `work-ledger`
- `step-by-step`
- `owasp`, when the contract covers untrusted input, credentials, or personal details
- `deep-review`

## Verification gate
- The data contract is machine-readable, starts as `draft`, and includes schema, types, ranges, per-rule fail-point actions, classification tag, steward name and email, SLA, and contract version.
- The recorded validator accepted the contract.
- Restricted or confidential tests use masked or synthetic fixtures. No raw sensitive rows appear in plain logs.
- Settings such as contract path, quality thresholds, and SLA limits are not hardcoded.

## Output
A Stage 3 contract note: contract path, contract version, SLA targets, classification tag, steward fields, validator command and result, known limits, and the next playbook (`playbooks/data-governance/data-governance.md` for Day 1 Stage 4).

## Legend

- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **SLA:** Service Level Agreement, the promised time to keep data fresh and to triage and resolve a failure.
- **YAML:** a human-readable text format for configuration files.
