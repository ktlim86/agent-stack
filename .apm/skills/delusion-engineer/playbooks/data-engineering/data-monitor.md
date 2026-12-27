# Playbook: data monitor

Day 2 Pillar 1. Monitor freshness, runtime, and data-quality Service Level Agreements (SLAs), and alert on a breach without automatically downgrading certification. Always strive for **1000x faster, better, trusted, and high-quality data**. Take no shortcuts unless the owner explicitly requests a one-off, and even then log the shortcut, reason, accepted risk, and required future improvement in `work-ledger`.

This playbook is standalone. For a full Day 2 automatic run, use `playbooks/data-engineering/data-day2.md`.

## Before you start
Do not start until `playbooks/data-engineering/data-init.md` has run for this workspace. If the data stack is missing from `env.md`, stop, say so in one line, and run `data-init.md` first. Then read `env.md`, `README.md`, `references/core-standards.md`, and `references/stacks/data.md`. Use the monitoring and quality tools recorded in `env.md`. Follow `step-by-step`. Log every step in `work-ledger`. Work in the cloud sandbox unless the owner explicitly asked to use their local computer. Never edit production directly.

## When to use
The owner says "data monitor", "freshness check", "SLA monitoring", "observability", or asks for Day 2 Pillar 1.

## Inputs
- The live pipeline, its machine-readable data contract, and the current certification status.
- Runtime, freshness, and data-quality SLA targets from the contract.
- The data steward name and email from the contract. Do not invent a name or email.
- An external configuration file, for example YAML (a human-readable settings format) or JavaScript Object Notation (JSON), plus optional command-line flag overrides. Do not hardcode SLA limits or alert targets.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Then list the small numbered steps, each with one action, one observable check, and what it depends on. Record the plan in the work ledger.
2. **Check runtime and freshness SLAs.** For example, if a pipeline is expected to complete in 4 hours, its SLA is 4 hours.
3. **Check data-quality SLAs.** For example, if a data asset expects 99% completeness and only reaches 98%, it fails SLA. Also check volume anomalies, null spikes, duplicate keys, and cross-source reconciliation.
4. **Record every figure** with its source, its date, and the command that produced it. Do not invent a count.
5. **On an SLA breach, alert. Do not auto-downgrade.** Do not automatically flip certification from `certified` to `degraded`. Immediately alert the engineering team and the data steward with the exact failing metrics and keys, investigate and resolve within the SLA, and record the breach on the operational and governance dashboard.
6. **Carry out the numbered steps in order.** Mark a step done only when its check passes.

## Skills used
- `delusion-engineer` references: `core-standards.md` and `references/stacks/data.md`
- `work-ledger`
- `step-by-step`
- `deep-review`

## Verification gate
- Runtime and freshness SLAs and data-quality SLAs were checked, together with volume anomalies, null spikes, duplicate keys, and cross-source reconciliation.
- Every figure has a source, a date, and the command that produced it.
- An SLA breach alerted engineering and the data steward with the exact failing metrics and keys, and was recorded on the operational and governance dashboard.
- Certification status was not automatically flipped from `certified` to `degraded`.

## Output
A Pillar 1 monitoring report: SLA results, any breach alerts, certification status (unchanged by an automatic downgrade), dashboard notes, known limits, and the next playbook if a later Day 2 pillar is needed.

## Legend

- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **SLA:** Service Level Agreement, the promised time to keep data fresh and to triage and resolve a failure, and the promised quality thresholds the data must meet.
- **YAML:** a human-readable text format for configuration files.
