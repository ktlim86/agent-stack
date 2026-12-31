# Environment template

Use this file as the canonical template for workspace `env.md`. Both `playbooks/software-engineering/init.md` and `playbooks/data-engineering/data-init.md` copy it, then fill every field from the repository, a real command, or the owner. Later playbooks read `env.md` and do not ask again.

## Fill rules

- Copy the blank template below into `env.md`. If `env.md` already exists, keep every existing value and fill only the missing fields.
- Take every version, path, and command from a settings file, a lockfile, or a command you actually ran. Do not guess.
- If a required field is unknown, write `missing`. If the field does not apply to this repository, write `none`.
- Never write a secret, key, token, password, or personal detail. Record environment variable names only.
- The Data Engineering and Governance Stack section is required for `data-init.md`. For a pure software repository, mark that whole section `not applicable`.

## Blank template

Copy from the next line through the end of the template.

```markdown
# env.md

## Workspace metadata

- Repository path:
- Repository URL:
- Created date:
- Last verified date:

## Language and exact runtime versions

- Primary language:
- Exact runtime version: (example shape only: Python 3.12.x, Node 22.x, Go 1.23.x — record the version you measured)
- Additional runtimes:

## Environment manager and package or build backend

- Environment manager: (`conda`, `venv`, `uv`, `poetry`, `pyenv`, `nvm`, Docker / devcontainer, or `none`)
- Exact activation command:
- Package or build tool: (`setuptools`, `hatch`, `poetry`, `pip`, `npm` / `pnpm`, `maven`, `gradle`, `cargo`, or `none`)
- Lockfile path:
- Exact install command:
- Exact build command:

## Testing frameworks

Record each layer separately. If a layer does not exist, write `none` for the framework and the command.

### Unit tests

- Unit test framework: (`pytest`, `unittest`, `vitest`, `jest`, `go test`, or `none`)
- Exact unit test command:

### Integration tests

- Integration test framework:
- Exact integration test command:

### End-to-end tests

- End-to-end (E2E) test framework: (backend, application programming interface, or pipeline E2E)
- Exact E2E test command:

### User interface tests

- Repository has a web, mobile, or desktop user interface: (`yes` or `no`)
- User interface (UI) test runner: (Playwright, Cypress, XCUITest, Maestro, Detox, the project's desktop runner, or `none`)
- Exact UI test command:
- Three-run repeat stability command: (`--repeat-each=3` in Playwright, or the equivalent)

## Code quality, linting, and mechanical guardrails

- Linter:
- Formatter:
- Static type-checker:
- Linter config file path:
- Formatter config file path:
- Type-checker config file path:
- Strict complexity, length, dead-code, and duplicate-code rules recorded in:
- Mechanical engineering guardrail command: (`python scripts/check_engineering_guardrails.py` or the language equivalent)
- Pre-commit hook status:
- Continuous integration (CI) workflow status:
- CI checks that run:

## Target / runtime platform

- Exact deployment or compute platform: (Databricks, Snowflake, Microsoft Fabric, Amazon Web Services (AWS), Microsoft Azure, Google Cloud Platform (GCP), Kubernetes, Docker, local, iOS / Android, desktop, or `missing`)

## Agentic tools and Execution Adapter

### Installed agentic tools and integrations

- Coding agents:
- Model Context Protocol (MCP) servers:
- Command-line interface (CLI) agents:
- Skills or plugins available in the workspace:
- If none are installed, write `none` on each line above.

### Execution Adapter

- Host capability level:
- Coding path:
- Parallel build path:
- Worktree location: (`<project root>/.gittrees/<name>` when the host uses Git worktrees, or `none` when the host has no local Git)
- Run and test path:

## Secrets hygiene

- `.gitignore` status:
- `.gittrees/` listed in `.gitignore`: (`yes` when the host uses Git worktrees, or `none` when the host has no local Git)
- Secret environment variable names only (never values):

## Data Engineering and Governance Stack

Required for `playbooks/data-engineering/data-init.md`. For a pure software repository, replace this section with `not applicable`.

- Data pipeline processing platform:
- Compute target:
- Job invocation command:
- Data profiling tool and command:
- Data quality and data testing tools, versions, and commands:
- Data contract format:
- Data contract validator command:
- Governance catalog and tagging platform:
- Policy runner command: (or `not yet built — run data-governance.md Bootstrap mode`)
- Dead-letter queue (DLQ) / quarantine storage config key or path pattern:
- Dead-letter queue alert config key:
- External configuration file path:
```

## Legend

- **API:** application programming interface, the contract a program uses to talk to another program.
- **AWS:** Amazon Web Services.
- **CI:** continuous integration, automated checks that run when code changes.
- **CLI:** command-line interface, a command a human or an agent can run with explicit arguments.
- **DLQ:** dead-letter queue, a holding place for records that failed a pipeline check.
- **E2E:** end-to-end, a check of a full user or caller path on the real artifact.
- **Execution Adapter:** the host-specific coding, parallel-build, and run paths recorded in `env.md`.
- **GCP:** Google Cloud Platform.
- **MCP:** Model Context Protocol, a standard way for an agent to call external tools.
- **UI:** user interface, the screens a person uses.
