# Playbook: data governance

Run the independent Maker-Checker gate and the contract and tag completeness audit. This playbook is separate and cross-cutting. `playbooks/data-engineering/data-day1.md` calls it as the pre-certification Maker-Checker gate. `playbooks/data-engineering/data-day2.md` calls it as the scheduled compliance audit. It can also run on its own. Always strive for **trusted, governed, and high-quality data**. Take no shortcuts unless the owner explicitly requests a one-off, and even then log the shortcut, reason, accepted risk, and required future improvement in `work-ledger`.

## Before you start
Do not start this playbook until `playbooks/data-engineering/data-init.md` has run for this workspace: `env.md` and `README.md` exist, runtimes and lockfiles are pinned, check commands are known, continuous integration (CI) is checked, secrets hygiene is in place, and `env.md` records the data pipeline platform, profiling tool, quality and testing tools, contract format and validator, governance catalog, and dead-letter queue settings. If any of that is missing, stop, say so in one line, and run `playbooks/data-engineering/data-init.md` first. Then read `env.md`, `README.md`, `references/core-standards.md`, and `references/stacks/data.md`. Use the data tooling and the Execution Adapter recorded in `env.md`: host capability level, coding path, parallel build path, and run and test path. Do not guess a platform, command, or host capability. Follow `step-by-step`: show the big picture first (goal, definition of done, main parts, limits), then list small numbered steps (one action, one observable check, and what it depends on) before executing. Log every stage in `work-ledger`. Work in the cloud sandbox unless the owner explicitly asked to use their local computer. Do not invent a steward name or email. Do not put unrelated personal details in logs.

## When to use
The owner says "data governance", "maker checker", "audit data tags", "governance dashboard", `playbooks/data-engineering/data-day1.md` is about to certify an asset, or `playbooks/data-engineering/data-day2.md` is running the scheduled compliance audit.

## Inputs
- The data assets in scope: a new asset about to be certified, a contract change about to ship, or every live data asset for a scheduled audit.
- Each asset's machine-readable data contract, tags, and verification evidence.
- The Maker: the engineer or pipeline author who created or updated the contract, tags, and evidence.
- The Checker: an automated contract and tag validator plus an independent reviewer or data steward. The Checker is never the Maker approving their own work.
- Open Service Level Agreement (SLA) breaches and open dead-letter queue (DLQ) items, if any exist.
- An external configuration file, for example YAML (a human-readable settings format) or JavaScript Object Notation (JSON), plus optional command-line flag overrides. Do not hardcode source or target locations, environment or profile, contract path, quality thresholds, SLA limits, dead-letter queue paths, alert targets, or governance audit rules.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Then list the small numbered steps, each with one action, one observable check, and what it depends on. The main parts are the three coverage areas below. Record the plan in the work ledger.
2. **Independent Maker-Checker process.** The Maker creates or updates the data contract, tags, and verification evidence. The Checker verifies that every mandatory contract setting and tag is present, valid, and tested before an asset is certified or a contract change ships. The Maker must not approve their own work. If the only available reviewer is the Maker, stop and ask the owner to name an independent Checker or data steward.
3. **Mandatory contract and asset completeness audit.** Scan new and existing data assets and flag any missing or invalid settings: **data classification tag**, **data steward name and email**, **Service Level Agreement (SLA)** (runtime and freshness, and quality thresholds), **data quality checks**, **per-rule fail-point actions** (`hard-fail` versus `quarantine` or dead-letter queue), **contract version**, and **certification status**. Record each flag with the asset name, the missing or invalid setting, and the evidence. Do not invent a steward, a tag, or a threshold.
4. **Governance dashboard and escalation.** Feed a clear governance dashboard that displays compliant versus flagged assets, the exact missing tags or contract settings, open SLA breaches, open dead-letter queue items, and the responsible data stewards. Route flagged items to the data steward and the engineering owner for remediation within the SLA, and log them in `work-ledger`.
5. **Callable, configurable script deliverable (human or agent).** The ultimate output of Governance work must be a deterministic, reusable script or command-line interface (CLI) that **either a human or a Large Language Model (LLM) agent** can call directly. Never leave a one-off manual notebook or an ad-hoc command sequence as the deliverable. Write or invoke the script through the coding path and run and test path recorded in `env.md`. When the host supports repository coding, `delegate-coding-cursor` is the default. If the host is query-only or workspace-job-based, such as Databricks Genie, run the pre-deployed configurable job or script, or hand off the code change per `env.md`, rather than failing. The script must be **configurable** through an external configuration file (for example YAML or JSON), with optional command-line flag overrides, rather than hardcoded values. Configurable settings include source and target locations, environment or profile, data contract path, quality thresholds, SLA limits, dead-letter queue paths, alert targets, and governance audit rules. Each script must return clear deterministic exit codes (`0` on pass, non-zero on failure), emit both human-readable and machine-readable output (such as JSON) so a human or an automated loop can parse results, alerts, dead-letter counts, SLA checks, and governance flags cleanly, and be idempotent and safe to rerun.
6. **Carry out the numbered steps in order.** Mark a step done only when its check passes. If a step is wrong or missing, update the written steps before continuing. If the owner requested a one-off shortcut, log it in `work-ledger` before going on.

## Skills used
- `delusion-engineer` references: `core-standards.md` and `references/stacks/data.md`
- `work-ledger`
- `step-by-step`
- `delegate-coding-cursor`, when the Execution Adapter coding path names it
- `hand-off` and `hand-back`, when a query-only host must hand a code change to a coding-capable agent
- `write-clean-codes`
- `deep-review`

## Verification gate
- The `step-by-step` big picture and numbered checkable step list were written before execution, and each step's check was recorded.
- The Maker produced or updated the contract, tags, and verification evidence. The Checker was an automated validator plus an independent reviewer or data steward, and was not the Maker.
- Every in-scope asset was scanned for data classification tag, data steward name and email, SLA (runtime and freshness, and quality thresholds), data quality checks, per-rule fail-point actions (`hard-fail` versus `quarantine` or dead-letter queue), contract version, and certification status. Missing or invalid settings are listed with evidence.
- The governance dashboard shows compliant versus flagged assets, exact missing tags or contract settings, open SLA breaches, open dead-letter queue items, and responsible data stewards.
- Flagged items were routed to the data steward and engineering owner for remediation within the SLA, and logged in `work-ledger`.
- An asset was not certified, and a contract change was not treated as shipped, unless the Maker-Checker gate passed.
- A deterministic, reusable script or CLI exists that either a human or an LLM agent can call directly. It reads an external configuration file, accepts optional flag overrides, and does not hardcode source and target locations, environment or profile, contract path, quality thresholds, SLA limits, dead-letter queue paths, alert targets, or governance audit rules. The script returns `0` on pass and a non-zero exit code on failure, emits both human-readable and machine-readable output (such as JSON), and is idempotent and safe to rerun. The deliverable is not a one-off manual notebook or an ad-hoc command sequence.
- No shortcut was taken unless the owner explicitly requested a one-off, and that one-off is in `work-ledger` with the reason, accepted risk, and required future improvement.
- No invented number, steward, tag, or threshold appears. Every figure has a source, a date, and the command that produced it.

## Output
A data governance report: the assets scanned, Maker and Checker roles, completeness-audit flags, dashboard status, open SLA breaches, open dead-letter queue items, escalations and owners, whether certification or a contract change may proceed, the configuration file path, the callable script or CLI path and how to rerun it, any logged shortcut, known limits, and the next step.

## Legend

- **CI:** continuous integration, automated checks that run when code changes.
- **CLI:** command-line interface, a script a human or an agent can call with explicit arguments.
- **DLQ:** dead-letter queue, a holding place for records that failed a pipeline check.
- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **LLM:** Large Language Model, an automated agent that can call the same script a human can call.
- **Maker-Checker:** a two-role control. The Maker creates or updates the work. The Checker is a different reviewer who verifies it.
- **SLA:** Service Level Agreement, the promised time to keep data fresh and to triage and resolve a failure, and the promised quality thresholds the data must meet.
- **YAML:** a human-readable text format for configuration files.
