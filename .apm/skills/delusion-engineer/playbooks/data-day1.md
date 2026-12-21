# Playbook: Day 1 data engineering

Build a trusted data asset from a real dataset, through a closed loop. Always strive for **1000x faster, better, trusted, and high-quality data**. Take no shortcuts unless the owner explicitly requests a one-off, and even then log the shortcut, reason, accepted risk, and required future improvement in `work-ledger`.

## Before you start
Do not start this playbook until `init` has run for this workspace: `env.md` and `README.md` exist, runtimes and lockfiles are pinned, check commands are known, continuous integration (CI) is checked, and secrets hygiene is in place. If any is missing, stop, say so in one line, and run `playbooks/init.md` first. Then read `env.md`, `README.md`, `references/core-standards.md`, and `references/stacks/data.md`. Follow `step-by-step`: show the big picture first (goal, definition of done, main parts, limits), then list small numbered steps (one action, one observable check, and what it depends on) before executing. Log every stage in `work-ledger`. Work in the cloud sandbox unless the owner explicitly asked to use their local computer.

## When to use
The owner says "day 1 data", "build a data pipeline", "data contract", "ingest dataset", or asks for a first trusted load of a dataset.

## Inputs
- The real dataset, or the path and access method named in `env.md`.
- The owner's goal from `README.md`.
- The data steward contact the owner supplies for the contract. Do not invent a name or email. Do not put unrelated personal details in logs.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Then list the small numbered steps, each with one action, one observable check, and what it depends on. The main parts are the six stages below. Record the plan in the work ledger.
2. **Stage 1 — Dataset profiling and distribution analysis.** Analyze the real dataset first, before writing pipeline code. Record distributions, nulls, blank values, skew, formats, timestamps, edge cases, and outliers. Save the profile report. Every figure needs its source, its date, and the command that produced it. Do not invent a count.
3. **Stage 2 — Machine-readable data contract, enforced by a standard pipeline.** Write a contract a standard pipeline can ingest and enforce automatically, without custom one-off glue. Include:
   - Strict schema, types, allowed values and ranges, and data quality checks.
   - Per-rule fail-point action: `hard-fail` (halt the pipeline) or `quarantine` (route bad rows to a dead-letter table and alert within the Service Level Agreement, the promised time to act (SLA)).
   - Mandatory governance and trust fields: **data classification tag** (for example Public, Internal, Confidential, Restricted), **data steward name and email**, **SLA** for freshness, triage, and resolution, **contract version**, and **certification status** (starts as `draft`).
   - Classification safety: restricted or confidential datasets must use masked or synthetic fixtures in tests, and must never dump raw sensitive rows into plain logs.
4. **Stage 3 — Test-Driven Development small vertical slice.** Follow Test-Driven Development, writing the failing test before the code (TDD). Write failing tests first covering **happy cases**, **unhappy cases**, and **explicit safeguarding fail points**. Build small through `delegate-coding-cursor` with strict linter rules and minimal clean comments until every test passes.
5. **Stage 4 — Progressive scaling loop (1% → 10% → 100%).** Scale data volume progressively against the same contract.
   - **Closed loopback on any failure.** Never hack around a scaling failure. Revisit the original dataset analysis to see what was missed. Classify the failure as either a *missed valid edge case* (refine and version-bump the data contract, and add a TDD regression test) or *genuinely bad upstream data* (keep the contract strict, route to quarantine or dead-letter, and alert the steward within the SLA). Then rerun from the failed stage.
   - Push ingestion and transforms toward **1000x faster**: bulk loading, Structured Query Language (SQL) push-down, indexing or partitioning, and vectorized or streaming transforms. Any claimed speedup needs reproducible before-and-after benchmarks and locked output-match checks.
6. **Stage 5 — Final data verification and reconciliation gate.** Run full source-to-target reconciliation. Run an idempotency check: rerun a partition and verify identical counts and hashes. Record standard data quality metrics: **data freshness**, **data completeness**, uniqueness, validity, consistency, and accuracy. Every metric needs its source, its date, and the command that produced it.
7. **Stage 6 — Maker-Checker governance gate, then certify and tag as production-ready.** Only after every verification gate in Stages 1 to 5 passes with zero unresolved failures, run `playbooks/data-governance.md` as the pre-certification Maker-Checker gate. The Maker (the engineer or pipeline author) submits the contract, tags, and verification evidence. The Checker (an automated contract and tag validator plus an independent reviewer or data steward, never the Maker approving their own work) confirms every mandatory setting is present, valid, and tested. Only after that gate passes, tag the data asset as **`certified` / `production-ready`**. Attach its quality scorecard (freshness, completeness, and the standard metrics), classification tag, steward name and email, contract version, and SLA, so business users know it is trusted, governed, and authoritative for downstream analysis.
8. **Callable script deliverable (human or agent).** The ultimate output of Day 1 work must be a deterministic, reusable script or command-line interface (CLI) that **either a human or a Large Language Model (LLM) agent** can call directly. Never leave a one-off manual notebook or an ad-hoc command sequence as the deliverable. Write the script through `delegate-coding-cursor`. Each script must take its configuration and data contract as explicit arguments or files, return clear deterministic exit codes (`0` on pass, non-zero on failure), emit both human-readable and machine-readable output (such as JavaScript Object Notation (JSON)) so a human or an automated loop can parse results, alerts, dead-letter counts, SLA checks, and governance flags cleanly, and be idempotent and safe to rerun.
9. **Carry out the numbered steps in order.** Mark a step done only when its check passes. If a step is wrong or missing, update the written steps before continuing. If the owner requested a one-off shortcut, log it in `work-ledger` before going on.

## Skills used
- `delusion-engineer` references: `core-standards.md` and `references/stacks/data.md`
- `delusion-engineer` playbook: `playbooks/data-governance.md` as the pre-certification Maker-Checker gate
- `work-ledger`
- `step-by-step`
- `hand-off` and `hand-back`
- `delegate-coding-cursor`
- `write-clean-codes`
- `owasp`, when the pipeline reads or writes untrusted input, credentials, or personal details
- `cloud-security`, when the data store, warehouse, or job runs in a cloud account
- `deep-review`

## Verification gate
- The `step-by-step` big picture and numbered checkable step list were written before execution, and each step's check was recorded.
- The profile report exists and was written from the real dataset before pipeline code.
- The data contract is machine-readable, starts as `draft`, and includes schema, types, ranges, per-rule fail-point actions, classification tag, steward name and email, SLA, and contract version.
- Restricted or confidential tests used masked or synthetic fixtures. No raw sensitive rows appear in plain logs.
- Happy-case, unhappy-case, and safeguarding fail-point tests were written first and then passed. Strict linter rules passed. Comments stay minimal.
- Scaling ran 1% → 10% → 100% against the same contract. Any failure looped back to dataset analysis and was classified before a rerun.
- Source-to-target reconciliation, the idempotency rerun, and the standard quality metrics all passed, with commands and output recorded.
- `playbooks/data-governance.md` ran as the pre-certification Maker-Checker gate. The Checker was not the Maker. Every mandatory contract setting and tag was present, valid, and tested.
- The asset is tagged `certified` / `production-ready` only after every gate, including the Maker-Checker gate, passed with zero unresolved failures.
- A deterministic, reusable script or CLI exists that either a human or an LLM agent can call directly. It takes configuration and the data contract as explicit arguments or files, returns `0` on pass and a non-zero exit code on failure, emits both human-readable and machine-readable output (such as JSON), and is idempotent and safe to rerun. The deliverable is not a one-off manual notebook or an ad-hoc command sequence.
- No shortcut was taken unless the owner explicitly requested a one-off, and that one-off is in `work-ledger` with the reason, accepted risk, and required future improvement.
- No invented number appears. Every figure has a source, a date, and the command that produced it.

## Output
A Day 1 data report: the profile report path, the contract and its version, test results, scaling results at 1%, 10% and 100%, reconciliation and quality metrics, the Maker-Checker governance result, certification status, the attached scorecard and governance fields, the callable script or CLI path and how to rerun it, any logged shortcut, known limits, and the next step.

## Legend

- **CI:** continuous integration, automated checks that run when code changes.
- **CLI:** command-line interface, a script a human or an agent can call with explicit arguments.
- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **LLM:** Large Language Model, an automated agent that can call the same script a human can call.
- **Maker-Checker:** a two-role control. The Maker creates or updates the work. The Checker is a different reviewer who verifies it.
- **SLA:** Service Level Agreement, the promised time to keep data fresh and to triage and resolve a failure.
- **SQL:** Structured Query Language, the language used to query a relational database.
- **TDD:** Test-Driven Development, writing the failing test before the code.
