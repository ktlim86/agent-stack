# Playbook: data profile

Day 1 Stage 2. Profile the real source dataset and record discovery findings before any pipeline code. Always strive for **1000x faster, better, trusted, and high-quality data**. Take no shortcuts unless the owner explicitly requests a one-off, and even then log the shortcut, reason, accepted risk, and required future improvement in `work-ledger`.

This playbook is standalone. For a full Day 1 automatic run, use `playbooks/data-engineering/data-day1.md`.

## Before you start
Do not start until both `playbooks/data-engineering/data-init.md` gates have passed. If Gate 1 or Gate 2 failed or has not run, stop, say so in one line, and run `data-init.md` first. Then read `env.md`, `README.md`, `references/core-standards.md`, and `references/stacks/data.md`. Use the profiling tool and Execution Adapter recorded in `env.md`. Do not guess a platform, command, or host capability. Follow `step-by-step`. Log every step in `work-ledger`. Work in the cloud sandbox unless the owner explicitly asked to use their local computer.

## When to use
The owner says "data profile", "profile the source", "source discovery", or asks for Stage 2 of a Day 1 data build.

## Inputs
- The real dataset, or the path and access method named in `env.md`.
- The owner's goal from `README.md`.
- An external configuration file, for example YAML (a human-readable settings format) or JavaScript Object Notation (JSON), plus optional command-line flag overrides. Do not hardcode source locations, environment or profile, or profiling thresholds.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Then list the small numbered steps, each with one action, one observable check, and what it depends on. Record the plan in the work ledger.
2. **Confirm the init gates.** Both `data-init.md` gates passed. The source is readable. Classification sensitivity is known.
3. **Profile the real dataset.** Run the recorded profiling tool. Record distributions, nulls, blank values, skew, formats, timestamps, edge cases, outliers, row count, and freshness. Every figure needs its source, its date, and the command that produced it. Do not invent a count.
4. **Protect restricted data.** Restricted or confidential datasets use masked or synthetic fixtures in tests. Never dump raw sensitive rows into plain logs.
5. **Save the profile report.** Write the report path, the command, the date, and the real output. Note gaps that the later data contract must cover.
6. **Carry out the numbered steps in order.** Mark a step done only when its check passes. If a step is wrong or missing, update the written steps before continuing.

## Skills used
- `delusion-engineer` references: `core-standards.md` and `references/stacks/data.md`
- `work-ledger`
- `step-by-step`
- `deep-review`

## Verification gate
- Both `data-init.md` gates passed before profiling started.
- The profile report exists and was written from the real dataset before pipeline code.
- Distributions, nulls, blanks, skew, formats, timestamps, edge cases, outliers, row count, and freshness are recorded.
- Restricted or confidential rows were not dumped to plain logs. Masked fixtures are planned when needed.
- No invented number appears. Every figure has a source, a date, and the command that produced it.

## Output
A Stage 2 profile report: dataset path, profiling command, date, distributions and quality findings, classification notes, report path, known limits, and the next playbook (`data-contract.md`).

## Legend

- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **YAML:** a human-readable text format for configuration files.
