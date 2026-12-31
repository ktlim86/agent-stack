# Stack: data engineering

Load this file when the work is a data pipeline, warehouse, lake, extract-transform-load job, or analytical query path. Do not copy the skills named here. Load them and follow them.

## Skills to wire in

- `write-clean-codes` for pipeline and transform code, linting, and tests.
- `owasp` when the pipeline reads or writes untrusted input, credentials, or personal details.
- `cloud-security` when the data store, warehouse, or job runs in a cloud account.

This repository has no separate data-engineering skill. Follow the project's own warehouse, orchestrator, and query tools from `env.md`. Do not invent a tool the project does not use. Record that stack with `playbooks/data-engineering/data-init.md` before Day 1, Day 2, or Governance work starts.

## Playbooks this stack uses

- `playbooks/data-engineering/data-init.md` to set up or confirm a data engineering workspace. It has two sequential gates. Gate 1 records the workspace, department stack, policy runner command or the Bootstrap-mode mark, and Execution Adapter (host capability level, coding path, parallel build path, and run and test path), then runs tool and connectivity smoke checks. Gate 2 runs a pre-flight profiling check against the real source dataset. Both gates must pass before Day 1 development or parallel builds start. Keep `playbooks/software-engineering/init.md` for general software engineering.
- Standalone Day 1 playbooks for one stage: `data-profile.md`, `data-contract.md`, `data-spec.md`, `data-build.md`, `data-verify.md`, and `data-certify.md`. Standalone Day 2 playbooks for one pillar: `data-monitor.md`, `data-dlq-replay.md`, `data-drift-repair.md`, `data-contract-evolve.md`, and `data-optimize.md`.
- `playbooks/data-engineering/data-day1.md` only for a full end-to-end automatic Day 1 run. It calls Stage 1 `data-init.md`, Stage 2 `data-profile.md`, Stage 3 `data-contract.md`, Stage 4 `data-governance.md`, Stage 5 `data-spec.md`, Stage 6 `data-build.md`, Stage 7 `data-verify.md` (including the pass/fail Data-Quality Check), and Stage 8 `data-certify.md`.
- `playbooks/data-engineering/data-day2.md` only for a full end-to-end automatic Day 2 run. It calls Pillar 1 `data-monitor.md`, Pillar 2 `data-dlq-replay.md`, Pillar 3 `data-drift-repair.md`, Pillar 4 `data-contract-evolve.md`, Pillar 5 `data-optimize.md`, and Pillar 6 `data-governance.md`.
- `playbooks/data-governance/data-governance.md` as the independent Maker-Checker gate before certification or a contract change ships, as the scheduled compliance audit, and as a standalone governance run. Policy rules and time-bound waivers live in Git. Blank templates and example data are in `references/data-policy-templates.md`.

Keep the checks below aligned with the contract, the governance tags, the SLA, and progressive scaling.

## Data-product composition boundary

Day 1 stays focused on building and certifying a trusted data asset or pipeline. A full automatic run uses `data-day1.md`. A single stage uses the matching standalone playbook.

For a broader data product, such as a data policy runner, a governance dashboard, or a user interface, compose the existing `delusion-engineer` playbooks. Use `playbooks/data-engineering/data-init.md` → `playbooks/data-engineering/data-day1.md` → `playbooks/data-engineering/data-day2.md` plus `playbooks/data-governance/data-governance.md` for the data assets, contracts, and configurable scripts. Use `playbooks/software-engineering/spec.md` → `playbooks/software-engineering/build.md` → `playbooks/software-engineering/verify.md` → `playbooks/software-engineering/ship.md`, with `references/stacks/backend.md` and `references/stacks/web.md`, to build the service or user interface that wraps and invokes those scripts. Policy file shapes, waiver shapes, and the runner JavaScript Object Notation (JSON) output contract are in `references/data-policy-templates.md`.

## Checks this stack requires

- **Schema and storage design.** Use clear types, primary keys and unique keys, and partitioning, clustering or indexing that matches the query path. Record schema evolution and backward compatibility in writing. When the owner's stack uses Structured Query Language (SQL), prefer a plain SQL-queryable database over a store that cannot be queried that way. Put the schema in a machine-readable data contract a standard pipeline can enforce.
- **Idempotent and resumable pipelines.** Retries must be safe. Upserts and merges must be deterministic. Use checkpointing or watermarks. Backfills must resume without duplicating rows or silently dropping rows on rerun.
- **Data quality and reconciliation gates.** Run automated row-count reconciliation, null or blank-value checks, duplicate detection, range and schema validation, freshness and late-arriving data handling, and point-in-time correctness where historical accuracy matters. Each contract rule names `hard-fail` or `quarantine`.
- **Governance tags and SLA.** The contract records the data classification tag, data steward name and email, SLA for freshness, triage and resolution, contract version, and certification status. Restricted or confidential datasets use masked or synthetic fixtures in tests. Do not dump raw sensitive rows into plain logs. Enforce those rules with Policy as Code from Git, using `references/data-policy-templates.md`. Never disable or suppress a policy rule. Record a temporary exception as a time-bound waiver with an independent Checker and a mandatory expiry date.
- **Progressive scaling.** Scale 1% → 10% → 100% against the same contract. On a scaling failure, loop back to dataset analysis. Do not hack around the failure.
- **1000x ingestion and query performance.** Load in batches or bulk, not row by row. Push filtering and aggregation down into SQL. Use vectorized or streaming transforms. Avoid full-table scans and N+1 lookups (one extra lookup per row instead of one batched lookup). Any claimed speedup needs reproducible before-and-after throughput and latency benchmarks on identical inputs.
- **Observability and lineage.** Send bad records to a dead-letter path. Record source-to-target lineage. Alert on silent schema drift or volume anomalies, and alert the steward within the SLA.
- **Callable, configurable script deliverable (human or agent).** The ultimate output of Day 1, Day 2, and Governance work must be a deterministic, reusable script or command-line interface (CLI) that **either a human or a Large Language Model (LLM) agent** can call directly. Never leave a one-off manual notebook or an ad-hoc command sequence as the deliverable. Each script must be configurable through an external configuration file, for example YAML (a human-readable settings format) or JavaScript Object Notation (JSON), with optional command-line flag overrides, rather than hardcoded values. Configurable settings include source and target locations, environment or profile, scaling percentages (`1%`, `10%`, `100%`), data contract path, quality thresholds, SLA limits, dead-letter queue paths, alert targets, and governance audit rules. Each script must return clear deterministic exit codes (`0` on pass, non-zero on failure), emit both human-readable and machine-readable output (such as JSON) so a human or an automated loop can parse results, alerts, dead-letter counts, SLA checks, and governance flags cleanly, and be idempotent and safe to rerun. Treat a missing script, hardcoded settings, a missing machine-readable result, or a non-deterministic rerun as a failed check.
- **Day 1 Agile squad sequence and Feature Map.** Before Day 1 build work fans out, write a lightweight Data Product Requirements Document (Data PRD) as `prd_XXXX.md`, split it into story cards named `story_YYYY.md` with story points, then compile those cards into a machine-readable Feature Map and Dependency Graph, for example `feature-map.yaml` or `feature-map.json`. Follow `references/agile-templates.md`. `XXXX` and `YYYY` are monotonically increasing 4-digit running numbers that are never reused. Each story card must declare `story_id`, title, acceptance criteria, story points, non-overlapping `outputs` / `owned_paths`, `contract_ref`, and `verify_cmd`. Treat the map as a Directed Acyclic Graph (DAG), a graph of dependencies with no loops, group independent story cards into parallel execution sprints, and record total story points per sprint and the critical path. Use the parallel build path recorded in `env.md`. When the host supports Git worktrees, an agent swarm uses them so each parallel agent builds, tests, and validates one independent story card in isolation, then finishes the sprint once its tests and contract checks pass. Create every worktree at `<project root>/.gittrees/<name>`, keep `.gittrees/` in the project's `.gitignore`, and record the worktree path on the matching Feature Map entry. After the branch is merged, remove the worktree with `git worktree remove` and `git worktree prune`. If worktrees are unavailable, use separate branches, separate notebooks or jobs, or sequential sprints. Do not fail only because worktrees are missing. Record real `started_at`, `completed_at`, and `actual_duration` for each story card and sprint. The Day 1 CLI must read the configuration file and the Feature Map so a human, an LLM agent, or a swarm coordinator can run one feature (`--feature <id>`), one sprint (`--sprint <n>`), or the full dependency-ordered pipeline. Treat a missing Data PRD, missing story cards, a missing map, overlapping owned paths, a dependency loop, an invented duration, or a CLI that cannot select a feature or a sprint as a failed check.

Never invent a row count, latency, or throughput figure. Every number needs its source, its date, and the command that produced it.

## Legend

- **CLI:** command-line interface, a script a human or an agent can call with explicit arguments.
- **DAG:** Directed Acyclic Graph, a graph of dependencies with no loops.
- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **LLM:** Large Language Model, an automated agent that can call the same script a human can call.
- **Policy as Code:** governance rules stored as versioned files in Git and checked by a policy runner.
- **Maker-Checker:** a two-role control. The Maker creates or updates the work. The Checker is a different reviewer who verifies it.
- **PRD:** Product Requirements Document. A Data PRD is the written specification of what the data product must deliver and why.
- **N+1:** one lookup to load a list, then one extra lookup per row, instead of one batched lookup.
- **OWASP:** a published list of common web security failures, used here through the `owasp` skill.
- **SLA:** Service Level Agreement, the promised time to keep data fresh and to triage and resolve a failure.
- **SQL:** Structured Query Language, the language used to query a relational database.
- **YAML:** a human-readable text format for configuration files.
