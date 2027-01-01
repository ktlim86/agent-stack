# agent-stack

`agent-stack` is a shared set of skills, agents, and instructions for coding agents. It works with Cursor, Claude Code, GitHub Copilot, OpenCode, ChatGPT Codex, Gemini, Antigravity, and Grok Bot. Install it with Agent Package Manager, or load it as a plugin; the skills live in `.apm/skills/`.

This repository is the version-controlled master copy. Edit here first, through a [pull request](CONTRIBUTING.md). After a release, sync the changed skills into the Grok Bot skill library from this repository. Do not edit a skill only in the Grok Bot library, or the two copies will drift.

## Skills in v1.21.0

Skills live in `.apm/skills/<name>/`. v1.3.1 removed the retired `quant-idea-pipeline`, `quant-autonomous-research`, `quant-scientific-validator` and `quant-research-pipeline` skills. v1.4.0 updates `quant-mode` to 1.3. v1.5.0 adds the `step-by-step` and `reflect-and-improve` skills and updates `quant-mode` to 1.4. v1.5.1 updates quant-mode's core standards with a high bar: for all algo trading strategies, returns should be at least 1000x, without margin. v1.5.2 updates quant-mode's core standards so explanations and provider or tool behaviour must be verified against official documentation, code, or data, and so work runs in the cloud sandbox unless the owner explicitly asks to use their local computer. v1.6.0 adds `delusion-engineer`. v1.6.1 updates `delusion-engineer` to 1.1 and adds the data init, Day 2 data engineering, and data governance playbooks. v1.6.2 updates `delusion-engineer` to 1.2 with generic Agile templates and playbook folders for software engineering, data engineering, and data governance. v1.6.3 updates `delusion-engineer` to 1.3 with Policy as Code, time-bound waivers, Bootstrap and Operate modes, and UI-to-Git policy authoring. v1.6.4 updates `delusion-engineer` to 1.4 with mechanical engineering guardrails for strict linters, banned suppressions, and mirrored test files. v1.6.5 updates `delusion-engineer` to 1.5 with starter templates for pre-commit, editor settings, and Continuous Integration, and updates `auto-pr-merge` to 1.1. v1.6.6 updates `delusion-engineer` to 1.6 with dedicated refactoring and user interface testing playbooks, plus mechanical guardrails for behavior-preserving refactors and anti-flaky user interface tests. v1.7.0 adds `career-mentor-playbooks`. v1.7.1 updates `delusion-engineer` to 1.7 so Agile Feature Maps, story cards, and build execution use sprint/sprints instead of wave/waves. v1.7.2 updates `delusion-engineer` to 1.8 so TypeScript and JavaScript unit tests mirror `src/` under `tests/` instead of colocating inside `src/`. v1.8.0 updates `auto-pr-merge` to 1.2 with the 7 Good Pull Request criteria, traffic-light merge lanes, a two-layer Maker-Checker, and time-bound security waivers, and updates `delusion-engineer` to 1.9 so story and sprint planning keep each pull request at or under 800 changed production lines. v1.8.1 updates `auto-pr-merge` to 1.3 so Yellow is auto-checked and resolved within the agent and only Red flags out to the human owner, and updates `delusion-engineer` to 1.10 with `references/ready-to-merge.md` and a Day 1 Stage 7 data-quality check. v1.9.0 updates `delusion-engineer` to 1.11, splitting Day 1 and Day 2 into eleven standalone data playbooks and keeping `data-day1` and `data-day2` as thin end-to-end automatic orchestrators. v1.10.0 updates `quant-mode` to 1.7: a test needs a testable hypothesis or statistical anomaly, a known cause is optional, and an idea is dropped only after multi-round investigation. v1.10.1 updates `auto-pr-merge` to 1.4 so having that skill active is standing permission to auto-merge Green pull requests by default, and updates `delusion-engineer` to 1.12 so its playbooks name that version. v1.11.0 updates `auto-pr-merge` to 1.5 so a Green pull request merges even when it touches a workflow, config, security, guardrail, migration, or trading file; updates `delusion-engineer` to 1.13, `delegate-coding-cursor` to 1.1, and `git` to 1.2 so the Checker merges that Green pull request itself. v1.12.0 updates `quant-mode` to 1.8: start small before any full run, match claims to evidence, name what a status or timing claim checked, and reproduce an earlier study from the original code, data and trade list. v1.13.0 updates `auto-pr-merge` to 1.6 so the Checker reviews the full diff, merges when every check that ran is green and at least one check exists, and owns the tag decision after a version-changing merge. The Maker never merges. It also updates `delusion-engineer` to 1.14, `delegate-coding-cursor` to 1.2, `git` to 1.3, and `reflect-and-improve` to 1.1 so those skills follow that rule. v1.14.0 updates `auto-pr-merge` to 1.7 so GitHub creates the version tag and release when a merge to the default branch changes the package version. It also updates `delusion-engineer` to 1.15, `delegate-coding-cursor` to 1.3, `git` to 1.4, and `reflect-and-improve` to 1.2. v1.15.0 updates `delusion-engineer` to 1.16 so engineering playbooks always work from a Feature Map, and Git worktrees live under `.gittrees/` and stay git-ignored. v1.16.0 adds `delusion-wealth-manager`. v1.17.0 updates `auto-pr-merge` to 1.8 so `references/auto-review-rule.md` is the canonical Grok Bot Auto-review Allow rule for merging green pull requests, and so bots know when to use an Auto-review rule versus a playbook. v1.18.0 updates `delusion-wealth-manager` to 1.2 with `optimise-portfolio`, a Drive finance sheet, `market-scan`, and `cpf-update`. v1.19.0 updates `reflect-and-improve` to 2.0 so every agent reflects on its work and on talks with the owner, writes end-of-task ledger notes, and sends weekly proposals to the Gate. It also updates `work-ledger` to 1.1, `quant-mode` to 1.9, `delusion-engineer` to 1.17, and `delusion-wealth-manager` to 1.3 so those skills follow that flow. v1.20.0 updates `reflect-and-improve` to 3.0 so each task is done better than the last: after every task, write `REFLECT NOTE` lessons, and at the start of the next task apply the relevant lessons. Instruction changes stay a weekly by-product. It also updates `work-ledger` to 1.2, `quant-mode` to 1.10, `delusion-engineer` to 1.18, `delusion-wealth-manager` to 1.4, `career-mentor-playbooks` to 1.1, and `lifestyle-mode` to 1.1 so those master skills follow that flow. v1.21.0 updates `delusion-engineer` to 1.19 so the 1000x bar is measured: the agent picks the relevant metrics, captures each one before and after with the same command and input, and shows a `Metric | Goal | Before | After | Ratio | Hit?` table. Use `quant-mode` for quant research. Use `delusion-engineer` for engineering builds across web, mobile, backend, data engineering, and infrastructure. Use `career-mentor-playbooks` for resume, workplan, LinkedIn role-scan, and recruiter-positioning work. Use `delusion-wealth-manager` for Singapore wealth planning.

| Skill | Version | What it is for |
|---|---|---|
| [data-science-work-check](.apm/skills/data-science-work-check/SKILL.md) | 1.0 | Scrutinize a quant data science result before it is reported or approved. |
| [momentum-strategy-architect](.apm/skills/momentum-strategy-architect/SKILL.md) | 1.1 | Design rules for a cross-sectional momentum or value-momentum idea. Load only for that family. |
| [quant-mode](.apm/skills/quant-mode/SKILL.md) | 1.10 | Pick one of eleven quant research playbooks from the request (for example `/chart-replay` or `/research`) and run it to its verification gate. |
| [delusion-engineer](.apm/skills/delusion-engineer/SKILL.md) | 1.19 | Pick one of twenty-five engineering playbooks from the request (for example `/debug`, `/build`, refactor, ui-test, data init, a Day 1 or Day 2 stage, Day 1 or Day 2 end to end, or data governance) and run it to its verification gate. Covers web, mobile, backend, data engineering, and infrastructure. Every engineering build works from a Feature Map. Git worktrees live under `.gittrees/` and stay git-ignored. The Maker runs `references/ready-to-merge.md` before opening a pull request. Story and sprint planning keep each pull request at or under 800 changed production lines. The 1000x bar is measured before and after with the same command and input, and the report shows a `Metric | Goal | Before | After | Ratio | Hit?` table. |
| [write-clean-codes](.apm/skills/write-clean-codes/SKILL.md) | 1.1 | Enforce SOLID/DRY architecture, detailed comments, static linting, and isolated unit/E2E testing. |
| [code-refactor](.apm/skills/code-refactor/SKILL.md) | 1.0 | Move duplicated code into a common package, one extraction per branch, update every caller, and test before committing. |
| [deep-review](.apm/skills/deep-review/SKILL.md) | 1.0 | Critique your own work or someone else's before it is handed off, approved or reported. |
| [simple-english](.apm/skills/simple-english/SKILL.md) | 1.0 | Explain technical work in everyday language a non-technical reader can follow. |
| [work-ledger](.apm/skills/work-ledger/SKILL.md) | 1.2 | Append every step of a task to one ledger file, tagged with a SHA-256 task ID. Also holds `APPLIED NOTES`, `REFLECT NOTE` entries and the weekly `REFLECT-REVIEW SNAPSHOT` line. |
| [git](.apm/skills/git/SKILL.md) | 1.4 | Start each feature on its own branch, save the work there, and open a pull request or merge request instead of checking in to main. When `auto-pr-merge` is active, the Checker reviews the full diff, merges a Green pull request, and confirms the tag and release after a version-changing merge. |
| [auto-pr-merge](.apm/skills/auto-pr-merge/SKILL.md) | 1.8 | The Checker reviews the full diff, then merges when every check that ran is green and at least one check exists. The Maker never merges. A missing CI category is not a stop. After a version-changing merge, GitHub creates the tag and release, and the Checker confirms that result. If Continuous Integration fails, the Checker sends the real cause back to the Maker. Red is the lane that stops for genuine doubt, waiver approval, or a safeguard stop. `references/auto-review-rule.md` holds the canonical Auto-review Allow rule. If Auto-review blocks a merge, the Checker proposes that exact text and waits until it is saved. |
| [hand-off](.apm/skills/hand-off/SKILL.md) | 1.2 | Give an existing task to another agent, keep the same task ID, and record it in the work ledger. |
| [hand-back](.apm/skills/hand-back/SKILL.md) | 1.1 | Return a handed-off task to the agent that sent it, using the same task ID. |
| [delegate-coding-cursor](.apm/skills/delegate-coding-cursor/SKILL.md) | 1.3 | Hand coding work to a Cursor coding agent (cloud or in a local Docker container; the user picks each job) under a set engineering standard, then review the pull request. The coding agent is the Maker. The owning bot is the Checker and owns the merge under `auto-pr-merge`. |
| [aws-cloud](.apm/skills/aws-cloud/SKILL.md) | 1.0 | AWS setup notes for the infrastructure, devops, and SRE agents. |
| [azure-cloud](.apm/skills/azure-cloud/SKILL.md) | 1.0 | Azure setup notes for the infrastructure, devops, and SRE agents. |
| [gcp-cloud](.apm/skills/gcp-cloud/SKILL.md) | 1.0 | Google Cloud setup notes for the infrastructure, devops, and SRE agents. |
| [cloud-security](.apm/skills/cloud-security/SKILL.md) | 1.0 | Cloud security checklist: least privilege, secrets, network, encryption, and logging. |
| [docker](.apm/skills/docker/SKILL.md) | 1.0 | Dockerfile and image practices for the devops agent. |
| [kubernetes](.apm/skills/kubernetes/SKILL.md) | 1.0 | Kubernetes manifest patterns for the devops agent. |
| [github-actions](.apm/skills/github-actions/SKILL.md) | 1.0 | GitHub Actions workflow patterns for the devops agent. |
| [owasp](.apm/skills/owasp/SKILL.md) | 1.0 | OWASP Top 10 (2021) checklist for the security reviewer. |
| [react-frontend](.apm/skills/react-frontend/SKILL.md) | 1.0 | React UI patterns for the frontend agent. |
| [nextjs-frontend](.apm/skills/nextjs-frontend/SKILL.md) | 1.0 | Next.js App Router patterns for the frontend agent. |
| [vue-frontend](.apm/skills/vue-frontend/SKILL.md) | 1.0 | Vue 3 patterns for the frontend agent. |
| [vanilla-frontend](.apm/skills/vanilla-frontend/SKILL.md) | 1.0 | HTML, CSS, and plain JavaScript patterns for the frontend agent. |
| [ios-development](.apm/skills/ios-development/SKILL.md) | 1.0 | Swift and SwiftUI feature work, with UIKit only where SwiftUI cannot do the job. |
| [ios-testing](.apm/skills/ios-testing/SKILL.md) | 1.0 | Unit tests for iOS decision logic, and Appium flows from a config file for critical screens, including a step a person can finish. |
| [step-by-step](.apm/skills/step-by-step/SKILL.md) | 1.0 | Write out the steps of a task one by one so that each step can be checked, with the big picture first. Use a task-based list by default, and show a feature map only when the user asks for one. |
| [reflect-and-improve](.apm/skills/reflect-and-improve/SKILL.md) | 3.0 | After every task, write evidence-backed `REFLECT NOTE` lessons so the next task is better. At the start of a task, apply the relevant lessons. On the weekly check, cluster those notes, replay proposed changes, and send them to the Gate. Instruction changes are a by-product. The reflecting agent never edits instructions and never opens that pull request. |
| [career-mentor-playbooks](.apm/skills/career-mentor-playbooks/SKILL.md) | 1.1 | Resume critique and rewrite, workplan-to-impact, LinkedIn role scan and standout map, and recruiter marketing and positioning. |
| [delusion-wealth-manager](.apm/skills/delusion-wealth-manager/SKILL.md) | 1.4 | Pick one of nineteen Singapore wealth-planning playbooks from the request (for example CPF optimisation, cash-flow tracking, monthly review, market scan, optimise portfolio, or `/plan`) and run it to its verification gate. Trained to the full syllabus of CMFAS, CKA, CAR, CFP, ChFC, CFA, and CAIA. Never claims a licence or certification. |
| [lifestyle-mode](.apm/skills/lifestyle-mode/SKILL.md) | 1.1 | Pick one of ten lifestyle playbooks and run it to its verification gate. |

SHA-256 is a fixed-length fingerprint made from text, used here so every task has a stable ID. OWASP is a published list of common web security failures.

## Agents in v1.1.0

Agents live in `.apm/agents/<name>.agent.md`. APM requires the `.agent.md` ending. Cursor's plugin manifest points at the same folder.

| Agent | What it is for |
|---|---|
| [git-agent](.apm/agents/git-agent.agent.md) | The only agent that runs git. One branch and worktree per piece of work; a human merges. |
| [github-project-sync](.apm/agents/github-project-sync.agent.md) | Syncs local product notes to a GitHub Project. The only agent that runs `gh issue` and `gh project` commands. |
| [story-card-creator](.apm/agents/story-card-creator.agent.md) | Splits a requirements document into story cards. |
| [solution-architect](.apm/agents/solution-architect.agent.md) | Reviews story cards for design risk before implementation starts. |
| [sprint-planner](.apm/agents/sprint-planner.agent.md) | Groups approved stories into a sprint. |
| [lead-software-engineer](.apm/agents/lead-software-engineer.agent.md) | Implements an approved backend or general story. |
| [lead-frontend-engineer](.apm/agents/lead-frontend-engineer.agent.md) | Implements an approved frontend story. |
| [lead-tester](.apm/agents/lead-tester.agent.md) | Writes and runs tests for a story that is in testing. |
| [lead-reviewer](.apm/agents/lead-reviewer.agent.md) | Reviews a story against its acceptance criteria after tests pass. |
| [sprint-reviewer](.apm/agents/sprint-reviewer.agent.md) | Reviews a sprint when every story is done, or when the end date arrives. |
| [sprint-retrospective](.apm/agents/sprint-retrospective.agent.md) | Writes the sprint reflection after the sprint closes. |
| [lead-infrastructure-engineer](.apm/agents/lead-infrastructure-engineer.agent.md) | Writes infrastructure changes and waits for approval before anything is deployed. |
| [lead-devops-engineer](.apm/agents/lead-devops-engineer.agent.md) | Builds, deploys to staging, writes the go-live checklist, and promotes to production after approval. |
| [security-reviewer](.apm/agents/security-reviewer.agent.md) | Reviews code and infrastructure after staging, and waits for approval before production. |
| [release-manager](.apm/agents/release-manager.agent.md) | Updates release notes and version metadata, then stops for review. Does not run git. |
| [sre-agent](.apm/agents/sre-agent.agent.md) | Sets up production monitoring and writes a runbook after an infrastructure sprint. |

## Instructions

The orchestrator instructions live in [`.apm/instructions/agents.instructions.md`](.apm/instructions/agents.instructions.md). `apm install` copies that file into each tool's instruction folder. `apm compile` also merges it into a root file such as `CLAUDE.md`, `AGENTS.md`, or `.github/copilot-instructions.md`. Do not commit a generated root file in this repository. It would become this repository's own instructions.

The Cursor plugin manifest also points `rules` at that folder, so the file is part of a plugin install. `apm install` is what turns `applyTo: "**"` into a Cursor rule under `.cursor/rules/`. A plugin-only install may list the file without that conversion. See the [targets matrix](https://microsoft.github.io/apm/reference/targets-matrix/).

## Not included

- `.claude/` in the source pack is local Claude settings.
- `github-release-tooling` is a set of scripts written for one project (`bt_engine`), with hardcoded paths and package names. It is not a shared skill. Four agents still mention it and stop if it is not installed locally.

## How to use

### 1. Install the command-line tool

APM (Agent Package Manager, Microsoft's tool for installing agent packages) is the command-line tool that copies these skills into each coding tool. You also need git, which APM uses to download packages. The install commands below are from the [APM repository](https://github.com/microsoft/apm#get-started).

macOS or Linux, if you already use Homebrew (a package installer):

```bash
brew install apm
```

No extra Homebrew tap is required. Later, update this install with `brew upgrade apm`.

Linux or macOS without Homebrew:

```bash
curl -sSL https://aka.ms/apm-unix | sh
```

Open a new terminal after this install. If the terminal still cannot find `apm`, use the path command the installer prints.

Windows (PowerShell):

```powershell
irm https://aka.ms/apm-windows | iex
```

Check that the tool runs:

```bash
apm --version
```

Other official options (pip, WinGet, and Scoop) are on the [installation page](https://microsoft.github.io/apm/getting-started/installation/).

### 2. Install this stack at a fixed release

From your project, install release v1.21.0. The `#v1.21.0` at the end selects that release, not a later one. v1.21.0 updates `delusion-engineer` to 1.19.

```bash
apm install ktlim86/agent-stack#v1.21.0 --target copilot,claude,cursor,opencode
```

`--target` names the tools to write files for: GitHub Copilot (`copilot`), Claude Code (`claude`), Cursor (`cursor`), and OpenCode (`opencode`). APM can detect a tool that is already set up: a `.claude/` directory or `CLAUDE.md` for Claude Code, a `.cursor/` directory or `.cursorrules` for Cursor, a `.opencode/` directory for OpenCode, and Copilot files under `.github/` for GitHub Copilot. If it finds no tool, the install stops, so pass `--target` on a new project. The exact signals are in [apm install](https://microsoft.github.io/apm/reference/cli/install/) and the [targets matrix](https://microsoft.github.io/apm/reference/targets-matrix/).

Each skill also has its own `Version:` line inside its `SKILL.md`. Skills are not tagged one by one. You install the repository release.

To take a newer release, run the same command with the new tag, for example `apm install ktlim86/agent-stack#v1.21.0`. `apm outdated` reports when a newer tag exists. `apm update` refreshes packages to the latest matching release and asks before it changes anything. See [Update and refresh](https://microsoft.github.io/apm/consumer/update-and-refresh/).

### Plugin manifests

Each supported agent reads its own plugin manifest. Every manifest points `skills` at `.apm/skills/`, and the repository version in those files is 1.21.0. Agent Package Manager still reads the same folders from `.apm/` and does not need a plugin manifest.

| Agent | Manifest |
|---|---|
| Cross-agent | [`plugin.json`](plugin.json) |
| Claude Code | [`.claude-plugin/plugin.json`](.claude-plugin/plugin.json) and [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) |
| Cursor | [`.cursor-plugin/plugin.json`](.cursor-plugin/plugin.json) and [`.cursor-plugin/marketplace.json`](.cursor-plugin/marketplace.json) |
| ChatGPT Codex | [`.codex-plugin/plugin.json`](.codex-plugin/plugin.json) |
| GitHub Copilot | [`.github/plugin.json`](.github/plugin.json) and [`.github/plugin/plugin.json`](.github/plugin/plugin.json) |
| Gemini and Antigravity | [`gemini-extension.json`](gemini-extension.json) and [`.antigravity/plugin.json`](.antigravity/plugin.json) |
| Grok Bot | [`.grok-plugin/plugin.json`](.grok-plugin/plugin.json) |
| OpenCode and other Agent Skills hosts | Copy or install from `.apm/skills/`. OpenCode also reads the Agent Package Manager install above. |

### Cursor / Grok Bot plugin

Cursor can install this repository as a plugin. The plugin manifest points `skills` at `.apm/skills/`, `agents` at `.apm/agents/`, and `rules` at `.apm/instructions/`. Agent Package Manager reads those same folders from `.apm/` without using the plugin manifest.

In Cursor, open Customize in the sidebar. Import the repository with From GitHub Repository and paste `https://github.com/ktlim86/agent-stack`. That import requires `.cursor-plugin/marketplace.json`, which this repository has. Then install `agent-stack` and choose user scope (an install for you, not for one project). See [Installing skills from a repository](https://cursor.com/docs/skills#installing-skills-from-a-repository) and [Installing plugins](https://cursor.com/docs/plugins#installing-plugins).

A Grok Bot skill that comes from an installed plugin is recorded with source `plugin` ([OpenTelemetry wire reference](https://cursor.com/docs/enterprise/opentelemetry-export/wire)). Grok Bot can also read [`.grok-plugin/plugin.json`](.grok-plugin/plugin.json). A team can import the same URL from Dashboard → Plugins & MCPs → Add Marketplace → Import from Repo ([Add a team marketplace](https://cursor.com/docs/plugins#add-a-team-marketplace)).

### 3. Where the skills go, and how each tool uses them

`apm install` copies each skill folder into the tool's skill folder, and each agent file into the tool's agent folder. Instructions are copied into the tool's instruction folder. `apm compile` merges the same instructions into a root file where that tool reads one. See [apm compile](https://microsoft.github.io/apm/reference/cli/compile/) and the [targets matrix](https://microsoft.github.io/apm/reference/targets-matrix/).

In a project, APM writes the skill file here ([skills guide](https://microsoft.github.io/apm/producer/author-primitives/skills/), [targets matrix](https://microsoft.github.io/apm/reference/targets-matrix/)):

| Tool | Skill file after install | Agent file after install |
|---|---|---|
| GitHub Copilot | `.agents/skills/<name>/SKILL.md` | `.github/agents/<name>.agent.md` |
| Claude Code | `.claude/skills/<name>/SKILL.md` | `.claude/agents/<name>.md` |
| Cursor | `.agents/skills/<name>/SKILL.md` | `.cursor/agents/<name>.md` |
| OpenCode | `.agents/skills/<name>/SKILL.md` | `.opencode/agents/<name>.md` |

`<name>` is the skill or agent name, such as `deep-review` or `git-agent`. The tool reads a skill when a task matches it. A user-wide install (`apm install -g`) uses different folders for some tools. See the [targets matrix](https://microsoft.github.io/apm/reference/targets-matrix/) rather than guessing those paths.

### 4. Manual use, without APM

Copy `.apm/skills/<name>/SKILL.md` into the skill folder in the table above, and keep the `<name>/SKILL.md` layout. For example, deep-review for Cursor or GitHub Copilot goes in `.agents/skills/deep-review/SKILL.md`. For Claude Code it goes in `.claude/skills/deep-review/SKILL.md`. Copy an agent file into that tool's agent folder in the same table.

Or paste the `SKILL.md` text into the chat as instructions.

### 5. Ask for a skill by name

Say the skill name in the request. Example: "use deep-review on this".

| Skill | What to ask it for |
|---|---|
| data-science-work-check | Scrutinize a quant data science result before it is reported or approved. |
| quant-mode | Pick a quant research playbook from the request, such as chart replay, quick test, validate, or run it end to end, and follow it. |
| delusion-engineer | Pick an engineering playbook from the request, such as spec, build, verify, optimize, debug, ship, refactor, ui-test, data init, a Day 1 or Day 2 stage, Day 1 or Day 2 end to end, data governance, or build end to end, and follow it. Covers web, mobile, backend, data engineering, and infrastructure. |
| momentum-strategy-architect | Design or audit a cross-sectional momentum or value-momentum idea. |
| code-refactor | Reorganize duplicated code into a common package, one extraction per branch, and test the callers before committing. |
| deep-review | Critique your own work, or someone else's, before it is handed off, approved, or reported. |
| simple-english | Explain technical work in everyday language a non-technical reader can follow. |
| work-ledger | Append every step of a task to one ledger file, tagged with a SHA-256 task ID. |
| git | Start each feature on its own branch, save the work there, and open a pull request or merge request instead of checking in to main. |
| auto-pr-merge | Review the full diff, merge when every check that ran is green and at least one check exists, and tag after a version-changing merge. Inspect a Red or failed pull request before any merge. |
| hand-off | Give an existing task to another agent, keep the same task ID, and record it in the work ledger. |
| hand-back | Return a handed-off task to the agent that sent it, using the same task ID. |
| delegate-coding-cursor | Hand coding work to a Cursor coding agent (cloud or in a local Docker container; the user picks each job) under a set engineering standard, then review the pull request. |
| aws-cloud | Look up AWS setup notes before writing infrastructure or a deploy. |
| azure-cloud | Look up Azure setup notes before writing infrastructure or a deploy. |
| gcp-cloud | Look up Google Cloud setup notes before writing infrastructure or a deploy. |
| cloud-security | Check least privilege, secrets, network, encryption, and logging. |
| docker | Check Dockerfile and image practices. |
| kubernetes | Check Kubernetes manifest patterns. |
| github-actions | Check GitHub Actions workflow patterns. |
| owasp | Review code against the OWASP Top 10 (2021) checklist. |
| react-frontend | Follow React UI patterns for a frontend story. |
| nextjs-frontend | Follow Next.js App Router patterns for a frontend story. |
| vue-frontend | Follow Vue 3 patterns for a frontend story. |
| vanilla-frontend | Follow HTML, CSS, and plain JavaScript patterns for a frontend story. |
| ios-development | Build or change an iOS screen or feature with Swift and SwiftUI. |
| ios-testing | Unit-test iOS decision logic, and drive a critical screen with Appium from a config file. |
| career-mentor-playbooks | Critique or rewrite a resume, turn a workplan into high-value impact, scan LinkedIn roles for fit and gaps, or draft recruiter positioning and outreach. |
| delusion-wealth-manager | Pick a Singapore wealth-planning playbook from the request, such as CPF optimisation, cash-flow tracking, monthly review, market scan, optimise portfolio, or a full plan, and follow it. |
| git-agent | Run git for one branch and worktree. Do not merge; a human merges. |
| github-project-sync | Sync product notes to a GitHub Project. |
| story-card-creator | Split a requirements document into story cards. |
| solution-architect | Review story cards for design risk before implementation. |
| sprint-planner | Group approved stories into a sprint. |
| lead-software-engineer | Implement an approved backend or general story. |
| lead-frontend-engineer | Implement an approved frontend story. |
| lead-tester | Write and run tests for a story that is in testing. |
| lead-reviewer | Review a story against its acceptance criteria after tests pass. |
| sprint-reviewer | Review a sprint when every story is done, or when the end date arrives. |
| sprint-retrospective | Write the sprint reflection after the sprint closes. |
| lead-infrastructure-engineer | Write infrastructure changes and wait for approval before deploy. |
| lead-devops-engineer | Build, deploy to staging, and promote to production only after approval. |
| security-reviewer | Review code and infrastructure after staging, before production. |
| release-manager | Update release notes and version metadata, then stop for review. |
| sre-agent | Set up production monitoring and write a runbook. |

SHA-256 (a fixed-length fingerprint made from text) gives each task a stable ID. OWASP is a published list of common web security failures.

### 6. Change a skill

Do not push edits straight to `main`. Follow [CONTRIBUTING.md](CONTRIBUTING.md). In short: create a branch, bump each changed skill's `Version:` line and its change log, put the package version and `CHANGELOG.md` in the same pull request, open that pull request, and let the Checker review and merge under `auto-pr-merge`. After a version-changing merge, GitHub creates the tag and release. Then sync the Grok Bot library.
