# Playbook: Day 2 data engineering

**End-to-end automatic runs only.** Use this playbook when the owner wants the full Day 2 loop in one automatic run. If only one pillar is needed, open the matching standalone playbook instead of this orchestrator.

This playbook holds no pillar method of its own. It calls the smaller playbooks in order and enforces each pillar gate. Each playbook's steps, verification gate, and output format stay in that playbook. Always strive for **1000x faster, better, trusted, and high-quality data**. Take no shortcuts unless the owner explicitly requests a one-off, and even then log the shortcut, reason, accepted risk, and required future improvement in `work-ledger`.

## Before you start
Do not start this playbook until `playbooks/data-engineering/data-init.md` has run for this workspace. If any required `env.md` field is missing, stop, say so in one line, and run `data-init.md` first. Then read `env.md`, `README.md`, `references/core-standards.md`, `references/ready-to-merge.md`, `auto-pr-merge` 1.3, and `references/stacks/data.md`. Use the data tooling and the Execution Adapter recorded in `env.md`. Follow `step-by-step`. Log every pillar in `work-ledger`. Work in the cloud sandbox unless the owner explicitly asked to use their local computer. Never edit production directly. Never push to `main`.

## When to use
The owner says "day 2 data", "operate data pipeline", "data day 2 end to end", or asks to operate, heal, harden, or evolve a live data pipeline as one automatic run.

If the owner names one pillar only, use that pillar playbook:

| Pillar | Playbook |
|---|---|
| Pillar 1 | `playbooks/data-engineering/data-monitor.md` |
| Pillar 2 | `playbooks/data-engineering/data-dlq-replay.md` |
| Pillar 3 | `playbooks/data-engineering/data-drift-repair.md` |
| Pillar 4 | `playbooks/data-engineering/data-contract-evolve.md` |
| Pillar 5 | `playbooks/data-engineering/data-optimize.md` |
| Pillar 6 | `playbooks/data-governance/data-governance.md` |

## Inputs
- The live pipeline, its machine-readable data contract, and the current certification status.
- Runtime, freshness, and data-quality Service Level Agreement (SLA) targets from the contract.
- Open dead-letter queue (DLQ) items and recent run logs with secrets and restricted rows removed.
- An external configuration file, for example YAML (a human-readable settings format) or JavaScript Object Notation (JSON), plus optional command-line flag overrides.

## Steps
1. **Write the `step-by-step` plan before executing.** The main parts are Pillars 1 through 6. Record the plan in the work ledger.
2. **Pillar 1 — `playbooks/data-engineering/data-monitor.md`.** Check runtime, freshness, and data-quality SLAs. Alert on a breach. Do not automatically downgrade certification.
3. **Pillar 2 — `playbooks/data-engineering/data-dlq-replay.md`.** Triage the dead-letter queue and replay idempotently. Any code, Structured Query Language (SQL), or configuration pull request runs `references/ready-to-merge.md`.
4. **Pillar 3 — `playbooks/data-engineering/data-drift-repair.md`.** Repair schema drift or a broken run on a branch, verify on staging, and run `references/ready-to-merge.md`.
5. **Pillar 4 — `playbooks/data-engineering/data-contract-evolve.md`.** Evolve the contract. A breaking change needs Maker-Checker sign-off.
6. **Pillar 5 — `playbooks/data-engineering/data-optimize.md`.** Track cost, partitioning, and performance. Trigger optimize before an SLA or cost-budget breach.
7. **Pillar 6 — `playbooks/data-governance/data-governance.md`.** Run the scheduled governance audit across live data assets.
8. **Callable script.** Day 2 work still ends in a deterministic, configurable script or command-line interface (CLI) that a human or a Large Language Model (LLM) agent can rerun. The pillar playbooks that change code own that deliverable.
9. **Carry out the numbered steps in order.** Mark a step done only when that pillar's verification gate passes. Skip a later pillar only when this run has no work for it, and say so. Do not copy pillar instructions into this file. If a pillar playbook and this orchestrator disagree, that pillar playbook and `references/core-standards.md` win.

## Skills used
- The pillar playbooks named above
- `delusion-engineer` references: `core-standards.md`, `ready-to-merge.md`, and `references/stacks/data.md`
- `auto-pr-merge` 1.3, when a Day 2 pull request is opened or merged
- `work-ledger`
- `step-by-step`
- The skills those pillar playbooks list

## Verification gate
- The `step-by-step` plan was written before execution.
- Pillars 1 through 6 ran in order, or the report names a skipped pillar and why.
- Each pillar that ran passed its own verification gate, or the report says which failed and why.
- Pillar 6 ran `playbooks/data-governance/data-governance.md`, or the report says this run was not the scheduled audit and names when the next one is due.
- No shortcut was taken unless the owner explicitly requested a one-off, and that one-off is in `work-ledger`.

## Output
A Day 2 data report assembled from the pillar outputs: SLA results, dead-letter queue replay, drift repair, contract version changes, performance and cost drift, the scheduled governance audit result, callable script path, any logged shortcut, known limits, and the next step.

## Legend

- **CLI:** command-line interface, a script a human or an agent can call with explicit arguments.
- **DLQ:** dead-letter queue, a holding place for records that failed a pipeline check.
- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **LLM:** Large Language Model, an automated agent that can call the same script a human can call.
- **Maker-Checker:** a two-role control. The Maker creates or updates the work. The Checker is a different reviewer who verifies it.
- **SLA:** Service Level Agreement, the promised time to keep data fresh and to triage and resolve a failure, and the promised quality thresholds the data must meet.
- **SQL:** Structured Query Language, the language used to query a relational database.
- **YAML:** a human-readable text format for configuration files.
