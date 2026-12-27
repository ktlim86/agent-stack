# Playbook: data optimize

Day 2 Pillar 5. Track cost, partitioning, and performance, and optimize before a Service Level Agreement (SLA) or cost budget is breached. Always strive for **1000x faster, better, trusted, and high-quality data**. Take no shortcuts unless the owner explicitly requests a one-off, and even then log the shortcut, reason, accepted risk, and required future improvement in `work-ledger`.

This playbook is standalone. For a full Day 2 automatic run, use `playbooks/data-engineering/data-day2.md`.

## Before you start
Do not start until `playbooks/data-engineering/data-init.md` has run for this workspace. If the data stack is missing from `env.md`, stop, say so in one line, and run `data-init.md` first. Then read `env.md`, `README.md`, `references/core-standards.md`, `references/ready-to-merge.md`, and `references/stacks/data.md`. Follow `step-by-step`. Log every step in `work-ledger`. Work in the cloud sandbox unless the owner explicitly asked to use their local computer. Never push to `main`.

## When to use
The owner says "data optimize", "cost drift", "partitioning", "pipeline performance", or asks for Day 2 Pillar 5.

## Inputs
- The live pipeline, its SLA, and recent runtime, query latency, and storage and compute cost figures.
- Partitioning, clustering, or indexing notes from the contract or `env.md`.
- An external configuration file, for example YAML (a human-readable settings format) or JavaScript Object Notation (JSON). Do not hardcode SLA limits.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Then list the small numbered steps, each with one action, one observable check, and what it depends on. Record the plan in the work ledger.
2. **Measure current cost and performance.** Track pipeline runtime against the SLA, query latency, and storage and compute cost as data grows 10x to 100x. Check partitioning and avoid unpartitioned full-table scans or N+1 lookups (one extra lookup per row instead of one batched lookup). Every figure needs its source, its date, and the command that produced it.
3. **Trigger optimize before a breach.** When drift is found, run `playbooks/software-engineering/optimize.md` (locked output-match harness plus reproducible before-and-after benchmarks, pushing toward 1000x faster) *before* SLAs or cost budgets are breached.
4. **Keep refactors separate.** When restructuring a live pipeline, transformation script, or callable script without changing contracts, follow `playbooks/shared/refactor.md` as a separate behavior-preserving pull request.
5. **Ready to merge.** Before opening a pull request for code, Structured Query Language (SQL), or configuration, run `references/ready-to-merge.md`, including the data engineering additions.
6. **Report measured figures honestly.** Do not invent a speedup.
7. **Carry out the numbered steps in order.** Mark a step done only when its check passes.

## Skills used
- `delusion-engineer` references: `core-standards.md`, `ready-to-merge.md`, and `references/stacks/data.md`
- `delusion-engineer` playbooks: `playbooks/software-engineering/optimize.md` when performance or cost drift is found, and `playbooks/shared/refactor.md` when a live pipeline is restructured without a contract change
- `work-ledger`
- `step-by-step`
- `write-clean-codes`
- `deep-review`

## Verification gate
- Runtime, query latency, and storage and compute cost were tracked. Partitioning and scan patterns were checked.
- `playbooks/software-engineering/optimize.md` was triggered before an SLA or cost-budget breach when drift was found, or the report says no drift required it.
- Any claimed speedup has reproducible before-and-after benchmarks on identical inputs.
- Any pull request ran `references/ready-to-merge.md` before it opened.
- No invented number appears. Every figure has a source, a date, and the command that produced it.

## Output
A Pillar 5 optimization report: measured runtime, latency, and cost, partitioning notes, whether `optimize.md` ran, before-and-after figures if a change was made, any pull request link, known limits, and the next step.

## Legend

- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **N+1:** one lookup to load a list, then one extra lookup per row, instead of one batched lookup.
- **SLA:** Service Level Agreement, the promised time to keep data fresh and to triage and resolve a failure.
- **SQL:** Structured Query Language, the language used to query a relational database.
- **YAML:** a human-readable text format for configuration files.
