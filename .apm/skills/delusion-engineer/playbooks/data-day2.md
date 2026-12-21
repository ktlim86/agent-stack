# Playbook: Day 2 data engineering

Operate, heal, harden, and evolve live data pipelines while holding the delusional high bar: **1000x faster, better, trusted, and high-quality data**. Take no shortcuts unless the owner explicitly requests a one-off, and even then log the shortcut, reason, accepted risk, and required future improvement in `work-ledger`.

## Before you start
Do not start this playbook until `playbooks/data-init.md` has run for this workspace: `env.md` and `README.md` exist, runtimes and lockfiles are pinned, check commands are known, continuous integration (CI) is checked, secrets hygiene is in place, and `env.md` records the data pipeline platform, profiling tool, quality and testing tools, contract format and validator, governance catalog, and dead-letter queue settings. If any of that is missing, stop, say so in one line, and run `playbooks/data-init.md` first. Then read `env.md`, `README.md`, `references/core-standards.md`, and `references/stacks/data.md`. Use the data tooling and the Execution Adapter recorded in `env.md`: host capability level, coding path, parallel build path, and run and test path. Do not guess a platform, command, or host capability. Follow `step-by-step`: show the big picture first (goal, definition of done, main parts, limits), then list small numbered steps (one action, one observable check, and what it depends on) before executing. Log every stage in `work-ledger`. Work in the cloud sandbox unless the owner explicitly asked to use their local computer. Never edit production directly. Never push to `main`.

## When to use
The owner says "day 2 data", "operate data pipeline", "dead letter queue", "schema drift", "contract evolution", or asks to operate, heal, harden, or evolve a live data pipeline.

## Inputs
- The live pipeline, its machine-readable data contract, and the current certification status.
- Runtime and freshness Service Level Agreement (SLA) targets, and data quality SLA thresholds, from the contract.
- The data steward name and email from the contract. Do not invent a name or email. Do not put unrelated personal details in logs.
- Open dead-letter queue (DLQ) or quarantine items, recent run logs with secrets and restricted rows removed, and the last Day 1 or Day 2 report if one exists.
- An external configuration file, for example YAML (a human-readable settings format) or JavaScript Object Notation (JSON), plus optional command-line flag overrides. Do not hardcode source or target locations, environment or profile, contract path, quality thresholds, SLA limits, dead-letter queue paths, alert targets, or governance audit rules.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Then list the small numbered steps, each with one action, one observable check, and what it depends on. The main parts are the six pillars below. Record the plan in the work ledger.
2. **Pillar 1 — Service Level Agreement (SLA) monitoring and breach alerting, with no automatic downgrade of certification.** Monitor both runtime and freshness SLAs (for example, if a pipeline is expected to complete in 4 hours, its SLA is 4 hours) and data quality SLAs (for example, if a data asset expects 99% completeness and only reaches 98%, it fails SLA). Also check volume anomalies, null spikes, duplicate keys, and cross-source reconciliation. Every figure needs its source, its date, and the command that produced it. Do not invent a count. **Do not automatically flip a data asset's certification status from `certified` to `degraded` on an SLA breach.** That invites unnecessary queries from business users while engineering is already investigating. Instead, immediately alert the engineering team and the data steward with the exact failing metrics and keys, investigate and resolve within the SLA, and record the breach on the operational and governance dashboard.
3. **Pillar 2 — Dead-letter queue (DLQ) and quarantine triage and replay loop.** Isolate bad records in a dead-letter queue or quarantine table with the failure reason, source batch identifier, and timestamp, and alert immediately for investigation. Investigate the root cause: verify against official source documentation and re-profile the data. Never guess. If you infer a cause from a pattern, label it **Inference (not verified in source)** and state what you observed. Add a failing regression test, make the fix through the coding path recorded in `env.md` (the default is `delegate-coding-cursor` on a branch and pull request when the host supports repository coding), and replay the quarantined records idempotently so nothing is duplicated or silently dropped. If the host is query-only or workspace-job-based, such as Databricks Genie, run the pre-deployed configurable job or script, or hand off the code change per `env.md`, rather than failing.
4. **Pillar 3 — Schema-drift and broken-run repair loop.** On pipeline failure or an upstream schema change, capture the failing payload (masked if the dataset is restricted or confidential), verify upstream behaviour against official documentation, write a failing regression test, fix on a branch, verify on staging, and open a pull request for owner approval. Never edit production directly.
5. **Pillar 4 — Contract evolution and breaking changes.** Distinguish **non-breaking changes** from **breaking changes**. A non-breaking change, for example adding a nullable column, takes a minor contract version bump and a backward-compatible check. A breaking change, such as renaming or removing columns, or changing types or meaning, takes a major contract version bump, a defined deprecation window, downstream consumer notice, a staging migration test, and Maker-Checker governance sign-off (the Maker creates or updates the work, and a different Checker verifies it) through `playbooks/data-governance.md`.
6. **Pillar 5 — Performance and cost drift loop.** Track pipeline runtime against the SLA, query latency, and storage and compute cost as data grows 10x to 100x. Trigger `playbooks/optimize.md` (locked output-match harness plus reproducible before-and-after benchmarks, pushing toward 1000x faster) *before* SLAs or cost budgets are breached. Report measured figures honestly. Do not invent a speedup.
7. **Pillar 6 — Scheduled governance audit.** Run `playbooks/data-governance.md` on a schedule across all live data assets to catch missing tags, missing contract settings, or compliance drift. Route flagged items to the data steward and engineering owner, and log them in `work-ledger`.
8. **Callable, configurable script deliverable (human or agent).** The ultimate output of Day 2 work must be a deterministic, reusable script or command-line interface (CLI) that **either a human or a Large Language Model (LLM) agent** can call directly. Never leave a one-off manual notebook or an ad-hoc command sequence as the deliverable. Write or invoke the script through the coding path and run and test path recorded in `env.md`. When the host supports repository coding, `delegate-coding-cursor` is the default. If the host is query-only or workspace-job-based, run the pre-deployed configurable job or script, or hand off the code change per `env.md`, rather than failing. The script must be **configurable** through an external configuration file (for example YAML or JSON), with optional command-line flag overrides, rather than hardcoded values. Configurable settings include source and target locations, environment or profile, data contract path, quality thresholds, SLA limits, dead-letter queue paths, alert targets, and governance audit rules. Each script must return clear deterministic exit codes (`0` on pass, non-zero on failure), emit both human-readable and machine-readable output (such as JSON) so a human or an automated loop can parse results, alerts, dead-letter counts, SLA checks, and governance flags cleanly, and be idempotent and safe to rerun.
9. **Carry out the numbered steps in order.** Mark a step done only when its check passes. If a step is wrong or missing, update the written steps before continuing. If the owner requested a one-off shortcut, log it in `work-ledger` before going on.

## Skills used
- `delusion-engineer` references: `core-standards.md` and `references/stacks/data.md`
- `delusion-engineer` playbooks: `playbooks/data-governance.md` and `playbooks/optimize.md` when performance or cost drift is found
- `work-ledger`
- `step-by-step`
- `hand-off` and `hand-back`, including when a query-only host must hand a code change to a coding-capable agent
- `delegate-coding-cursor`, when the Execution Adapter coding path names it
- `write-clean-codes`
- `owasp`, when the pipeline reads or writes untrusted input, credentials, or personal details
- `cloud-security`, when the data store, warehouse, or job runs in a cloud account
- `deep-review`

## Verification gate
- The `step-by-step` big picture and numbered checkable step list were written before execution, and each step's check was recorded.
- Runtime and freshness SLAs and data quality SLAs were checked, together with volume anomalies, null spikes, duplicate keys, and cross-source reconciliation. Every figure has a source, a date, and the command that produced it.
- An SLA breach alerted engineering and the data steward with the exact failing metrics and keys, and was recorded on the operational and governance dashboard. Certification status was not automatically flipped from `certified` to `degraded`.
- Bad records sit in a dead-letter queue or quarantine table with failure reason, source batch identifier, and timestamp. Investigation used official documentation and a re-profile. A failing regression test was added. The fix went through the coding path recorded in `env.md`. When the host supports repository coding, that path used a branch and pull request. A query-only or workspace-job host ran the pre-deployed job or handed off the code change. Replay was idempotent: no duplicates and no silent drops.
- A failed run or schema drift captured a masked payload when the data was restricted or confidential, verified upstream behaviour against official documentation, added a failing regression test, was fixed on a branch, was verified on staging, and opened a pull request. Production was not edited directly.
- Non-breaking contract changes used a minor version bump and a backward-compatible check. Breaking changes used a major version bump, a deprecation window, downstream consumer notice, a staging migration test, and Maker-Checker sign-off through `playbooks/data-governance.md`.
- Runtime, query latency, and storage and compute cost were tracked as volume grows. `playbooks/optimize.md` was triggered before an SLA or cost-budget breach when drift was found, or the report says no drift required it.
- `playbooks/data-governance.md` ran as the scheduled audit, or the report says this run was not the scheduled audit and names when the next one is due.
- A deterministic, reusable script or CLI exists that either a human or an LLM agent can call directly. It reads an external configuration file, accepts optional flag overrides, and does not hardcode source and target locations, environment or profile, contract path, quality thresholds, SLA limits, dead-letter queue paths, alert targets, or governance audit rules. The script returns `0` on pass and a non-zero exit code on failure, emits both human-readable and machine-readable output (such as JSON), and is idempotent and safe to rerun. The deliverable is not a one-off manual notebook or an ad-hoc command sequence.
- No shortcut was taken unless the owner explicitly requested a one-off, and that one-off is in `work-ledger` with the reason, accepted risk, and required future improvement.
- No invented number appears. Every figure has a source, a date, and the command that produced it.

## Output
A Day 2 data report: SLA results and any breach alerts, certification status (unchanged by an automatic downgrade), dead-letter queue or quarantine triage and replay results, schema-drift or broken-run repair, contract version changes, performance and cost drift, the scheduled governance audit result, the configuration file path, the callable script or CLI path and how to rerun it, any logged shortcut, known limits, and the next step.

## Legend

- **CI:** continuous integration, automated checks that run when code changes.
- **CLI:** command-line interface, a script a human or an agent can call with explicit arguments.
- **DLQ:** dead-letter queue, a holding place for records that failed a pipeline check.
- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **LLM:** Large Language Model, an automated agent that can call the same script a human can call.
- **Maker-Checker:** a two-role control. The Maker creates or updates the work. The Checker is a different reviewer who verifies it.
- **SLA:** Service Level Agreement, the promised time to keep data fresh and to triage and resolve a failure, and the promised quality thresholds the data must meet.
- **YAML:** a human-readable text format for configuration files.
