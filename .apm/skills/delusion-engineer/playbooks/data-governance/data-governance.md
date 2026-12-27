# Playbook: data governance

Run the independent Maker-Checker gate and the contract and tag completeness audit. This playbook is separate and cross-cutting. Day 1 Stage 4 and `playbooks/data-engineering/data-certify.md` call it as the Maker-Checker gate. Day 2 Pillar 6 and `playbooks/data-engineering/data-day2.md` call it as the scheduled compliance audit. It can also run on its own. Always strive for **trusted, governed, and high-quality data**. Take no shortcuts unless the owner explicitly requests a one-off, and even then log the shortcut, reason, accepted risk, and required future improvement in `work-ledger`.

Governance rules live as **Policy as Code**: declarative rules in Git, checked by one deterministic policy runner. Temporary exceptions are time-bound waivers in Git. Never disable or suppress a policy rule.

## Before you start
Do not start this playbook until `playbooks/data-engineering/data-init.md` has run for this workspace: `env.md` and `README.md` exist, runtimes and lockfiles are pinned, check commands are known, continuous integration (CI) is checked, secrets hygiene is in place, and `env.md` records the data pipeline platform, profiling tool, quality and testing tools, contract format and validator, governance catalog, dead-letter queue settings, and the policy runner command (or the explicit mark `not yet built — run data-governance.md Bootstrap mode`). If any of that is missing, stop, say so in one line, and run `playbooks/data-engineering/data-init.md` first. Then read `env.md`, `README.md`, `references/core-standards.md`, `references/stacks/data.md`, and `references/data-policy-templates.md`. Use the data tooling and the Execution Adapter recorded in `env.md`: host capability level, coding path, parallel build path, and run and test path. Do not guess a platform, command, or host capability. Follow `step-by-step`: show the big picture first (goal, definition of done, main parts, limits), then list small numbered steps (one action, one observable check, and what it depends on) before executing. Log every stage in `work-ledger`. Work in the cloud sandbox unless the owner explicitly asked to use their local computer. Do not invent a steward name or email. Do not put unrelated personal details in logs.

## When to use
The owner says "data governance", "maker checker", "audit data tags", "governance dashboard", "policy as code", "policy runner", Day 1 Stage 4 is checking a draft contract, `playbooks/data-engineering/data-certify.md` is about to certify an asset, or Day 2 Pillar 6 is running the scheduled compliance audit.

## Inputs
- The data assets in scope: a new asset about to be certified, a contract change about to ship, or every live data asset for a scheduled audit.
- Each asset's machine-readable data contract, tags, and verification evidence.
- The Maker: the engineer or pipeline author who created or updated the contract, tags, and evidence.
- The Checker: an automated contract and tag validator plus an independent reviewer or data steward. The Checker is never the Maker approving their own work.
- Open Service Level Agreement (SLA) breaches and open dead-letter queue (DLQ) items, if any exist.
- Policy files in Git: default `policies/data-governance.yaml`, or Open Policy Agent (OPA, a standard policy engine) Rego files if a department already uses OPA. The path and engine are configured in `env.md`. Never hardcode them.
- Waiver file in Git: default `policies/waivers.yaml`, also configured in `env.md`.
- An external configuration file, for example YAML (a human-readable settings format) or JavaScript Object Notation (JSON), plus optional command-line flag overrides. Do not hardcode source or target locations, environment or profile, contract path, quality thresholds, SLA limits, dead-letter queue paths, alert targets, governance audit rules, policy file paths, waiver file paths, or the catalog adapter.
- Blank templates and filled-in examples in `references/data-policy-templates.md`. Every filled-in block there is example data.

## Policy as Code
Rules are versioned external files in Git. The default file is `policies/data-governance.yaml`. If the department already uses Open Policy Agent (OPA), use Rego and record that choice in `env.md`. Do not hardcode the file path, the engine, or the rules inside the runner.

Each rule carries:
- `policy_id`, for example `GOV-001`
- title
- scope: environments and data classifications the rule applies to
- severity: `hard-block` or `warn`
- a machine-checkable condition
- remediation guidance
- owner or steward role

Baseline starter rules, copied from `references/data-policy-templates.md` and then filled from the owner's real contracts:
- **GOV-001:** mandatory contract and catalog tags `data_classification`, `data_steward_name`, `data_steward_email`, `sla`, and `contract_version`
- **GOV-002:** masking or encryption, plus masked test fixtures, for `Confidential` and `Restricted` data
- **GOV-003:** Maker-Checker separation (`maker != checker`) before `certified` status
- **GOV-004:** a declared retention period for personal data

A `hard-block` violation fails the runner with a non-zero exit code. A `warn` finding is reported and does not by itself fail the run. Never invent a steward, a tag, a retention period, or a threshold.

## Time-bound waivers as code
Never disable or suppress a policy rule. Record a temporary exception in `policies/waivers.yaml` (or the waiver path in `env.md`) with:
- `waiver_id`
- `policy_id`
- affected asset
- reason
- accepted risk
- independent Checker approver (never the Maker)
- mandatory `expires_at` date

The runner treats an unexpired waiver as a recorded exception for that asset and rule. Once `expires_at` has passed, the waiver no longer applies and the runner fails automatically again if the rule is still violated. A missing `expires_at`, a Maker listed as the Checker, or a waiver that names no asset is invalid.

## Execution modes
Pick the mode from `env.md`. Do not assume a policy runner already exists.

### Mode A — Bootstrap / Build mode
Use this mode when `env.md` has no policy runner engine yet, or when Gate 1 marked the runner `not yet built — run data-governance.md Bootstrap mode`.

Stop assuming a runner exists. Build a minimal, deterministic, unit-tested, external-config-driven policy runner script first. Compose `playbooks/software-engineering/spec.md` → `playbooks/software-engineering/build.md`, and use `references/agile-templates.md` when the build has more than one part. The runner must:
- read `--config`, `--policy`, and `--waivers`
- support `--dry-run`
- return exit code `0` on pass and a non-zero exit code on a `hard-block` violation
- emit human-readable output and machine-readable JSON output
- use the platform catalog adapter recorded in `env.md`

Verify the runner with planted-bug tests: a missing mandatory tag, a Maker approving their own work, unmasked `Confidential` or `Restricted` fixtures, missing personal-data retention, and an expired waiver must each fail. Record the runner command in `env.md` only after those tests pass. Then continue in Mode B.

### Mode B — Operate / Enforce mode
Use this mode once the policy runner exists and `env.md` records its command.

Invoke that exact same policy runner at all three enforcement points:
1. Continuous Integration (CI) / pull request checks
2. Day 1 pre-certification Maker-Checker gate
3. Day 2 scheduled live catalog audit feeding the governance dashboard

The Day 2 audit reports flags on the dashboard. It never auto-flips `certified` to `degraded`. An SLA breach or a governance flag alerts the steward and the engineering owner. Certification status changes only through the Maker-Checker gate.

## UI-to-Git Policy Authoring
Non-technical stewards and policy owners author rules through a thin User Interface (UI). Git stays the only source of truth. The UI does not keep a second copy of the rules.

The UI provides:
- a plain-English form or rule builder with safe rule templates
- optional Large Language Model (LLM) translation of a plain-English sentence into structured form fields, which the user must verify before anything is saved
- an instant `--dry-run` impact preview, for example "passes on X assets, flags Y assets today"
- auto-generated, validated YAML committed to a branch and pull request behind the scenes
- Maker-Checker approval in the UI: the Checker reviews the plain-English diff and the dry-run impact, then clicks Approve and Publish to merge

Build the UI and the backend application programming interface (API) through `playbooks/software-engineering/spec.md` → `playbooks/software-engineering/build.md` → `playbooks/software-engineering/verify.md` → `playbooks/software-engineering/ship.md`. Those playbooks wrap the deterministic policy runner. The UI calls the runner. It does not reimplement the rules.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Then list the small numbered steps, each with one action, one observable check, and what it depends on. The main parts are Policy as Code, the execution mode, the three coverage areas below, and the callable runner. Record the plan in the work ledger.
2. **Choose the execution mode.** Read `env.md`. If the policy runner command is missing or marked `not yet built — run data-governance.md Bootstrap mode`, run Mode A. Otherwise run Mode B.
3. **Load Policy as Code and waivers.** Read the policy file and waiver file paths from `env.md`. Confirm each rule has `policy_id`, title, scope, severity, machine-checkable condition, remediation guidance, and owner or steward role. Confirm each waiver has `waiver_id`, `policy_id`, affected asset, reason, accepted risk, independent Checker approver, and `expires_at`. Do not disable or suppress a rule.
4. **Independent Maker-Checker process.** The Maker creates or updates the data contract, tags, and verification evidence. The Checker verifies that every mandatory contract setting and tag is present, valid, and tested before an asset is certified or a contract change ships. The Maker must not approve their own work. If the only available reviewer is the Maker, stop and ask the owner to name an independent Checker or data steward. Mode B runs the policy runner as the automated Checker for this gate.
5. **Mandatory contract and asset completeness audit.** Scan new and existing data assets with the policy runner and flag any missing or invalid settings: **data classification tag**, **data steward name and email**, **Service Level Agreement (SLA)** (runtime and freshness, and quality thresholds), **data quality checks**, **per-rule fail-point actions** (`hard-fail` versus `quarantine` or dead-letter queue), **contract version**, **certification status**, masking and fixtures for `Confidential` or `Restricted` data, Maker-Checker separation, and retention for personal data. Record each flag with the asset name, the `policy_id`, the missing or invalid setting, and the evidence. Do not invent a steward, a tag, or a threshold.
6. **Governance dashboard and escalation.** Feed a clear governance dashboard that displays compliant versus flagged assets, the exact missing tags or contract settings, open SLA breaches, open dead-letter queue items, active waivers and their `expires_at` dates, and the responsible data stewards. Route flagged items to the data steward and the engineering owner for remediation within the SLA, and log them in `work-ledger`. Do not auto-flip `certified` to `degraded`.
7. **Callable, configurable script deliverable (human or agent).** The ultimate output of Governance work must be a deterministic, reusable script or command-line interface (CLI) that **either a human or a Large Language Model (LLM) agent** can call directly. Never leave a one-off manual notebook or an ad-hoc command sequence as the deliverable. Write or invoke the script through the coding path and run and test path recorded in `env.md`. When the host supports repository coding, `delegate-coding-cursor` is the default. If the host is query-only or workspace-job-based, such as Databricks Genie, run the pre-deployed configurable job or script, or hand off the code change per `env.md`, rather than failing. The script must be **configurable** through an external configuration file (for example YAML or JSON), with optional command-line flag overrides, rather than hardcoded values. Configurable settings include source and target locations, environment or profile, data contract path, quality thresholds, SLA limits, dead-letter queue paths, alert targets, governance audit rules, policy file path, waiver file path, and catalog adapter. The runner accepts `--config`, `--policy`, `--waivers`, and `--dry-run`. Each script must return clear deterministic exit codes (`0` on pass, non-zero on a `hard-block` violation), emit both human-readable and machine-readable output (such as JSON) so a human or an automated loop can parse results, alerts, dead-letter counts, SLA checks, and governance flags cleanly, and be idempotent and safe to rerun. Follow the JSON output contract in `references/data-policy-templates.md`.
8. **Carry out the numbered steps in order.** Mark a step done only when its check passes. If a step is wrong or missing, update the written steps before continuing. If the owner requested a one-off shortcut, log it in `work-ledger` before going on.

## Skills used
- `delusion-engineer` references: `core-standards.md`, `references/stacks/data.md`, and `references/data-policy-templates.md`
- `delusion-engineer` playbooks: `playbooks/software-engineering/spec.md`, `playbooks/software-engineering/build.md`, `playbooks/software-engineering/verify.md`, and `playbooks/software-engineering/ship.md` when Bootstrap mode must build the runner, or when a UI and backend API wrap that runner
- `references/agile-templates.md` when the runner or UI build has more than one part
- `work-ledger`
- `step-by-step`
- `delegate-coding-cursor`, when the Execution Adapter coding path names it
- `hand-off` and `hand-back`, when a query-only host must hand a code change to a coding-capable agent
- `write-clean-codes`
- `deep-review`

## Verification gate
- The `step-by-step` big picture and numbered checkable step list were written before execution, and each step's check was recorded.
- The execution mode was chosen from `env.md`. Mode A ran when no policy runner existed. Mode B ran only after `env.md` recorded the runner command.
- Policy rules lived in versioned Git files. The path and engine came from `env.md`. Each rule had `policy_id`, title, scope, severity, machine-checkable condition, remediation guidance, and owner or steward role.
- The baseline starter rules covered mandatory tags, masking and fixtures for `Confidential` or `Restricted` data, Maker-Checker separation before `certified`, and retention for personal data.
- No policy rule was disabled or suppressed. Temporary exceptions were recorded in the waiver file with `waiver_id`, `policy_id`, affected asset, reason, accepted risk, independent Checker approver, and `expires_at`. An expired waiver no longer passed the runner.
- Mode A built a minimal, deterministic, unit-tested, external-config-driven runner with `--config`, `--policy`, `--waivers`, `--dry-run`, exit codes, human-readable and JSON output, and the catalog adapter from `env.md`. Planted-bug tests passed. The runner command was then recorded in `env.md`.
- Mode B invoked the same runner at CI / pull request checks, the Day 1 pre-certification Maker-Checker gate, and the Day 2 scheduled live catalog audit. The Day 2 audit did not auto-flip `certified` to `degraded`.
- The Maker produced or updated the contract, tags, and verification evidence. The Checker was an automated validator plus an independent reviewer or data steward, and was not the Maker.
- Every in-scope asset was scanned for data classification tag, data steward name and email, SLA (runtime and freshness, and quality thresholds), data quality checks, per-rule fail-point actions (`hard-fail` versus `quarantine` or dead-letter queue), contract version, and certification status. Missing or invalid settings are listed with evidence.
- The governance dashboard shows compliant versus flagged assets, exact missing tags or contract settings, open SLA breaches, open dead-letter queue items, active waivers, and responsible data stewards.
- Flagged items were routed to the data steward and engineering owner for remediation within the SLA, and logged in `work-ledger`.
- An asset was not certified, and a contract change was not treated as shipped, unless the Maker-Checker gate passed.
- If a UI was built, Git remained the only source of truth. The Checker reviewed the plain-English diff and the `--dry-run` impact before Approve and Publish. The UI and API were built through spec, build, verify, and ship, wrapping the same runner.
- A deterministic, reusable script or CLI exists that either a human or an LLM agent can call directly. It reads an external configuration file, accepts optional flag overrides, and does not hardcode source and target locations, environment or profile, contract path, quality thresholds, SLA limits, dead-letter queue paths, alert targets, governance audit rules, policy paths, waiver paths, or the catalog adapter. The script returns `0` on pass and a non-zero exit code on a `hard-block` violation, emits both human-readable and machine-readable output (such as JSON), and is idempotent and safe to rerun. The deliverable is not a one-off manual notebook or an ad-hoc command sequence.
- No shortcut was taken unless the owner explicitly requested a one-off, and that one-off is in `work-ledger` with the reason, accepted risk, and required future improvement.
- No invented number, steward, tag, or threshold appears. Every figure has a source, a date, and the command that produced it.

## Output
A data governance report: the execution mode, the policy file and waiver file paths, the assets scanned, Maker and Checker roles, completeness-audit flags with `policy_id`, active and expired waivers, dashboard status, open SLA breaches, open dead-letter queue items, escalations and owners, whether certification or a contract change may proceed, the configuration file path, the callable script or CLI path and how to rerun it, any logged shortcut, known limits, and the next step.

## Legend

- **API:** application programming interface, the contract a program uses to talk to another program.
- **CI:** continuous integration, automated checks that run when code changes.
- **CLI:** command-line interface, a script a human or an agent can call with explicit arguments.
- **DLQ:** dead-letter queue, a holding place for records that failed a pipeline check.
- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **LLM:** Large Language Model, an automated agent that can call the same script a human can call.
- **Maker-Checker:** a two-role control. The Maker creates or updates the work. The Checker is a different reviewer who verifies it.
- **OPA:** Open Policy Agent, a standard policy engine. Use it only when `env.md` records that the department already uses it.
- **Rego:** the policy language used by Open Policy Agent.
- **SLA:** Service Level Agreement, the promised time to keep data fresh and to triage and resolve a failure, and the promised quality thresholds the data must meet.
- **UI:** User Interface, the screens a person uses. Here it is a thin authoring screen over Git, not a second source of truth.
- **YAML:** a human-readable text format for configuration files.
