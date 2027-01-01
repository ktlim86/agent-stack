# Playbook: data verify

Day 1 Stage 7. Verify the load with backfill, idempotency, Day 1 observability, and an explicit pass/fail **Data-Quality Check**. Always strive for **1000x faster, better, trusted, and high-quality data**. Take no shortcuts unless the owner explicitly requests a one-off, and even then log the shortcut, reason, accepted risk, and required future improvement in `work-ledger`.

This playbook is standalone. For a full Day 1 automatic run, use `playbooks/data-engineering/data-day1.md`. Stage 7 must pass before Stage 8 certification.

## Before you start
Do not start until the Stage 6 build has produced a load, or the owner asked to verify an existing load against a contract. If the pipeline has not been built, run `playbooks/data-engineering/data-build.md` first. Then read `env.md`, `README.md`, `references/core-standards.md`, `references/ready-to-merge.md`, and `references/stacks/data.md`. Use the quality tools and thresholds recorded in `env.md` and the configuration file. Follow `step-by-step`. Log every step in `work-ledger`. Work in the cloud sandbox unless the owner explicitly asked to use their local computer.

## When to use
The owner says "data verify", "data quality check", "reconcile the load", "backfill", "idempotency check", or asks for Stage 7 of a Day 1 data build.

## Inputs
- The loaded target tables or files, the source dataset, and the machine-readable data contract.
- Quality thresholds, SLA limits, and contract path from the configuration file.
- An external configuration file, for example YAML (a human-readable settings format) or JavaScript Object Notation (JSON), plus optional command-line flag overrides. Do not hardcode quality thresholds.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Then list the small numbered steps, each with one action, one observable check, and what it depends on. Record the plan in the work ledger.
1b. **Capture the before metrics.** At the start, pick the relevant metrics from `references/core-standards.md` section "How 1000x is measured" for this load. Never ask the owner which metrics to use. Measure each relevant metric with a recorded command and input, and save the before figures. If `data-build` already recorded those before figures for this load, reuse them when the command and input still match.
2. **Run the Data-Quality Check as a pass/fail gate.** Every check below must pass. A failed check fails Stage 7. Do not certify.
   - **Freshness:** the newest source or target timestamp is within the contract SLA.
   - **Null rates:** null or blank rates for required fields stay at or under the contract thresholds.
   - **Uniqueness / primary keys:** primary keys and declared unique keys have no duplicates.
   - **Value ranges and referential integrity:** values stay inside allowed ranges, and foreign keys resolve to parent rows.
   - **Source-to-target reconciliation:** source and target row counts, key sets, and agreed control totals match within the contract tolerance.
3. **Run the contract validator** against the same thresholds from configuration.
4. **Run backfill and idempotency.** Rerun a partition and verify identical counts and hashes. A resumable backfill must not duplicate rows or silently drop rows.
5. **Run Day 1 observability checks.** Confirm logging, alerting, lineage, and dead-letter routing work. Restricted or confidential rows must not appear in plain logs.
6. **Record every metric** with its source, its date, and the command that produced it. Do not invent a count.
6b. **Capture the after metrics and show the table.** At the end, measure the same metrics with the same command and the same input used for the before figures. Show the report table from `references/core-standards.md` section "How 1000x is measured": `Metric | Goal | Before | After | Ratio | Hit?`. If a 1000x goal was missed, show the real ratio and the blocker to the next 10x. Do not round up. Never write "perfect" or "1000x" without a measured number, command and input behind it.
7. **Ready to merge.** Before opening a pull request for code, Structured Query Language (SQL), or configuration, run `references/ready-to-merge.md`, including the data engineering additions.
8. **Carry out the numbered steps in order.** Mark a step done only when its check passes.

## Skills used
- `delusion-engineer` references: `core-standards.md`, `ready-to-merge.md`, and `references/stacks/data.md`
- `work-ledger`
- `step-by-step`
- `write-clean-codes`
- `deep-review`

## Verification gate
- The Data-Quality Check passed: freshness, null rates, uniqueness / primary keys, value ranges / referential integrity, and source-to-target reconciliation, with commands and output recorded.
- The contract validator passed against configuration thresholds.
- The idempotency rerun produced identical counts and hashes. The backfill was resumable.
- Day 1 observability checks passed: logging, alerting, lineage, and dead-letter routing.
- A failed Data-Quality Check, contract check, reconciliation, idempotency rerun, or observability check fails this playbook.
- Any pull request ran `references/ready-to-merge.md` before it opened.
- Before metrics were captured at the start and after metrics at the end, with the same command and the same input, for the relevant metrics in `references/core-standards.md` section "How 1000x is measured". The report shows the `Metric | Goal | Before | After | Ratio | Hit?` table. A missed 1000x goal shows the real ratio and the blocker to the next 10x.
- No invented number appears. Every figure has a source, a date, and the command that produced it.

## Output
A Stage 7 verification report: Data-Quality Check pass or fail for each gate, contract validator result, backfill and idempotency result, observability result, commands and dates, the `Metric | Goal | Before | After | Ratio | Hit?` table from `references/core-standards.md` section "How 1000x is measured", any pull request link, known limits, and the next playbook (`data-certify.md` only after every Stage 7 check passes).

## Legend

- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **SLA:** Service Level Agreement, the promised time to keep data fresh and to triage and resolve a failure.
- **SQL:** Structured Query Language, the language used to query a relational database.
- **YAML:** a human-readable text format for configuration files.
