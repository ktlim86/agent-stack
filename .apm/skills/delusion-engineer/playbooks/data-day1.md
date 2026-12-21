# Playbook: Day 1 data engineering

Build a trusted data asset from a real dataset, through a closed loop. Always strive for **1000x faster, better, trusted, and high-quality data**. Take no shortcuts unless the owner explicitly requests a one-off, and even then log the shortcut, reason, accepted risk, and required future improvement in `work-ledger`.

## Before you start
Do not start this playbook until both `playbooks/data-init.md` gates have passed. Gate 1 (pre-environment check) records the workspace and department stack in `env.md` and `README.md`, then runs tool and connectivity smoke checks. Gate 2 (pre-flight data profiling check) runs the recorded profiling tool against the real source dataset and confirms the source is readable, schema and basic row count and freshness are observable, classification sensitivity is checked, restricted or confidential data is not dumped to plain logs, masked fixtures are planned, and the profiling tool produces a valid baseline output. If Gate 1 or Gate 2 failed or has not run, stop, say so in one line, and run `playbooks/data-init.md` first. Do not start Day 1 pipeline development or parallel builds until both gates pass. Then read `env.md`, `README.md`, `references/core-standards.md`, and `references/stacks/data.md`. Use the data tooling and the Execution Adapter recorded in `env.md`: host capability level, coding path, parallel build path, and run and test path. Do not guess a platform, command, or host capability. Follow `step-by-step`: show the big picture first (goal, definition of done, main parts, limits), then list small numbered steps (one action, one observable check, and what it depends on) before executing. Log every stage in `work-ledger`. Work in the cloud sandbox unless the owner explicitly asked to use their local computer.

## When to use
The owner says "day 1 data", "build a data pipeline", "data contract", "ingest dataset", or asks for a first trusted load of a dataset.

## Inputs
- The real dataset, or the path and access method named in `env.md`.
- The owner's goal from `README.md`.
- The data steward contact the owner supplies for the contract. Do not invent a name or email. Do not put unrelated personal details in logs.
- An external configuration file, for example YAML (a human-readable settings format) or JavaScript Object Notation (JSON), plus optional command-line flag overrides. Do not hardcode source or target locations, environment or profile, scaling percentages, contract path, quality thresholds, Service Level Agreement (SLA) limits, dead-letter queue paths, alert targets, or governance audit rules.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Then list the small numbered steps, each with one action, one observable check, and what it depends on. The main parts are profiling, the data contract, the Feature Map and Dependency Graph, the build waves, scaling, verification, governance, and the callable script. Record the plan in the work ledger.
2. **Stage 1 — Dataset profiling and distribution analysis.** Analyze the real dataset first, before writing pipeline code. Record distributions, nulls, blank values, skew, formats, timestamps, edge cases, and outliers. Save the profile report. Every figure needs its source, its date, and the command that produced it. Do not invent a count.
3. **Stage 2 — Machine-readable data contract, enforced by a standard pipeline.** Write a contract a standard pipeline can ingest and enforce automatically, without custom one-off glue. Include:
   - Strict schema, types, allowed values and ranges, and data quality checks.
   - Per-rule fail-point action: `hard-fail` (halt the pipeline) or `quarantine` (route bad rows to a dead-letter table and alert within the Service Level Agreement, the promised time to act (SLA)).
   - Mandatory governance and trust fields: **data classification tag** (for example Public, Internal, Confidential, Restricted), **data steward name and email**, **SLA** for freshness, triage, and resolution, **contract version**, and **certification status** (starts as `draft`).
   - Classification safety: restricted or confidential datasets must use masked or synthetic fixtures in tests, and must never dump raw sensitive rows into plain logs.
4. **Stage 3 — Feature Map and Dependency Graph, before build work fans out.** Write a machine-readable Feature Map and Dependency Graph, for example `feature-map.yaml` or `feature-map.json`. Do this before any parallel build starts. Each feature entry must declare:
   - `feature_id` and a plain-language description
   - `depends_on`: upstream features, contracts, datasets, or transforms that must finish first
   - `outputs` / `owned_paths`: explicit, non-overlapping files, tables, or schemas so parallel workers do not collide
   - `contract_ref`: which data contract governs the feature
   - `verify_cmd`: the exact test and contract-check command that proves the feature works
   Treat the map as a Directed Acyclic Graph (DAG), a graph of dependencies with no loops. If a cycle exists, stop and fix the map. Group independent features into **parallel execution waves**: wave 0 is every feature with an empty `depends_on`; each later wave is every feature whose `depends_on` entries all finished in earlier waves.
5. **Stage 4 — Parallel build using the Execution Adapter.** Read the parallel build path from `env.md`. When the host supports a local filesystem and Git, the default is Git worktrees (isolated working directories on separate branches from the same repository) plus an agent swarm, so each worker builds, tests, and validates one independent feature in isolation. If the host is workspace-job-based or query-only, use the recorded path instead: separate branches, separate notebooks or jobs, or sequential wave execution. Do not fail just because worktrees are unavailable. Give each worker non-overlapping `owned_paths`. Each worker runs that feature's `verify_cmd` through the recorded run and test path. Finish a wave only after every feature in that wave passes its tests and contract checks, then start the next wave. Do not let two workers edit the same path. Follow `git` when the host can use Git: feature branches only, never push to `main`.
6. **Stage 5 — Test-Driven Development small vertical slice.** Follow Test-Driven Development, writing the failing test before the code (TDD). Write failing tests first covering **happy cases**, **unhappy cases**, and **explicit safeguarding fail points**. Make code changes through the coding path recorded in `env.md`. When that path is `delegate-coding-cursor`, use it. If the host is query-only or workspace-job-based, such as Databricks Genie, run the pre-deployed configurable job or script, or hand off the code change per `env.md`, rather than failing. Use strict linter rules and minimal clean comments until every test passes. When more than one independent feature exists, run this stage on the isolated path for that feature.
7. **Stage 6 — Progressive scaling loop (1% → 10% → 100%).** Scale data volume progressively against the same contract. Read the scaling percentages from the configuration file, not from hardcoded values.
   - **Closed loopback on any failure.** Never hack around a scaling failure. Revisit the original dataset analysis to see what was missed. Classify the failure as either a *missed valid edge case* (refine and version-bump the data contract, and add a TDD regression test) or *genuinely bad upstream data* (keep the contract strict, route to quarantine or dead-letter, and alert the steward within the SLA). Then rerun from the failed stage.
   - Push ingestion and transforms toward **1000x faster**: bulk loading, Structured Query Language (SQL) push-down, indexing or partitioning, and vectorized or streaming transforms. Any claimed speedup needs reproducible before-and-after benchmarks and locked output-match checks.
8. **Stage 7 — Final data verification and reconciliation gate.** Run full source-to-target reconciliation. Run an idempotency check: rerun a partition and verify identical counts and hashes. Record standard data quality metrics: **data freshness**, **data completeness**, uniqueness, validity, consistency, and accuracy. Every metric needs its source, its date, and the command that produced it.
9. **Stage 8 — Maker-Checker governance gate, then certify and tag as production-ready.** Only after every verification gate in the earlier stages passes with zero unresolved failures, run `playbooks/data-governance.md` as the pre-certification Maker-Checker gate. The Maker (the engineer or pipeline author) submits the contract, tags, and verification evidence. The Checker (an automated contract and tag validator plus an independent reviewer or data steward, never the Maker approving their own work) confirms every mandatory setting is present, valid, and tested. Only after that gate passes, tag the data asset as **`certified` / `production-ready`**. Attach its quality scorecard (freshness, completeness, and the standard metrics), classification tag, steward name and email, contract version, and SLA, so business users know it is trusted, governed, and authoritative for downstream analysis.
10. **Callable, configurable script deliverable (human or agent).** The ultimate output of Day 1 work must be a deterministic, reusable script or command-line interface (CLI) that **either a human or a Large Language Model (LLM) agent** can call directly. Never leave a one-off manual notebook or an ad-hoc command sequence as the deliverable. Write or invoke the script through the coding path and run and test path recorded in `env.md`. When the host supports repository coding, `delegate-coding-cursor` is the default. If the host is query-only or workspace-job-based, run the pre-deployed configurable job or script, or hand off the code change per `env.md`, rather than failing. The script must be **configurable** through an external configuration file (for example YAML or JSON), with optional command-line flag overrides, rather than hardcoded values. Configurable settings include source and target locations, environment or profile, scaling percentages (`1%`, `10%`, `100%`), data contract path, quality thresholds, SLA limits, dead-letter queue paths, alert targets, and governance audit rules. The Day 1 script must also read the Feature Map so a human, an LLM agent, or a swarm coordinator can run one feature (`--feature <id>`), one wave (`--wave <n>`), or the full dependency-ordered pipeline. Each script must return clear deterministic exit codes (`0` on pass, non-zero on failure), emit both human-readable and machine-readable output (such as JSON) so a human or an automated loop can parse results, alerts, dead-letter counts, SLA checks, and governance flags cleanly, and be idempotent and safe to rerun.
11. **Carry out the numbered steps in order.** Mark a step done only when its check passes. If a step is wrong or missing, update the written steps before continuing. If the owner requested a one-off shortcut, log it in `work-ledger` before going on.

## Skills used
- `delusion-engineer` references: `core-standards.md` and `references/stacks/data.md`
- `delusion-engineer` playbook: `playbooks/data-governance.md` as the pre-certification Maker-Checker gate
- `work-ledger`
- `step-by-step`
- `hand-off` and `hand-back`, including when a query-only host must hand a code change to a coding-capable agent
- `git`, when the Execution Adapter coding or parallel build path uses Git
- `delegate-coding-cursor`, when the Execution Adapter coding path names it
- `write-clean-codes`
- `owasp`, when the pipeline reads or writes untrusted input, credentials, or personal details
- `cloud-security`, when the data store, warehouse, or job runs in a cloud account
- `deep-review`

## Verification gate
- The `step-by-step` big picture and numbered checkable step list were written before execution, and each step's check was recorded.
- `playbooks/data-init.md` Gate 1 and Gate 2 both passed before Day 1 development or parallel builds started. If either gate failed, this playbook did not start.
- Coding, parallel builds, tests, and script runs used the Execution Adapter paths recorded in `env.md`. A query-only or workspace-job host ran the pre-deployed job or handed off the code change. It did not fail only because Git worktrees or `delegate-coding-cursor` were unavailable.
- The profile report exists and was written from the real dataset before pipeline code.
- The data contract is machine-readable, starts as `draft`, and includes schema, types, ranges, per-rule fail-point actions, classification tag, steward name and email, SLA, and contract version.
- A machine-readable Feature Map and Dependency Graph exists before build fan-out. Every feature declares `feature_id`, description, `depends_on`, non-overlapping `outputs` / `owned_paths`, `contract_ref`, and `verify_cmd`. The graph is a DAG with no loops, and independent features are grouped into parallel execution waves.
- Parallel workers used the recorded parallel build path. When the host supports Git worktrees, that path was used. Each worker built, tested, and validated one feature in isolation. A wave finished only after tests and contract checks passed. No two workers owned the same path.
- Restricted or confidential tests used masked or synthetic fixtures. No raw sensitive rows appear in plain logs.
- Happy-case, unhappy-case, and safeguarding fail-point tests were written first and then passed. Strict linter rules passed. Comments stay minimal.
- Scaling ran 1% → 10% → 100% against the same contract, with those percentages read from configuration. Any failure looped back to dataset analysis and was classified before a rerun.
- Source-to-target reconciliation, the idempotency rerun, and the standard quality metrics all passed, with commands and output recorded.
- `playbooks/data-governance.md` ran as the pre-certification Maker-Checker gate. The Checker was not the Maker. Every mandatory contract setting and tag was present, valid, and tested.
- The asset is tagged `certified` / `production-ready` only after every gate, including the Maker-Checker gate, passed with zero unresolved failures.
- A deterministic, reusable script or CLI exists that either a human or an LLM agent can call directly. It reads an external configuration file and the Feature Map, accepts optional flag overrides, and can run `--feature <id>`, `--wave <n>`, or the full dependency-ordered pipeline. Settings such as source and target locations, environment or profile, scaling percentages, contract path, quality thresholds, SLA limits, dead-letter queue paths, alert targets, and governance audit rules are not hardcoded. The script returns `0` on pass and a non-zero exit code on failure, emits both human-readable and machine-readable output (such as JSON), and is idempotent and safe to rerun. The deliverable is not a one-off manual notebook or an ad-hoc command sequence.
- No shortcut was taken unless the owner explicitly requested a one-off, and that one-off is in `work-ledger` with the reason, accepted risk, and required future improvement.
- No invented number appears. Every figure has a source, a date, and the command that produced it.

## Output
A Day 1 data report: the profile report path, the contract and its version, the Feature Map path and wave plan, the Execution Adapter paths used, parallel build and merge results, test results, scaling results at 1%, 10% and 100%, reconciliation and quality metrics, the Maker-Checker governance result, certification status, the attached scorecard and governance fields, the configuration file path, the callable script or CLI path and how to rerun one feature, one wave, or the full pipeline, any logged shortcut, known limits, and the next step.

## Legend

- **CI:** continuous integration, automated checks that run when code changes.
- **CLI:** command-line interface, a script a human or an agent can call with explicit arguments.
- **DAG:** Directed Acyclic Graph, a graph of dependencies with no loops.
- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **LLM:** Large Language Model, an automated agent that can call the same script a human can call.
- **Maker-Checker:** a two-role control. The Maker creates or updates the work. The Checker is a different reviewer who verifies it.
- **SLA:** Service Level Agreement, the promised time to keep data fresh and to triage and resolve a failure.
- **SQL:** Structured Query Language, the language used to query a relational database.
- **TDD:** Test-Driven Development, writing the failing test before the code.
- **YAML:** a human-readable text format for configuration files.
