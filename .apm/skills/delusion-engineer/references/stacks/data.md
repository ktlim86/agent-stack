# Stack: data engineering

Load this file when the work is a data pipeline, warehouse, lake, extract-transform-load job, or analytical query path. Do not copy the skills named here. Load them and follow them.

## Skills to wire in

- `write-clean-codes` for pipeline and transform code, linting, and tests.
- `owasp` when the pipeline reads or writes untrusted input, credentials, or personal details.
- `cloud-security` when the data store, warehouse, or job runs in a cloud account.

This repository has no separate data-engineering skill. Follow the project's own warehouse, orchestrator, and query tools from `env.md`. Do not invent a tool the project does not use. Record that stack with `playbooks/data-engineering/data-init.md` before Day 1, Day 2, or Governance work starts.

## Playbooks this stack uses

- `playbooks/data-engineering/data-init.md` to set up or confirm a data engineering workspace. It has two sequential gates. Gate 1 records the workspace, department stack, and Execution Adapter (host capability level, coding path, parallel build path, and run and test path), then runs tool and connectivity smoke checks. Gate 2 runs a pre-flight profiling check against the real source dataset. Both gates must pass before Day 1 development or parallel builds start. Keep `playbooks/software-engineering/init.md` for general software engineering.
- `playbooks/data-engineering/data-day1.md` for a first trusted load of a dataset, a new data pipeline, a data contract, or an ingest request. That playbook is the closed loop: profile the real dataset, write a machine-readable data contract, write a lightweight Data Product Requirements Document (Data PRD) as `prd_XXXX.md`, split it into story cards named `story_YYYY.md` with story points, compile those cards into a Feature Map and Dependency Graph with wave totals and a critical path, using `references/agile-templates.md`, fan independent story cards out using the parallel build path in `env.md`, record real completion durations, build a Test-Driven Development slice, scale 1% → 10% → 100%, reconcile, run the Maker-Checker gate (the Maker creates or updates the work, and a different Checker verifies it) in `playbooks/data-governance/data-governance.md`, then certify. When the host supports Git worktrees (isolated working directories on separate branches from the same repository), that is the default parallel path.
- `playbooks/data-engineering/data-day2.md` to operate, heal, harden, and evolve a live data pipeline: Service Level Agreement (SLA) monitoring, dead-letter queue triage and replay, schema-drift repair, contract evolution, performance and cost drift, and the scheduled governance audit.
- `playbooks/data-governance/data-governance.md` as the independent Maker-Checker gate before certification or a contract change ships, as the scheduled compliance audit, and as a standalone governance run.

Keep the checks below aligned with the contract, the governance tags, the SLA, and progressive scaling.

## Data-product composition boundary

`playbooks/data-engineering/data-day1.md` stays focused on building and certifying a trusted data asset or pipeline: profiling, contract, Data PRD, story cards, Feature Map, scaling, reconciliation, Maker-Checker certification, and the callable script.

For a broader data product, such as a data policy runner, a governance dashboard, or a user interface, compose the existing `delusion-engineer` playbooks. Use `playbooks/data-engineering/data-init.md` → `playbooks/data-engineering/data-day1.md` → `playbooks/data-engineering/data-day2.md` plus `playbooks/data-governance/data-governance.md` for the data assets, contracts, and configurable scripts. Use `playbooks/software-engineering/spec.md` → `playbooks/software-engineering/build.md` → `playbooks/software-engineering/verify.md` → `playbooks/software-engineering/ship.md`, with `references/stacks/backend.md` and `references/stacks/web.md`, to build the service or user interface that wraps and invokes those scripts.

## Checks this stack requires

- **Schema and storage design.** Use clear types, primary keys and unique keys, and partitioning, clustering or indexing that matches the query path. Record schema evolution and backward compatibility in writing. When the owner's stack uses Structured Query Language (SQL), prefer a plain SQL-queryable database over a store that cannot be queried that way. Put the schema in a machine-readable data contract a standard pipeline can enforce.
- **Idempotent and resumable pipelines.** Retries must be safe. Upserts and merges must be deterministic. Use checkpointing or watermarks. Backfills must resume without duplicating rows or silently dropping rows on rerun.
- **Data quality and reconciliation gates.** Run automated row-count reconciliation, null or blank-value checks, duplicate detection, range and schema validation, freshness and late-arriving data handling, and point-in-time correctness where historical accuracy matters. Each contract rule names `hard-fail` or `quarantine`.
- **Governance tags and SLA.** The contract records the data classification tag, data steward name and email, SLA for freshness, triage and resolution, contract version, and certification status. Restricted or confidential datasets use masked or synthetic fixtures in tests. Do not dump raw sensitive rows into plain logs.
- **Progressive scaling.** Scale 1% → 10% → 100% against the same contract. On a scaling failure, loop back to dataset analysis. Do not hack around the failure.
- **1000x ingestion and query performance.** Load in batches or bulk, not row by row. Push filtering and aggregation down into SQL. Use vectorized or streaming transforms. Avoid full-table scans and N+1 lookups (one extra lookup per row instead of one batched lookup). Any claimed speedup needs reproducible before-and-after throughput and latency benchmarks on identical inputs.
- **Observability and lineage.** Send bad records to a dead-letter path. Record source-to-target lineage. Alert on silent schema drift or volume anomalies, and alert the steward within the SLA.
- **Callable, configurable script deliverable (human or agent).** The ultimate output of Day 1, Day 2, and Governance work must be a deterministic, reusable script or command-line interface (CLI) that **either a human or a Large Language Model (LLM) agent** can call directly. Never leave a one-off manual notebook or an ad-hoc command sequence as the deliverable. Each script must be configurable through an external configuration file, for example YAML (a human-readable settings format) or JavaScript Object Notation (JSON), with optional command-line flag overrides, rather than hardcoded values. Configurable settings include source and target locations, environment or profile, scaling percentages (`1%`, `10%`, `100%`), data contract path, quality thresholds, SLA limits, dead-letter queue paths, alert targets, and governance audit rules. Each script must return clear deterministic exit codes (`0` on pass, non-zero on failure), emit both human-readable and machine-readable output (such as JSON) so a human or an automated loop can parse results, alerts, dead-letter counts, SLA checks, and governance flags cleanly, and be idempotent and safe to rerun. Treat a missing script, hardcoded settings, a missing machine-readable result, or a non-deterministic rerun as a failed check.
- **Day 1 Agile squad sequence and Feature Map.** Before Day 1 build work fans out, write a lightweight Data Product Requirements Document (Data PRD) as `prd_XXXX.md`, split it into story cards named `story_YYYY.md` with story points, then compile those cards into a machine-readable Feature Map and Dependency Graph, for example `feature-map.yaml` or `feature-map.json`. Follow `references/agile-templates.md`. `XXXX` and `YYYY` are monotonically increasing 4-digit running numbers that are never reused. Each story card must declare `story_id`, title, acceptance criteria, story points, non-overlapping `outputs` / `owned_paths`, `contract_ref`, and `verify_cmd`. Treat the map as a Directed Acyclic Graph (DAG), a graph of dependencies with no loops, group independent story cards into parallel execution waves, and record total story points per wave and the critical path. Use the parallel build path recorded in `env.md`. When the host supports Git worktrees, an agent swarm uses them so each parallel agent builds, tests, and validates one independent story card in isolation, then finishes the wave once its tests and contract checks pass. If worktrees are unavailable, use separate branches, separate notebooks or jobs, or sequential waves. Do not fail only because worktrees are missing. Record real `started_at`, `completed_at`, and `actual_duration` for each story card and wave. The Day 1 CLI must read the configuration file and the Feature Map so a human, an LLM agent, or a swarm coordinator can run one feature (`--feature <id>`), one wave (`--wave <n>`), or the full dependency-ordered pipeline. Treat a missing Data PRD, missing story cards, a missing map, overlapping owned paths, a dependency loop, an invented duration, or a CLI that cannot select a feature or a wave as a failed check.

Never invent a row count, latency, or throughput figure. Every number needs its source, its date, and the command that produced it.

## Legend

- **CLI:** command-line interface, a script a human or an agent can call with explicit arguments.
- **DAG:** Directed Acyclic Graph, a graph of dependencies with no loops.
- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **LLM:** Large Language Model, an automated agent that can call the same script a human can call.
- **Maker-Checker:** a two-role control. The Maker creates or updates the work. The Checker is a different reviewer who verifies it.
- **PRD:** Product Requirements Document. A Data PRD is the written specification of what the data product must deliver and why.
- **N+1:** one lookup to load a list, then one extra lookup per row, instead of one batched lookup.
- **OWASP:** a published list of common web security failures, used here through the `owasp` skill.
- **SLA:** Service Level Agreement, the promised time to keep data fresh and to triage and resolve a failure.
- **SQL:** Structured Query Language, the language used to query a relational database.
- **YAML:** a human-readable text format for configuration files.
