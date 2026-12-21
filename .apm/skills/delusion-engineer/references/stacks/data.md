# Stack: data engineering

Load this file when the work is a data pipeline, warehouse, lake, extract-transform-load job, or analytical query path. Do not copy the skills named here. Load them and follow them.

## Skills to wire in

- `write-clean-codes` for pipeline and transform code, linting, and tests.
- `owasp` when the pipeline reads or writes untrusted input, credentials, or personal details.
- `cloud-security` when the data store, warehouse, or job runs in a cloud account.

This repository has no separate data-engineering skill. Follow the project's own warehouse, orchestrator, and query tools from `env.md`. Do not invent a tool the project does not use.

## Day 1 builds

A first trusted load of a dataset, a new data pipeline, a data contract, or an ingest request uses `playbooks/data-day1.md`. That playbook is the closed loop: profile the real dataset, write a machine-readable data contract, build a Test-Driven Development slice, scale 1% → 10% → 100%, reconcile, then certify. Keep the checks below aligned with that contract, the governance tags, the Service Level Agreement (SLA), and progressive scaling.

## Checks this stack requires

- **Schema and storage design.** Use clear types, primary keys and unique keys, and partitioning, clustering or indexing that matches the query path. Record schema evolution and backward compatibility in writing. When the owner's stack uses Structured Query Language (SQL), prefer a plain SQL-queryable database over a store that cannot be queried that way. Put the schema in a machine-readable data contract a standard pipeline can enforce.
- **Idempotent and resumable pipelines.** Retries must be safe. Upserts and merges must be deterministic. Use checkpointing or watermarks. Backfills must resume without duplicating rows or silently dropping rows on rerun.
- **Data quality and reconciliation gates.** Run automated row-count reconciliation, null or blank-value checks, duplicate detection, range and schema validation, freshness and late-arriving data handling, and point-in-time correctness where historical accuracy matters. Each contract rule names `hard-fail` or `quarantine`.
- **Governance tags and SLA.** The contract records the data classification tag, data steward name and email, SLA for freshness, triage and resolution, contract version, and certification status. Restricted or confidential datasets use masked or synthetic fixtures in tests. Do not dump raw sensitive rows into plain logs.
- **Progressive scaling.** Scale 1% → 10% → 100% against the same contract. On a scaling failure, loop back to dataset analysis. Do not hack around the failure.
- **1000x ingestion and query performance.** Load in batches or bulk, not row by row. Push filtering and aggregation down into SQL. Use vectorized or streaming transforms. Avoid full-table scans and N+1 lookups (one extra lookup per row instead of one batched lookup). Any claimed speedup needs reproducible before-and-after throughput and latency benchmarks on identical inputs.
- **Observability and lineage.** Send bad records to a dead-letter path. Record source-to-target lineage. Alert on silent schema drift or volume anomalies, and alert the steward within the SLA.

Never invent a row count, latency, or throughput figure. Every number needs its source, its date, and the command that produced it.

## Legend

- **N+1:** one lookup to load a list, then one extra lookup per row, instead of one batched lookup.
- **OWASP:** a published list of common web security failures, used here through the `owasp` skill.
- **SLA:** Service Level Agreement, the promised time to keep data fresh and to triage and resolve a failure.
- **SQL:** Structured Query Language, the language used to query a relational database.
