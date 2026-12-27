# Playbook: data dead-letter queue replay

Day 2 Pillar 2. Triage the dead-letter queue (DLQ), a holding place for records that failed a pipeline check, and replay quarantined records idempotently. Always strive for **1000x faster, better, trusted, and high-quality data**. Take no shortcuts unless the owner explicitly requests a one-off, and even then log the shortcut, reason, accepted risk, and required future improvement in `work-ledger`.

This playbook is standalone. For a full Day 2 automatic run, use `playbooks/data-engineering/data-day2.md`.

## Before you start
Do not start until `playbooks/data-engineering/data-init.md` has run for this workspace. If dead-letter queue settings are missing from `env.md`, stop, say so in one line, and run `data-init.md` first. Then read `env.md`, `README.md`, `references/core-standards.md`, `references/ready-to-merge.md`, and `references/stacks/data.md`. Use the Execution Adapter recorded in `env.md`. Follow `step-by-step`. Log every step in `work-ledger`. Work in the cloud sandbox unless the owner explicitly asked to use their local computer. Never edit production directly. Never push to `main`.

## When to use
The owner says "dead letter queue", "DLQ replay", "quarantine triage", or asks for Day 2 Pillar 2.

## Inputs
- Open DLQ or quarantine items, with failure reason, source batch identifier, and timestamp.
- Recent run logs with secrets and restricted rows removed.
- The live data contract and the Execution Adapter paths in `env.md`.
- An external configuration file, for example YAML (a human-readable settings format) or JavaScript Object Notation (JSON), plus optional command-line flag overrides. Do not hardcode dead-letter queue paths or alert targets.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Then list the small numbered steps, each with one action, one observable check, and what it depends on. Record the plan in the work ledger.
2. **Isolate bad records.** Confirm they sit in a dead-letter queue or quarantine table with the failure reason, source batch identifier, and timestamp. Alert immediately for investigation.
3. **Investigate the root cause.** Verify against official source documentation and re-profile the data. Never guess. If you infer a cause from a pattern, label it **Inference (not verified in source)** and state what you observed.
4. **Add a failing regression test, then fix.** Make the fix through the coding path recorded in `env.md`. The default is `delegate-coding-cursor` on a branch and pull request when the host supports repository coding. If the host is query-only or workspace-job-based, run the pre-deployed configurable job or script, or hand off the code change per `env.md`.
5. **Replay idempotently.** Replay the quarantined records so nothing is duplicated or silently dropped.
6. **Ready to merge.** Before opening a pull request for code, Structured Query Language (SQL), or configuration, run `references/ready-to-merge.md`, including the data engineering additions.
7. **Carry out the numbered steps in order.** Mark a step done only when its check passes.

## Skills used
- `delusion-engineer` references: `core-standards.md`, `ready-to-merge.md`, and `references/stacks/data.md`
- `work-ledger`
- `step-by-step`
- `hand-off` and `hand-back`
- `delegate-coding-cursor`, when the Execution Adapter coding path names it
- `write-clean-codes`
- `deep-review`

## Verification gate
- Bad records sit in a dead-letter queue or quarantine table with failure reason, source batch identifier, and timestamp.
- Investigation used official documentation and a re-profile.
- A failing regression test was added. The fix went through the coding path recorded in `env.md`.
- Replay was idempotent: no duplicates and no silent drops.
- Any pull request ran `references/ready-to-merge.md` before it opened.

## Output
A Pillar 2 triage report: open and replayed DLQ counts, root cause with evidence, regression test, fix path, replay result, any pull request link, known limits, and the next step.

## Legend

- **DLQ:** dead-letter queue, a holding place for records that failed a pipeline check.
- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **SQL:** Structured Query Language, the language used to query a relational database.
- **YAML:** a human-readable text format for configuration files.
