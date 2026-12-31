# agent-stack

`agent-stack` is a shared set of skills, playbooks, agent roles, and instructions for Grok Bots and coding agents. It works with Cursor, Claude Code, GitHub Copilot, OpenCode, ChatGPT Codex, Gemini, Antigravity, and Grok Bot. Use it when you want those tools to follow the same methods for engineering, research, planning, and review.

This repository is the master copy. Edit here first, through a pull request. After a release, sync changed skills into the Grok Bot skill library from this repository.

Current package version: **1.17.0**.

## Install

Install with Agent Package Manager, Microsoft's command-line tool for agent packages. You also need git.

macOS or Linux with Homebrew:

```bash
brew install apm
```

Linux or macOS without Homebrew:

```bash
curl -sSL https://aka.ms/apm-unix | sh
```

Windows (PowerShell):

```powershell
irm https://aka.ms/apm-windows | iex
```

From your project, install this release:

```bash
apm install ktlim86/agent-stack#v1.17.0 --target copilot,claude,cursor,opencode
```

`--target` names the tools to write files for. Pass it on a new project if Agent Package Manager finds no tool already set up. Other install options are on the [Agent Package Manager installation page](https://microsoft.github.io/apm/getting-started/installation/).

Each skill also has its own `Version:` line in `SKILL.md`. You install the repository release, not one skill at a time.

### Plugin manifests

Each supported agent can also load this repository as a plugin. Every manifest points `skills` at `.apm/skills/`. Agent Package Manager reads the same folders and does not need a plugin manifest.

| Agent | Manifest |
|---|---|
| Cross-agent | [`plugin.json`](plugin.json) |
| Claude Code | [`.claude-plugin/plugin.json`](.claude-plugin/plugin.json) and [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) |
| Cursor | [`.cursor-plugin/plugin.json`](.cursor-plugin/plugin.json) and [`.cursor-plugin/marketplace.json`](.cursor-plugin/marketplace.json) |
| ChatGPT Codex | [`.codex-plugin/plugin.json`](.codex-plugin/plugin.json) |
| GitHub Copilot | [`.github/plugin.json`](.github/plugin.json) and [`.github/plugin/plugin.json`](.github/plugin/plugin.json) |
| Gemini and Antigravity | [`gemini-extension.json`](gemini-extension.json) and [`.antigravity/plugin.json`](.antigravity/plugin.json) |
| Grok Bot | [`.grok-plugin/plugin.json`](.grok-plugin/plugin.json) |

In Cursor, open Customize, import `https://github.com/ktlim86/agent-stack`, then install `agent-stack` at user scope. See [Installing plugins](https://cursor.com/docs/plugins#installing-plugins).

To use a skill without installing, copy `.apm/skills/<name>/SKILL.md` into the tool's skill folder, or paste the skill text into the chat. Ask for a skill by name, for example "use deep-review on this".

## Skills

Skills live in `.apm/skills/<name>/`. Each table lists the skill, its current version, and when to use it.

### Master playbooks

| Skill | Version | When to use it |
|---|---|---|
| [delusion-engineer](.apm/skills/delusion-engineer/SKILL.md) | 1.16 | Pick one engineering playbook for web, mobile, backend, data, or infrastructure work, and run it to its verification gate. |
| [quant-mode](.apm/skills/quant-mode/SKILL.md) | 1.8 | Pick one quantitative research playbook and run it to its verification gate. |
| [delusion-wealth-manager](.apm/skills/delusion-wealth-manager/SKILL.md) | 1.0 | Pick one Singapore wealth-planning playbook and run it to its verification gate. |
| [lifestyle-mode](.apm/skills/lifestyle-mode/SKILL.md) | 1.0.0 | Pick one of ten lifestyle playbooks, such as research, travel, study, or a side project. |
| [career-mentor-playbooks](.apm/skills/career-mentor-playbooks/SKILL.md) | 1.0 | Critique a resume, turn a workplan into impact, scan roles, or draft recruiter positioning. |

### Engineering and delivery

| Skill | Version | When to use it |
|---|---|---|
| [write-clean-codes](.apm/skills/write-clean-codes/SKILL.md) | 1.1 | Enforce clean structure, comments, linting, and unit and end-to-end tests while writing or reviewing code. |
| [code-refactor](.apm/skills/code-refactor/SKILL.md) | 1.0 | Move duplicated code into a shared package, one extraction per branch, then update callers and test. |
| [data-science-work-check](.apm/skills/data-science-work-check/SKILL.md) | 1.0 | Scrutinize a quantitative result before it is reported or approved. |
| [momentum-strategy-architect](.apm/skills/momentum-strategy-architect/SKILL.md) | 1.1 | Design or audit a cross-sectional momentum or value-momentum trading idea. |
| [ios-development](.apm/skills/ios-development/SKILL.md) | 1.0 | Build or change an iOS feature with Swift and SwiftUI. |
| [ios-testing](.apm/skills/ios-testing/SKILL.md) | 1.0 | Unit-test iOS decision logic and drive critical screens with Appium. |

### Git and pull requests

| Skill | Version | When to use it |
|---|---|---|
| [git](.apm/skills/git/SKILL.md) | 1.4 | Start a feature on its own branch, commit there, and open a pull request instead of checking in to main. |
| [delegate-coding-cursor](.apm/skills/delegate-coding-cursor/SKILL.md) | 1.3 | Hand coding work to a Cursor coding agent, then review the pull request. |
| [auto-pr-merge](.apm/skills/auto-pr-merge/SKILL.md) | 1.8 | Let the Checker review the full diff and merge a Green pull request after its gates pass. |

### Cross-agent workflow

| Skill | Version | When to use it |
|---|---|---|
| [work-ledger](.apm/skills/work-ledger/SKILL.md) | 1.0 | Append every step of a task to one ledger file, tagged with a SHA-256 task ID. |
| [hand-off](.apm/skills/hand-off/SKILL.md) | 1.2 | Give an existing task to another agent and keep the same task ID. |
| [hand-back](.apm/skills/hand-back/SKILL.md) | 1.1 | Return a handed-off task to the agent that sent it. |
| [step-by-step](.apm/skills/step-by-step/SKILL.md) | 1.0 | Write a task as checkable steps, with the big picture first. |
| [deep-review](.apm/skills/deep-review/SKILL.md) | 1.0 | Critique work before it is handed off, approved, or reported. |
| [reflect-and-improve](.apm/skills/reflect-and-improve/SKILL.md) | 1.2 | Turn owner corrections into rules and propose them in a pull request. |
| [simple-english](.apm/skills/simple-english/SKILL.md) | 1.0 | Explain technical work in everyday language. |

### Lifestyle supporting skills

| Skill | Version | When to use it |
|---|---|---|
| [opportunity-scanner](.apm/skills/opportunity-scanner/SKILL.md) | 1.0.0 | Scan notes, documents, and public sources for scored opportunities. |
| [gap-checker](.apm/skills/gap-checker/SKILL.md) | 1.0.0 | Compare current tools and habits with a scored opportunity and name the real gap. |
| [feature-discoverer](.apm/skills/feature-discoverer/SKILL.md) | 1.0.0 | Look up official features, tiers, and pricing for a product or service. |
| [cost-normalizer](.apm/skills/cost-normalizer/SKILL.md) | 1.0.0 | Put prices, fees, and hidden costs on one comparable basis. |
| [review-authenticator](.apm/skills/review-authenticator/SKILL.md) | 1.0.0 | Separate genuine user reviews from fake or affiliate-biased ones. |
| [value-recommender](.apm/skills/value-recommender/SKILL.md) | 1.0.0 | Recommend a product or service from features, cost, and genuine reviews. |
| [mvp-prd-writer](.apm/skills/mvp-prd-writer/SKILL.md) | 1.0.0 | Turn an idea into a lean product roadmap and requirements document. |
| [ui-prototyper](.apm/skills/ui-prototyper/SKILL.md) | 1.0.0 | Build a clickable prototype so the end state can be walked through before a full build. |
| [coding-handoff-packager](.apm/skills/coding-handoff-packager/SKILL.md) | 1.0.0 | Pack a validated plan, prototype, and build spec into a handoff bundle. |
| [drama-storyboarder](.apm/skills/drama-storyboarder/SKILL.md) | 1.0.0 | Turn a drama or animation idea into a scene-by-scene storyboard. |
| [ai-video-prompter](.apm/skills/ai-video-prompter/SKILL.md) | 1.0.0 | Turn each storyboard scene into a ready-to-paste video generation prompt. |
| [media-law-checker](.apm/skills/media-law-checker/SKILL.md) | 1.0.0 | Check a script or storyboard against local media, disclosure, copyright, and defamation rules. |

### Reference skills

| Skill | Version | When to use it |
|---|---|---|
| [aws-cloud](.apm/skills/aws-cloud/SKILL.md) | 1.0 | Look up Amazon Web Services setup notes before infrastructure or deploy work. |
| [azure-cloud](.apm/skills/azure-cloud/SKILL.md) | 1.0 | Look up Microsoft Azure setup notes before infrastructure or deploy work. |
| [gcp-cloud](.apm/skills/gcp-cloud/SKILL.md) | 1.0 | Look up Google Cloud setup notes before infrastructure or deploy work. |
| [cloud-security](.apm/skills/cloud-security/SKILL.md) | 1.0 | Check least privilege, secrets, network, encryption, and logging. |
| [docker](.apm/skills/docker/SKILL.md) | 1.0 | Check Dockerfile and image practices. |
| [kubernetes](.apm/skills/kubernetes/SKILL.md) | 1.0 | Check Kubernetes manifest patterns. |
| [github-actions](.apm/skills/github-actions/SKILL.md) | 1.0 | Check GitHub Actions workflow patterns. |
| [owasp](.apm/skills/owasp/SKILL.md) | 1.0 | Review code against the OWASP Top 10 list of common web security failures. |
| [react-frontend](.apm/skills/react-frontend/SKILL.md) | 1.0 | Follow React user-interface patterns. |
| [nextjs-frontend](.apm/skills/nextjs-frontend/SKILL.md) | 1.0 | Follow Next.js App Router patterns. |
| [vue-frontend](.apm/skills/vue-frontend/SKILL.md) | 1.0 | Follow Vue 3 patterns. |
| [vanilla-frontend](.apm/skills/vanilla-frontend/SKILL.md) | 1.0 | Follow HTML, CSS, and plain JavaScript patterns. |

SHA-256 is a fixed-length fingerprint made from text. It gives each task a stable ID. OWASP is a published list of common web security failures. Appium is a tool that drives mobile app screens in tests.

## Agent roles

Agents live in `.apm/agents/<name>.agent.md`. Agent Package Manager requires the `.agent.md` ending. Cursor's plugin manifest points at the same folder.

| Agent | What it is for |
|---|---|
| [git-agent](.apm/agents/git-agent.agent.md) | Run git for one branch and worktree. Open the pull request as the Maker. The Checker merges under `auto-pr-merge`. |
| [github-project-sync](.apm/agents/github-project-sync.agent.md) | Sync local product notes to a GitHub Project. |
| [story-card-creator](.apm/agents/story-card-creator.agent.md) | Split a requirements document into story cards. |
| [solution-architect](.apm/agents/solution-architect.agent.md) | Review story cards for design risk before implementation starts. |
| [sprint-planner](.apm/agents/sprint-planner.agent.md) | Group approved stories into a sprint. |
| [lead-software-engineer](.apm/agents/lead-software-engineer.agent.md) | Implement an approved backend or general story. |
| [lead-frontend-engineer](.apm/agents/lead-frontend-engineer.agent.md) | Implement an approved frontend story. |
| [lead-tester](.apm/agents/lead-tester.agent.md) | Write and run tests for a story that is in testing. |
| [lead-reviewer](.apm/agents/lead-reviewer.agent.md) | Review a story against its acceptance criteria after tests pass. |
| [sprint-reviewer](.apm/agents/sprint-reviewer.agent.md) | Review a sprint when every story is done, or when the end date arrives. |
| [sprint-retrospective](.apm/agents/sprint-retrospective.agent.md) | Write the sprint reflection after the sprint closes. |
| [lead-infrastructure-engineer](.apm/agents/lead-infrastructure-engineer.agent.md) | Write infrastructure changes and wait for approval before anything is deployed. |
| [lead-devops-engineer](.apm/agents/lead-devops-engineer.agent.md) | Build, deploy to staging, write the go-live checklist, and promote to production after approval. |
| [security-reviewer](.apm/agents/security-reviewer.agent.md) | Review code and infrastructure after staging, and wait for approval before production. |
| [release-manager](.apm/agents/release-manager.agent.md) | Update release notes and version metadata, then stop for review. |
| [sre-agent](.apm/agents/sre-agent.agent.md) | Set up production monitoring and write a runbook after an infrastructure sprint. |

Orchestrator instructions live in [`.apm/instructions/agents.instructions.md`](.apm/instructions/agents.instructions.md). Do not commit a generated root instructions file in this repository.

## How the bots work together

Coding work uses a Maker and a Checker. The Maker is the coding agent. It writes the change, opens the pull request, and fixes what review finds. The Maker never merges, never arms auto-merge, and never approves.

The Checker is the owning Grok Bot, a different agent from the Maker. It reads the full diff. If every check that ran is green and at least one check exists, it merges the pull request under [`auto-pr-merge`](.apm/skills/auto-pr-merge/SKILL.md). A missing Continuous Integration category is not a stop.

After a merge that changes the package version, GitHub creates the version tag and release. The Checker confirms that result. A merge that leaves the version alone creates no tag.

Grok Bot Auto-review is a separate safety check on commands. Keep process in the playbook. Use an Auto-review rule only when a card appears for an action the owner already wants automatic. See [`auto-pr-merge/references/rule-vs-playbook.md`](.apm/skills/auto-pr-merge/references/rule-vs-playbook.md).

## Releases

Release notes live in [CHANGELOG.md](CHANGELOG.md). Published tags are on [GitHub Releases](https://github.com/ktlim86/agent-stack/releases).

## Contributing

Follow [CONTRIBUTING.md](CONTRIBUTING.md). In short: create a branch, bump each changed skill's version, put the package version and changelog in the same pull request when the change deserves a release, and let the Checker review and merge.

## Not included

- `.claude/` in the source pack is local Claude settings.
- `github-release-tooling` is a set of scripts written for one project, with hardcoded paths and package names. It is not a shared skill.
