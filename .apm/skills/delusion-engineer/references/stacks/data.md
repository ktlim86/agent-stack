# Stack: data engineering

Load this file when the work is a data pipeline, warehouse, lake, extract-transform-load job, or analytical query path. Do not copy the skills named here. Load them and follow them.

## Skills to wire in

- `write-clean-codes` for pipeline and transform code, linting, and tests.
- `owasp` when the pipeline reads or writes untrusted input, credentials, or personal details.
- `cloud-security` when the data store, warehouse, or job runs in a cloud account.

This repository has no separate data-engineering skill. Follow the project's own warehouse, orchestrator, and query tools from `env.md`. Do not invent a tool the project does not use.

## Playbooks this stack uses

- `playbooks/data-day1.md` for a first trusted load of a dataset, a new data pipeline, a data contract, or an ingest request. That playbook is the closed loop: profile the real dataset, write a machine-readable data contract, build a Test-Driven Development slice, scale 1% → 10% → 100%, reconcile, run the Maker-Checker gate (the Maker creates or updates the work, and a different Checker verifies it) in `playbooks/data-governance.md`, then certify.
- `playbooks/data-day2.md` to operate, heal, harden, and evolve a live data pipeline: Service Level Agreement (SLA) monitoring, dead-letter queue triage and replay, schema-drift repair, contract evolution, performance and cost drift, and the scheduled governance audit.
- `playbooks/data-governance.md` as the independent Maker-Checker gate before certification or a contract change ships, as the scheduled compliance audit, and as a standalone governance run.

Keep the checks below aligned with the contract, the governance tags, the SLA, and progressive scaling.

## Checks this stack requires

- **Schema and storage design.** Use clear types, primary keys and unique keys, and partitioning, clustering or indexing that matches the query path. Record schema evolution and backward compatibility in writing. When the owner's stack uses Structured Query Language (SQL), prefer a plain SQL-queryable database over a store that cannot be queried that way. Put the schema in a machine-readable data contract a standard pipeline can enforce.
- **Idempotent and resumable pipelines.** Retries must be safe. Upserts and merges must be deterministic. Use checkpointing or watermarks. Backfills must resume without duplicating rows or silently dropping rows on rerun.
- **Data quality and reconciliation gates.** Run automated row-count reconciliation, null or blank-value checks, duplicate detection, range and schema validation, freshness and late-arriving data handling, and point-in-time correctness where historical accuracy matters. Each contract rule names `hard-fail` or `quarantine`.
- **Governance tags and SLA.** The contract records the data classification tag, data steward name and email, SLA for freshness, triage and resolution, contract version, and certification status. Restricted or confidential datasets use masked or synthetic fixtures in tests. Do not dump raw sensitive rows into plain logs.
- **Progressive scaling.** Scale 1% → 10% → 100% against the same contract. On a scaling failure, loop back to dataset analysis. Do not hack around the failure.
- **1000x ingestion and query performance.** Load in batches or bulk, not row by row. Push filtering and aggregation down into SQL. Use vectorized or streaming transforms. Avoid full-table scans and N+1 lookups (one extra lookup per row instead of one batched lookup). Any claimed speedup needs reproducible before-and-after throughput and latency benchmarks on identical inputs.
- **Observability and lineage.** Send bad records to a dead-letter path. Record source-to-target lineage. Alert on silent schema drift or volume anomalies, and alert the steward within the SLA.
- **Callable script deliverable (human or agent).** The ultimate output of Day 1, Day 2, and Governance work must be a deterministic, reusable script or command-line interface (CLI) that **either a human or a Large Language Model (LLM) agent** can call directly. Never leave a one-off manual notebook or an ad-hoc command sequence as the deliverable. Each script must take its configuration and data contract as explicit arguments or files, return clear deterministic exit codes (`0` on pass, non-zero on failure), emit both human-readable and machine-readable output (such as JavaScript Object Notation (JSON)) so a human or an automated loop can parse results, alerts, dead-letter counts, SLA checks, and governance flags cleanly, and be idempotent and safe to rerun. Treat a missing script, a missing machine-readable result, or a non-deterministic rerun as a failed check.

Never invent a row count, latency, or throughput figure. Every number needs its source, its date, and the command that produced it.

## Legend

- **CLI:** command-line interface, a script a human or an agent can call with explicit arguments.
- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **LLM:** Large Language Model, an automated agent that can call the same script a human can call.
- **Maker-Checker:** a two-role control. The Maker creates or updates the work. The Checker is a different reviewer who verifies it.
- **N+1:** one lookup to load a list, then one extra lookup per row, instead of one batched lookup.
- **OWASP:** a published list of common web security failures, used here through the `owasp` skill.
- **SLA:** Service Level Agreement, the promised time to keep data fresh and to triage and resolve a failure.
- **SQL:** Structured Query Language, the language used to query a relational database.
