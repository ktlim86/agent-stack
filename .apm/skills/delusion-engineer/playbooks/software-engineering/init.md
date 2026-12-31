# Playbook: init

Set up or confirm an engineering workspace. The workspace records its setup in `env.md` and the owner's goal in `README.md`. Every other playbook reads those two files instead of asking again.

## Before you start
Read `references/core-standards.md`, `references/engineering-guardrails.md`, and `references/env-template.md`. Work in the cloud sandbox unless the owner explicitly asked to use their local computer. Do not commit or push during init unless the owner asked for a setup pull request.

## When to use
- The owner says "init", "set up a workspace", or names a new project folder.
- Any other playbook starts and the workspace is missing `env.md`, `README.md`, pinned runtimes or lockfiles, lint, type-check or test commands, a continuous integration (CI) workflow check, secrets hygiene, the Execution Adapter (the host-specific coding, parallel-build, and run paths), or the mechanical engineering guardrail command. Run init first, then go back to that playbook.
- Data engineering workspaces use `playbooks/data-engineering/data-init.md` instead of this playbook. Keep this playbook for general software engineering.

## Inputs
- Where to start from: a GitHub repository URL, or an empty folder.
- The owner's goal, if it is not already in `README.md`.

## Steps
1. **Check the workspace gate.** Confirm the repository or folder exists. Do not rename, move, overwrite or delete anything that already exists. Report what was already there.
2. **Write `env.md` from `references/env-template.md`.** Copy that template when creating `env.md`. If `env.md` exists, read it and only fill gaps. Fill every template field from the repository, a real command, or the owner. Mark an unknown field `missing` and a field that does not apply `none`. Do not guess. Record:
   - **Workspace metadata:** repository path or URL, created date, and last verified date.
   - **Language and exact runtime versions**, taken from the repository's settings files or by running the interpreter. Do not guess them.
   - **Environment manager and package or build backend:** the environment manager (`conda`, `venv`, `uv`, `poetry`, `pyenv`, `nvm`, Docker / devcontainer, or `none`) with its exact activation command, the package or build tool, the lockfile path, and the exact install and build commands.
   - **Testing frameworks, recorded separately:** unit test framework and command; integration test framework and command; end-to-end (E2E) test framework and command; and, when the repository has a user interface, the user interface (UI) test runner, UI test command, and three-run repeat stability command. If a layer does not exist, write `none`.
   - **Strict linter, formatter and static-analysis rules.** Enable the stricter rule set the project's tools support, including cyclomatic complexity caps, maximum function and file length, strict typing, dead-code and duplicate-code detection, and dependency vulnerability checks. Record which config file holds those rules. If the repository still uses a loose default, tighten it through a configuration file. Do not disable or suppress a linter rule as a shortcut.
   - **Mechanical engineering guardrails.** Follow `references/engineering-guardrails.md`. Install `scripts/check_engineering_guardrails.py` from that file, or the matching TypeScript, JavaScript, or Go hook. Wire the command into pre-commit and CI. Record the command, pre-commit hook status, and CI workflow status in `env.md`.
   - **User interface test runner, when the repository has a user interface.** Follow `playbooks/software-engineering/ui-test.md`. Record whether the repository has a web, mobile, or desktop user interface. If it does, record the runner (Playwright, Cypress, XCUITest, Maestro, Detox, or the desktop runner the project already uses), the user interface test command, the repeat-run command (`--repeat-each=3` in Playwright, or the equivalent), and confirm those tests are a required continuous integration check. If the repository has no user interface, record `none`.
   - **Target / runtime platform:** the exact deployment or compute platform.
   - **Installed agentic tools and integrations:** coding agents, Model Context Protocol (MCP) servers, command-line interface agents, or skills and plugins available in the workspace, or `none`.
   - **CI workflow:** whether a workflow file exists, and which checks it runs. If none exists, say so.
   - **Data Engineering and Governance Stack:** write `not applicable` for a pure software repository.
3. **Record the Execution Adapter in `env.md`.** Record how this host and workspace execute coding, testing, parallel builds, and script runs, so later playbooks stay generic across hosts such as Cursor, Grok Bot, Claude Code, GitHub Copilot, or OpenCode. Record:
   - **Host capability level:** what the current host can actually do. Examples: full repository coding plus local or sandbox shell plus Git worktrees; workspace notebooks or jobs; or query-only and job-trigger-only.
   - **Coding path:** how code changes are made. When the host is Cursor or Grok Bot, the default is `delegate-coding-cursor`. Other examples: native agent edits on a feature branch, or handing off a pull-request specification to a coding-capable agent when the host is read-only.
   - **Parallel build path:** how independent Feature Map sprints run in parallel. Use Git worktrees plus an agent swarm when the host supports a local filesystem and Git. Otherwise use separate branches or sequential sprint execution.
   - **Worktree location:** when the parallel build path uses Git worktrees, record `<project root>/.gittrees/<name>`. Use the folder name `.gittrees` exactly. When the host has no local Git, record `none`.
   - **Run and test path:** the exact command-line interface command used to run tests, lint, type-check, and the engineering guardrail script.
   Do not invent a capability the host does not have. If a path is unknown, mark it missing.
4. **Write `README.md` if there isn't one.** It states what the owner expects from this workspace, in the owner's words. Include the goal, the stack in scope, any limits, and what "done" looks like.
5. **Secrets hygiene and worktree ignore.** If there is no `.gitignore`, add one that excludes environment files, keys and large generated files. When the parallel build path uses Git worktrees, make sure `.gittrees/` is listed in the project's `.gitignore`. Add that line idempotently if it is missing. Never write a key, password or token into any file. Record only the names of environment variables that hold secrets, never the values.
6. **Run the recorded checks once.** Run the install, lint, formatter, static-analysis, type-check, engineering guardrail, and test commands from `env.md` in the cloud sandbox. When the repository has a user interface, also run the recorded user interface test command once. Confirm the strict linter rules are on and that pre-commit and CI call the guardrail command. Report the real output. If a command fails, run `playbooks/software-engineering/debug.md` or report the failure. Do not mark init done on a failing check unless the owner asked only for setup notes. Do not turn a rule off to make the check pass.
7. **Point to the next step.** A new build goes to `spec`. A bug goes to `debug`.

If setup needs code, it follows `references/core-standards.md` (Code standard).

## Skills used
- `delusion-engineer` references: `core-standards.md`, `engineering-guardrails.md`, and `env-template.md`
- `work-ledger`
- `git`, if a setup branch is required
- `delegate-coding-cursor`, when the Execution Adapter coding path names it and setup needs code beyond these files
- `write-clean-codes`, only if setup needs code

## Verification gate
- `env.md` follows `references/env-template.md`. It names workspace metadata, the language, exact runtime versions, environment manager and activation command, package or build tool, lockfile, install and build commands, unit, integration, and end-to-end test frameworks with their commands, lint command, type-check command, engineering guardrail command, target platform, installed agentic tools or `none`, Execution Adapter, secrets hygiene, and CI workflow status. When the repository has a user interface, `env.md` also names the user interface test runner, the user interface test command, and the repeat-run command. When the host uses Git worktrees, `env.md` records the worktree location as `<project root>/.gittrees/<name>`, and `.gittrees/` is listed in the project's `.gitignore`. Unknown fields are marked `missing`. Fields that do not apply are marked `none`. Nothing was guessed.
- Strict linter, formatter and static-analysis rules are enabled and recorded, including complexity caps, length limits, and strict typing. The mechanical guardrail check is wired into pre-commit and CI. No linter rule was disabled or suppressed as a shortcut.
- `README.md` states the owner's goal in the owner's words.
- No secret appears in any file the playbook created.
- Nothing that existed before was overwritten or deleted.
- The recorded check commands were run, and the report shows the real output.
- Code met the Code standard (tests passed before the run).

## Output
A short setup note: the workspace path, the language and version, the environment manager and package or build tool, the lockfile, the unit, integration, and end-to-end test commands, the strict lint and formatter rules, the engineering guardrail command, the target platform, the installed agentic tools, the user interface test runner and commands when the repository has a user interface, the Execution Adapter, the worktree location and `.gitignore` status for `.gittrees/` when the host uses Git worktrees, the check commands and their results, the CI workflow status, the goal from `README.md`, any `missing` or `none` fields, and the next playbook to run.

## Legend

- **CI:** continuous integration, automated checks that run when code changes.
- **E2E:** end-to-end, a check of a full user or caller path on the real artifact.
- **Execution Adapter:** the host-specific coding, parallel-build, and run paths recorded in `env.md`.
- **MCP:** Model Context Protocol, a standard way for an agent to call external tools.
- **UI:** user interface, the screens a person uses.
