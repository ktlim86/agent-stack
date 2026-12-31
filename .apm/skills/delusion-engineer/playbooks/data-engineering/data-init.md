# Playbook: data init

Set up or confirm a data engineering workspace, then prove it can read the real source data. Write or update `env.md` and `README.md` without overwriting existing files, so `playbooks/data-engineering/data-day1.md`, `playbooks/data-engineering/data-day2.md`, and `playbooks/data-governance/data-governance.md` know this department's exact stack and do not guess. Keep `playbooks/software-engineering/init.md` for general software engineering workspaces.

Data init has two sequential gates. Both must pass before any Day 1 development starts. If Gate 1 (pre-environment check) or Gate 2 (pre-flight data profiling check) fails, stop and fix the blocker. Do not start Day 1 pipeline development, and do not start parallel worktrees, until both gates pass.

## Before you start
Read `references/core-standards.md`, `references/engineering-guardrails.md`, `references/env-template.md`, and `references/stacks/data.md`. Work in the cloud sandbox unless the owner explicitly asked to use their local computer. Do not commit or push during data init unless the owner asked for a setup pull request. Do not invent a platform, tool, version, command, row count, or freshness figure. If a tool is missing, mark it missing.

## When to use
- The owner says "data init", "set up a data workspace", or "data engineering workspace".
- `playbooks/data-engineering/data-day1.md`, `playbooks/data-engineering/data-day2.md`, or `playbooks/data-governance/data-governance.md` starts and `env.md` is missing the data pipeline platform, profiling tool, quality and testing tools, contract format, governance catalog, dead-letter queue settings, or the policy runner command. Run data init first, then go back to that playbook.
- `playbooks/data-engineering/data-day1.md` starts and Gate 1 or Gate 2 has not passed.

## Inputs
- Where to start from: a GitHub repository URL, or an empty folder.
- The owner's goal, if it is not already in `README.md`.
- The department's data stack, taken from the repository, `env.md`, or the owner. Do not guess Databricks, Snowflake, Microsoft Fabric, Apache Spark, Hadoop, dbt, or any other tool.
- The real source dataset path and the configured access method, for Gate 2. Do not invent a dataset.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. The main parts are Gate 1, then Gate 2. Then list the small numbered steps, each with one action, one observable check, and what it depends on. Record the plan in the work ledger.

### Gate 1 — Pre-environment check
2. **Check the workspace gate.** Confirm the repository or folder exists. Do not rename, move, overwrite, or delete anything that already exists. Report what was already there. If `playbooks/software-engineering/init.md` has not recorded the baseline workspace settings, record those settings here as well.
3. **Write `env.md` from `references/env-template.md`.** Copy that template when creating `env.md`, including the Data Engineering and Governance Stack section. If `env.md` exists, read it and only fill gaps. Fill every template field from the repository, a real command, or the owner. Mark an unknown field `missing` and a field that does not apply `none`. Do not guess. Record the baseline workspace settings:
   - **Workspace metadata:** repository path or URL, created date, and last verified date.
   - **Language and exact runtime versions**, taken from the repository's settings files or by running the interpreter. Do not guess them.
   - **Environment manager and package or build backend:** the environment manager with its exact activation command, the package or build tool, the lockfile path, and the exact install and build commands.
   - **Testing frameworks, recorded separately:** unit test framework and command; integration test framework and command; end-to-end (E2E) test framework and command for the pipeline or service; and the user interface test runner or `none`.
   - **Strict linter, formatter, and static-analysis rules.** Enable the stricter rule set the project's tools support, including cyclomatic complexity caps, maximum function and file length, strict typing, dead-code and duplicate-code detection, and dependency vulnerability checks. Record which config file holds those rules. Do not disable or suppress a linter rule as a shortcut.
   - **Mechanical engineering guardrails.** Follow `references/engineering-guardrails.md`. Install `scripts/check_engineering_guardrails.py`, or the matching TypeScript, JavaScript, or Go hook. Wire the command into pre-commit and continuous integration. Record the command in `env.md`. Pipeline modules and callable scripts inherit the same test-structure rules: mirrored unit tests, direct imports of the unit under test, and no numbered or generic test files.
   - **Lint and type-check commands**, taken from the repository. If a command is missing, say so. Do not invent one.
   - **Target / runtime platform:** the exact deployment or compute platform.
   - **Installed agentic tools and integrations:** coding agents, Model Context Protocol (MCP) servers, command-line interface agents, or skills and plugins available in the workspace, or `none`.
   - **Continuous integration (CI) workflow status:** whether a workflow file exists, and which checks it runs. If none exists, say so.
   - **Secrets hygiene:** `.gitignore` plus environment variable names only. Never write a secret value. When the parallel build path uses Git worktrees, make sure `.gittrees/` is listed in the project's `.gitignore`. Add that line idempotently if it is missing.
   - **External configuration file path and template**, for example a YAML (a human-readable settings format) or JavaScript Object Notation (JSON) file the Day 1, Day 2, and Governance scripts read.
4. **Record the department stack in the Data Engineering and Governance Stack section of `env.md`.** Follow `references/env-template.md`. Record the exact tools this department uses. Support mixed stacks, for example Databricks plus dbt (data build tool, a Structured Query Language (SQL)-based transformation and data testing framework), Snowflake, Microsoft Fabric, vanilla Apache Spark, or a Hadoop-based platform. Record:
   - **Data pipeline processing platform:** the exact platform and execution tool, compute target, and job invocation command.
   - **Data profiling tool:** the exact tool and command used to profile real datasets and distributions.
   - **Data quality and data testing tools:** the exact tools, versions, and commands.
   - **Data contract format and enforcement tool:** the machine-readable contract format, such as YAML or JSON, the validator command, and how the standard pipeline enforces rules.
   - **Data governance, catalog, and tagging platform:** the catalog used to store and audit classification tags, data steward fields, Service Level Agreement (SLA) metadata, Maker-Checker sign-off (the Maker creates or updates the work, and a different Checker verifies it), and `certified` status.
   - **Policy runner command:** the exact command that runs the department's policy runner against `policies/data-governance.yaml` and `policies/waivers.yaml`, or the paths recorded in `env.md`. If the runner does not exist yet, record `not yet built — run data-governance.md Bootstrap mode`. Do not invent a command.
   - **Dead-letter queue (DLQ) / quarantine storage and alert destination:** the configured table or path pattern and the alert target, as config keys or environment variable names only. Never write hardcoded secrets.
   If a tool is not in the repository and the owner has not named it, mark it missing. Do not invent one.
5. **Record the Execution Adapter in `env.md`.** Record how this host and workspace execute coding, testing, parallel builds, and script runs, so Day 1, Day 2, and Governance stay generic across hosts such as Cursor, Claude Code, GitHub Copilot, OpenCode, Databricks Assistant, or a query and job-centric host such as Databricks Genie. Record:
   - **Host capability level:** what the current host can actually do. Examples: (a) full repository coding plus local or sandbox shell plus Git worktrees; (b) workspace notebooks or jobs, such as Databricks Asset Bundles or Databricks Jobs; (c) query-only or job-trigger-only, which can query data and invoke pre-registered jobs or functions, and cannot write repository code or open pull requests.
   - **Coding path:** how code changes are made. Examples: `delegate-coding-cursor`, native agent edits on a feature branch, workspace notebooks or bundles, or handing off a pull-request specification to a coding-capable agent when the host is read-only or query-only.
   - **Parallel build path:** how independent Feature Map sprints run in parallel. Use Git worktrees plus an agent swarm when the host supports a local filesystem and Git. Otherwise use separate branches, separate notebooks or jobs, or sequential sprint execution if worktrees are unavailable.
   - **Worktree location:** when the parallel build path uses Git worktrees, record `<project root>/.gittrees/<name>`. Use the folder name `.gittrees` exactly. When the host has no local Git, record `none`.
   - **Run and test path:** the exact command-line interface (CLI) command or application programming interface (API, the interface used to trigger jobs programmatically) call used to run tests, contract checks, and the configurable Day 1, Day 2, and Governance scripts.
   Do not invent a capability the host does not have. If a path is unknown, mark it missing.
6. **Write `README.md` if there isn't one.** If it exists, do not overwrite it. It states what the owner expects from this data workspace, in the owner's words.
7. **Run Gate 1 smoke checks.** Run the recorded tool and connectivity smoke checks, the recorded run and test path, and the mechanical engineering guardrail command, in the cloud sandbox unless the owner asked for their local computer. Prove the environment is actually installed, configured, and reachable. Report the real output. If the policy runner is marked `not yet built — run data-governance.md Bootstrap mode`, that mark is allowed and does not fail Gate 1. If any smoke check fails, or a required tool or Execution Adapter path is missing, Gate 1 fails. Stop and fix the blocker. Do not start Gate 2, and do not start Day 1 development.

### Gate 2 — Pre-flight data profiling check
8. **Run Gate 2 only after Gate 1 passes.** Use the recorded data profiling tool against the real source dataset. Do this before Day 1 development or parallel builds begin. Confirm all of the following, with the command, date, and real output recorded:
   - The source dataset is readable with the configured access.
   - Schema and basic row count and freshness are observable.
   - Data classification sensitivity is checked, so restricted or confidential data is never dumped to plain logs and masked fixtures are planned.
   - The profiling tool produces a valid baseline output without errors.
9. **Stop if Gate 2 fails.** If the source is unreadable, schema or row count or freshness cannot be observed, classification is unknown, restricted rows appear in plain logs, or the profiling tool errors, Gate 2 fails. Stop and fix the blocker. Do not start Day 1 pipeline development until both gates pass.
10. **Point to the next step only after both gates pass.** A full first trusted load goes to `playbooks/data-engineering/data-day1.md`. Stage 2 alone goes to `playbooks/data-engineering/data-profile.md`. Full live pipeline operations go to `playbooks/data-engineering/data-day2.md`. A tag or contract audit goes to `playbooks/data-governance/data-governance.md`.

If setup needs code, it follows `references/core-standards.md` (Code standard).

## Skills used
- `delusion-engineer` references: `core-standards.md`, `engineering-guardrails.md`, `env-template.md`, and `references/stacks/data.md`
- `work-ledger`
- `step-by-step`
- `git`, if a setup branch is required
- `delegate-coding-cursor`, only if setup needs code beyond these files
- `write-clean-codes`, only if setup needs code

## Verification gate
- Gate 1 passed: `env.md` follows `references/env-template.md`, including the Data Engineering and Governance Stack section. It records the baseline workspace settings (workspace metadata, language, exact runtime versions, environment manager and activation command, package or build tool, lockfile, install and build commands, unit, integration, and end-to-end test frameworks with their commands, strict linter, formatter and static-analysis rules, the mechanical engineering guardrail command, lint and type-check commands, target platform, installed agentic tools or `none`, CI workflow status, secrets hygiene with environment variable names only, and the external configuration file path and template) and the department stack (pipeline platform, profiling tool, quality and testing tools, contract format and validator, governance catalog, dead-letter queue path pattern and alert destination, and the policy runner command or the explicit mark `not yet built — run data-governance.md Bootstrap mode`). Unknown fields are marked `missing`. Nothing was guessed.
- Gate 1 wired `references/engineering-guardrails.md` into pre-commit and CI. Strict complexity, length, and typing rules are recorded.
- Gate 1 recorded the Execution Adapter: host capability level, coding path, parallel build path, worktree location, and run and test path. The recorded capability matches what the host can actually do. When the host uses Git worktrees, the worktree location is `<project root>/.gittrees/<name>` and `.gittrees/` is listed in the project's `.gitignore`.
- Gate 1 smoke checks ran, and the report shows the real output proving the tools are installed, configured, and reachable. Any missing tool or adapter path is marked clearly. No tool was invented.
- `README.md` states the owner's goal. Existing `env.md` and `README.md` files were not overwritten. No secret value appears.
- Gate 2 ran only after Gate 1 passed. The recorded profiling tool ran against the real source dataset.
- Gate 2 confirmed the source is readable with configured access, schema and basic row count and freshness are observable, classification sensitivity was checked, restricted or confidential rows were not dumped to plain logs, masked fixtures are planned, and the profiling tool produced a valid baseline output without errors. Every figure has a source, a date, and the command that produced it.
- If Gate 1 or Gate 2 failed, the report says so, names the blocker, and Day 1 development did not start.
- Both gates passed before the report points to `playbooks/data-engineering/data-day1.md` for a first trusted load.

## Output
A data setup note: Gate 1 results, Gate 2 results, the workspace path, baseline settings, department stack, policy runner command or the Bootstrap-mode mark, Execution Adapter, worktree location and `.gitignore` status for `.gittrees/` when the host uses Git worktrees, configuration file path, smoke-check and profiling commands with their real results, any missing tools, any blocker, any assumptions, and the next playbook (`playbooks/data-engineering/data-day1.md` for a first trusted load, only after both gates pass).

## Legend

- **API:** application programming interface, the interface used to trigger jobs programmatically.
- **CI:** continuous integration, automated checks that run when code changes.
- **CLI:** command-line interface, a command a human or an agent can run with explicit arguments.
- **E2E:** end-to-end, a check of a full pipeline or caller path on the real artifact.
- **MCP:** Model Context Protocol, a standard way for an agent to call external tools.
- **dbt:** data build tool, a Structured Query Language-based transformation and data testing framework.
- **DLQ:** dead-letter queue, a holding place for records that failed a pipeline check.
- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **Maker-Checker:** a two-role control. The Maker creates or updates the work. The Checker is a different reviewer who verifies it.
- **SLA:** Service Level Agreement, the promised time to keep data fresh and to triage and resolve a failure.
- **SQL:** Structured Query Language, the language used to query a relational database.
- **YAML:** a human-readable text format for configuration files.
