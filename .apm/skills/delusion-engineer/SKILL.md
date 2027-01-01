---
name: delusion-engineer
description: >-
  Use when a software engineer gets a build request or a named mode: init,
  spec, build, verify, optimize, debug, ship, refactor, ui-test, data init,
  data profile, data contract, data spec, data build, data verify, data certify,
  data monitor, data dlq replay, data drift repair, data contract evolve,
  data optimize, data day 1, data day 2, data governance, auto end to end.
  Covers web, mobile, backend, data engineering, and infrastructure. Picks one
  playbook, loads the skills it names, and runs it to its verification gate.
  For "/build" or "build end to end", use the auto-end-to-end playbook.
---

# delusion-engineer

Version: 1.18 (2027-01-01)

One skill, twenty-five playbooks. The playbook holds the method. The skills it names hold the detail. The bot's own prompt only says who it is, the hard rules, and which playbook to load.

Playbooks live in four folders: `playbooks/software-engineering/` for general software work, `playbooks/data-engineering/` for data init, the Day 1 and Day 2 stage playbooks, and the thin Day 1 and Day 2 end-to-end orchestrators, `playbooks/data-governance/` for the Maker-Checker gate, and `playbooks/shared/` for playbooks used by both software engineering and data engineering.

## How to run

0. **Init comes first, always.** No playbook starts until init has run for this workspace: `env.md` and `README.md` exist, runtimes and lockfiles are pinned, lint, type-check and test commands are known, a continuous integration (CI) workflow is checked, secrets hygiene is in place, the Execution Adapter (the host-specific coding, parallel-build, and run paths) is recorded, and the mechanical engineering guardrails from `references/engineering-guardrails.md` are wired into pre-commit and CI. For general software engineering, use `playbooks/software-engineering/init.md`. For data engineering, use `playbooks/data-engineering/data-init.md`. Gate 1 records the data pipeline platform, profiling tool, quality and testing tools, contract format, governance catalog, dead-letter queue settings, and the policy runner command (or `not yet built — run data-governance.md Bootstrap mode`), then runs smoke checks. Gate 2 profiles the real source dataset. Day 1 development does not start until both gates pass. If any of that is missing, stop and run the matching init playbook first, even when the owner named another playbook. Otherwise read `env.md` for the language, versions and commands, and `README.md` for the owner's goal. Do not ask for them again.
1. **Read the standards.** Open `references/core-standards.md` first. Every playbook follows it. Then open `references/engineering-guardrails.md` for the mechanical linter, suppression, and test-structure gates. Before writing code or opening a pull request, also read the `auto-pr-merge` 1.7 Checker rules and `references/ready-to-merge.md`: each pull request stays at or under 800 changed production lines, excluding tests, lockfiles including `uv.lock`, generated files, and docs. The Checker reads the full diff, merges when every check that ran is green and at least one check exists, covers a missing CI category where it can, confirms the tag and release after a version-changing merge, and flags the owner only for a security waiver, an unfixable failure or conflict, genuine doubt, or a safeguard stop.
2. **Learn.** Before the task, run `reflect-and-improve` learn mode: read the agent's recent `REFLECT NOTE` entries and keep-doing items for similar work, apply them, and state in the ledger which notes were applied.
3. **Pick one playbook** (see below). Say which one you chose, in one line, at the top of your reply.
4. **Open the playbook** in `playbooks/software-engineering/`, `playbooks/data-engineering/`, `playbooks/data-governance/`, or `playbooks/shared/`. Load every skill it lists under "Skills used". Load the matching stack reference from `references/stacks/` when the work is web, mobile, backend, data engineering or infrastructure. Every engineering build works from a Feature Map: write or read `prd_XXXX.md`, `story_YYYY.md`, and `feature-map.yaml` from `references/agile-templates.md`, including a one-story map for a single-part slice. When the host uses Git worktrees, they live at `<project root>/.gittrees/<name>`, `.gittrees/` is listed in the project's `.gitignore`, and each worktree is tied to a Feature Map story or sprint id.
5. **Plan multi-step work before executing.** A multi-step engineering task uses `step-by-step` before execution, alongside `work-ledger` and `reflect-and-improve`. Show the big picture first (goal, definition of done, main parts, limits), then list small numbered steps (one action, one observable check, and what it depends on).
6. **Follow its steps in order.** Log each step in your work ledger.
7. **Pass its verification gate** before you report. If the gate fails, say so and say what is missing. Do not report a pass.
8. **Quality loop.** Before every report, run `reflect-and-improve` quality-loop mode: check the work against the active playbook's verification gate, the owner's stated bar and standing preferences, and a short self-critique (is it correct, complete, verified on the real artifact, plain, the shortest version that does the job, would the owner have to correct or chase anything). Run `deep-review` and the playbook's own verification gate as part of this loop when the playbook already names them. Fix what fails and check again. Cap it at 3 rounds, then report honestly what still falls short. Never lower the bar or soften a check to pass. Never fabricate evidence. Log each round in the ledger.
9. **Report** in the playbook's output format. End with a legend of every abbreviation.
10. **Reflect.** After the report, run `reflect-and-improve` in end-of-task mode. On the weekly check, run weekly mode. Do not draft instruction changes or open a reflection pull request at the end of a task.

## How to pick a playbook

1. **A named playbook wins.** The request says a name, such as "write the spec", "optimize this", or a slash form such as `/debug`. Use that one.
2. **Otherwise pick the closest one** from the table. State which one you used and why, in one line. Do not ask the owner to choose.
3. **Two fit?** Use the earlier one in the recommended order. When it ends, say what the next playbook would be.
4. **Nothing fits?** Ask once, in one message, with your best guess of what was meant.

| The owner says something like | Playbook |
|---|---|
| "init", "set up a workspace", "new project folder" | `playbooks/software-engineering/init.md` |
| "data init", "set up a data workspace", "data engineering workspace" | `playbooks/data-engineering/data-init.md` |
| "write the spec", "lock the design", "architecture first" | `playbooks/software-engineering/spec.md` |
| "build this", "implement the slice", "write the code" | `playbooks/software-engineering/build.md` |
| "verify it", "run the full checks", "is it done" | `playbooks/software-engineering/verify.md` |
| "make it faster", "hit the performance target", "1000x" | `playbooks/software-engineering/optimize.md` |
| "it failed", "debug this", "it behaves unexpectedly" | `playbooks/software-engineering/debug.md` |
| "ship it", "open the pull request", "ready for release" | `playbooks/software-engineering/ship.md` |
| "refactor this", "clean up the structure", "extract the duplicate", "split this module", "refactor this pipeline" | `playbooks/shared/refactor.md` (shared by software engineering and data engineering) |
| "test the UI", "run the browser tests", "check the screens", "UI tests" | `playbooks/software-engineering/ui-test.md` |
| "data profile", "profile the source", "source discovery" | `playbooks/data-engineering/data-profile.md` |
| "data contract", "write the SLA", "contract and SLA" | `playbooks/data-engineering/data-contract.md` |
| "data spec", "pipeline specification", "data architecture", "Feature Map" | `playbooks/data-engineering/data-spec.md` |
| "data build", "build the pipeline", "incremental load" | `playbooks/data-engineering/data-build.md` |
| "data verify", "data quality check", "reconcile the load", "backfill" | `playbooks/data-engineering/data-verify.md` |
| "data certify", "production certification", "tag certified" | `playbooks/data-engineering/data-certify.md` |
| "data monitor", "freshness check", "SLA monitoring" | `playbooks/data-engineering/data-monitor.md` |
| "dead letter queue", "DLQ replay", "quarantine triage" | `playbooks/data-engineering/data-dlq-replay.md` |
| "schema drift", "broken pipeline", "drift repair" | `playbooks/data-engineering/data-drift-repair.md` |
| "contract evolution", "breaking change", "migrate the contract" | `playbooks/data-engineering/data-contract-evolve.md` |
| "data optimize", "cost drift", "partitioning", "pipeline performance" | `playbooks/data-engineering/data-optimize.md` |
| "day 1 data", "build a data pipeline", "ingest dataset", "data day 1 end to end" | `playbooks/data-engineering/data-day1.md` (end-to-end automatic run only) |
| "day 2 data", "operate data pipeline", "data day 2 end to end" | `playbooks/data-engineering/data-day2.md` (end-to-end automatic run only) |
| "data governance", "maker checker", "audit data tags", "governance dashboard" | `playbooks/data-governance/data-governance.md` |
| `/build`, "build end to end", "run it end to end" | `playbooks/software-engineering/auto-end-to-end.md` |
| "reflect", "what should we change in the instructions", "improve your rules", "weekly check" | the `reflect-and-improve` skill |

## Recommended order for a new build

init (once per workspace) → spec → build → verify → optimize → ship

- `debug` runs whenever something fails or behaves unexpectedly, at any point in the order.
- `optimize` runs when performance targets or bottlenecks exist. Skip it only when the owner says so, and say that it was skipped.
- `refactor` runs when the owner asks to restructure code, or when `build`, `data-day1`, or `data-day2` finds structural cleanup. The same `playbooks/shared/refactor.md` playbook covers application code, data pipelines, transformation scripts, and callable scripts. It is its own pull request. Never mix a refactor with a feature, behavior, Data Contract, or business-logic change.
- `ui-test` runs during `verify` when the repository has a user interface, and on its own when the owner asks to test screens.
- `data-init` runs once per data engineering workspace, before Day 1, Day 2, or Governance. Keep `init` for general software engineering. Load `references/stacks/data.md` with `data-init`.
- A named Day 1 stage or Day 2 pillar runs that standalone playbook. Run `playbooks/data-engineering/data-init.md` first. Load `references/stacks/data.md` with it.
- `data-day1` runs only for a full end-to-end automatic Day 1 load. It calls Stage 1 `data-init`, Stage 2 `data-profile`, Stage 3 `data-contract`, Stage 4 `data-governance`, Stage 5 `data-spec`, Stage 6 `data-build`, Stage 7 `data-verify` (including the pass/fail Data-Quality Check), and Stage 8 `data-certify`. Load `references/stacks/data.md` with it.
- `data-day2` runs only for a full end-to-end automatic Day 2 operations loop. It calls Pillar 1 `data-monitor`, Pillar 2 `data-dlq-replay`, Pillar 3 `data-drift-repair`, Pillar 4 `data-contract-evolve`, Pillar 5 `data-optimize`, and Pillar 6 `data-governance`. Load `references/stacks/data.md` with it.
- `data-governance` runs as the Maker-Checker gate, as the scheduled compliance audit, or on its own when the owner asks to audit tags, contracts, or the governance dashboard. Run `playbooks/data-engineering/data-init.md` first. Load `references/stacks/data.md` with it.
- The `reflect-and-improve` skill runs in learn mode before the task, in quality-loop mode before every report, in end-of-task mode after the report, and in weekly mode on the weekly check.
- Skipping a step is allowed when the owner asks. Say which step was skipped.

## Stack reference routing

Pick the stack from `env.md` and the request. Load the matching file. Do not copy that file's content into a playbook.

| The work is | Load |
|---|---|
| A browser user interface, including Next.js, React, Vue or plain HTML | `references/stacks/web.md` |
| An iOS, Android or cross-platform mobile app | `references/stacks/mobile.md` |
| An application programming interface (API), database, worker or service | `references/stacks/backend.md` |
| A data pipeline, warehouse, lake, extract-transform-load job, or analytical query path | `references/stacks/data.md` |
| Containers, clusters, cloud accounts, pipelines or deploy | `references/stacks/infra.md` |

If more than one stack applies, load every matching file and say which ones you used.

## End-to-end runs

When the owner says `/build` or "build end to end", use `playbooks/software-engineering/auto-end-to-end.md`. It checks the init gate, then runs the other playbooks in order, and stops with one report to the owner after a Green pull request is merged, or when a Red pull request must wait for the owner. Run `reflect-and-improve` in learn mode before the run, in quality-loop mode before that report, and in end-of-task mode after that report.

When the owner says "day 1 data" or "data day 1 end to end", use `playbooks/data-engineering/data-day1.md`. When the owner says "day 2 data" or "data day 2 end to end", use `playbooks/data-engineering/data-day2.md`. Those two files are end-to-end automatic orchestrators only. A single stage or pillar uses the matching standalone playbook.

## Verification gate
- Learn mode ran before the task, and the ledger names the notes that were applied, or records that none applied.
- The active playbook's verification gate passed, or the report says what is missing.
- The quality loop ran before every report. Each round checked the playbook verification gate, the owner's stated bar and standing preferences, and the short self-critique. `deep-review` and the playbook's own verification gate ran as part of that loop when the playbook already named them. Each round is in the ledger. After 3 rounds, any remaining shortfall was reported honestly. The bar was not lowered. No evidence was fabricated.
- End-of-task mode ran after the report.
- Weekly mode ran on the weekly check.

## References

- `references/core-standards.md`: the rules every playbook follows.
- `references/env-template.md`: the canonical `env.md` template used by `init` and `data-init`. Unknown fields are marked `missing` or `none`.
- `references/engineering-guardrails.md`: mechanical linter, static-analysis, suppression, test-structure, user interface anti-flakiness, and refactoring gates, the copy-pasteable continuous integration guardrail script, starter templates for fast pre-commit, shared editor settings, and GitHub Continuous Integration with branch protection and `CODEOWNERS`, and the `auto-pr-merge` 1.7 Checker expectations: 7 Good Pull Request criteria, traffic-light lanes, and the 800-line production diff cap. A Green pull request merges even when it touches a previously protected path.
- `references/ready-to-merge.md`: the single Maker-to-Checker merge contract the Maker runs before opening any pull request.
- `playbooks/shared/refactor.md`: the shared behavior-preserving refactor playbook for software engineering and data engineering. Characterization tests come first. Data pipeline refactors also require shadow-run output parity and Data Contract preservation.
- `playbooks/software-engineering/ui-test.md`: real-artifact user interface testing for web, mobile, and desktop, with anti-flakiness, runtime-error, viewport, and accessibility gates.
- `references/playbook-index.md`: one line per playbook and stack reference, plus the skill map of playbook dependencies and the skills each playbook uses.
- `references/agile-templates.md`: Product Requirements Document, story card, and Feature Map templates for any `delusion-engineer` project, using `prd_XXXX.md` and `story_YYYY.md` running numbers. Every engineering build writes a Feature Map. Data projects fill the optional data fields. The map records `worktree` as `.gittrees/<name>` when the host uses Git worktrees.
- `references/data-policy-templates.md`: blank templates and example data for Policy as Code rules, time-bound waivers, and the policy runner JavaScript Object Notation (JSON) output contract.
- `references/stacks/web.md`, `references/stacks/mobile.md`, `references/stacks/backend.md`, `references/stacks/data.md`, `references/stacks/infra.md`: domain adapters that wire in existing skills.

## Change log

- 1.18 (2027-01-01): `reflect-and-improve` is mandatory at three points: learn mode before the task, the quality loop before every report, and end-of-task mode after the report. `deep-review` and the playbook verification gate run as part of the quality loop.
- 1.17 (2026-12-31): End-of-task reflection writes ledger notes only. Weekly reflection sends proposals to the Gate. The agent does not open a reflection pull request after each task.
- 1.16 (2026-12-31): Engineering playbooks always work from a Feature Map. Init records Git worktrees at `<project root>/.gittrees/<name>` and adds `.gittrees/` to the project's `.gitignore`. Build creates every worktree under `.gittrees/`, ties it to a Feature Map story or sprint id, refuses to create a worktree until `.gittrees/` is ignored, and removes the worktree after its branch is merged. Hosts without local Git still use separate branches or sequential sprints. Ready-to-merge and the guardrail script fail a pull request that would commit anything under `.gittrees/`.
- 1.15 (2026-12-29): Point Checker rules, playbooks, and `references/ready-to-merge.md` at `auto-pr-merge` 1.7. After a version-changing merge, GitHub creates the tag and release, and the Checker confirms that result.
- 1.14 (2026-12-29): Point Checker rules, playbooks, and `references/ready-to-merge.md` at `auto-pr-merge` 1.6. The Checker reads the full diff, merges when every check that ran is green and at least one check exists, covers a missing CI category where it can, and owns the tag decision after a version-changing merge. The Maker never merges. A missing category is not Red. Zero checks is still a stop.
- 1.13 (2026-12-28): Point Checker rules, playbooks, and `references/ready-to-merge.md` at `auto-pr-merge` 1.5. A Green pull request merges even when it touches a workflow, `CODEOWNERS`, config, security, guardrail, migration, or trading file. Database migrations are no longer Red solely because that path changed. If Continuous Integration fails, the owning agent fixes the real cause when capable, waits for Green, and merges. Red remains the lane for genuine doubt, waiver approval, or a safeguard stop. After owner guidance and Green Continuous Integration, the owning agent merges itself.
- 1.12 (2026-12-28): Point Checker rules, playbooks, and `references/ready-to-merge.md` at `auto-pr-merge` 1.4. Having that skill active is standing permission to auto-merge Green pull requests by default. Ship no longer waits for a separate owner merge ask on a Green pull request. Only Red escalates to the human owner.
- 1.11 (2026-12-27): Split Day 1 and Day 2 into eleven standalone data playbooks. `data-day1` and `data-day2` are thin end-to-end automatic orchestrators. Day 1 Stage 7 `data-verify` keeps the pass/fail Data-Quality Check. Users can invoke any of the eleven modes directly, or `data-day1` / `data-day2` for a full automatic run.
- 1.10 (2026-12-27): Add `references/ready-to-merge.md` as the single Maker-to-Checker pre-flight checklist before any pull request. Align traffic-light lanes with `auto-pr-merge` 1.3: Green merges straight away, Yellow is auto-checked and resolved within the agent, and only Red is flagged out to the human owner. Day 1 Stage 7 now runs data quality checks as a pass or fail gate. `data-day2` names `ready-to-merge.md` and `auto-pr-merge`.
- 1.9 (2026-12-27): Surface `auto-pr-merge` 1.2 before code is written or a pull request is opened. Spec, story cards, `feature-map.yaml`, and sprint slicing keep each pull request at or under 800 changed production lines, excluding tests, lockfiles, generated files, and docs. Larger features split into smaller story-point slices so each pull request can stay in the Green auto-merge lane. Build, verify, and `references/engineering-guardrails.md` name the 7 Good Pull Request criteria and the traffic-light lanes, require mirrored unit tests under `tests/` for every piece of tested code, and remind the Maker that a Green pull request merges straight away, while a Red or failed pull request is inspected at `medium` reasoning.
- 1.8 (2026-12-26): TypeScript and JavaScript unit tests now mirror `src/` under `tests/` (for example `src/orders/pricing.ts` maps to `tests/orders/pricing.test.ts`) instead of colocating inside `src/`. `src/` holds production code only. Integration tests remain in `tests/integration/` and end-to-end tests remain in `tests/e2e/`.
- 1.7 (2026-12-26): rename Agile Feature Map execution groups from wave/waves to sprint/sprints. Story cards, `feature-map.yaml`, spec, build, init, Day 1, data-init, the playbook index, and the data stack now use `sprint:`, `sprints:`, Sprint 0, sprint order, and `--sprint <n>`.
- 1.6 (2026-12-21): add `playbooks/shared/refactor.md` and `playbooks/software-engineering/ui-test.md`. Fourteen playbooks. A refactoring pull request preserves 100% of external behavior and public contracts, locks characterization tests before production code changes, and must show lower-or-equal cyclomatic complexity, duplication, and function and file length. User interface tests use user-facing selectors only, ban arbitrary waits, require three consecutive passes, fail on uncaught runtime errors, check desktop and mobile viewports, and run an automated accessibility gate. `references/engineering-guardrails.md` adds mechanical checks for those rules. `init` sets up the user interface test runner when the repository has a user interface. `build` routes structural cleanup to `refactor` as a separate pull request. `verify` runs `ui-test` for user interface changes. Add `references/env-template.md` as the canonical `env.md` template for `init` and `data-init`, with structured fields for workspace metadata, exact runtimes, environment manager and package backend, separate unit, integration, end-to-end, and user interface test commands, quality gates, target platform, agentic tools, Execution Adapter, secrets hygiene, and the optional data engineering stack. `refactor.md` is shared by software engineering and data engineering. A data pipeline refactor also requires shadow-run output parity, Data Contract and `certified` tag preservation, and no mixed contract or business-logic change.
- 1.5 (2026-12-21): add three starter templates to `references/engineering-guardrails.md`. Starter 1 is a fast `.pre-commit-config.yaml` that stays a local seatbelt. Starter 2 is shared Cursor and Visual Studio Code settings so linting, type checking, and format-on-save work on open, with a short note on Cursor Hooks. Starter 3 is the authoritative GitHub Actions Continuous Integration workflow, branch protection, and `CODEOWNERS` rules so a coding agent cannot weaken its own checks or auto-merge a high-risk path.
- 1.4 (2026-12-21): add `references/engineering-guardrails.md`. Init and data-init now record the host-agnostic Execution Adapter and wire strict linter rules, complexity and length caps, and the mechanical guardrail script into pre-commit and continuous integration. Build uses that adapter, defaults to `delegate-coding-cursor` in Cursor or Grok Bot, and requires Test-Driven Development in the mirrored test file. Verify fails on unwaived suppressions, orphaned or generic test files, or a unit test that does not import its production module. Data pipelines and callable scripts inherit the same gates.
- 1.3 (2026-12-21): add Policy as Code to data governance. Rules and time-bound waivers live in Git. Bootstrap mode builds the policy runner when `env.md` has none. Operate mode runs that same runner at continuous integration, the Day 1 Maker-Checker gate, and the Day 2 catalog audit. A thin user interface authors rules into Git. Templates live in `references/data-policy-templates.md`. `data-init` Gate 1 records the policy runner command, or marks it not yet built.
- 1.2 (2026-12-21): generalize the Agile templates as `references/agile-templates.md` so any web, mobile, backend, infrastructure, or data project can write `prd_XXXX.md`, `story_YYYY.md`, and `feature-map.yaml`. Data-only fields stay in an optional block. Spec and build use those templates when they decompose a multi-part build for parallel execution and duration tracking. Playbooks now live in `playbooks/software-engineering/`, `playbooks/data-engineering/`, and `playbooks/data-governance/`.
- 1.1 (2026-12-21): add `data-init`, `data-day2`, and `data-governance`. Twelve playbooks. Keep `init` for general software engineering. `data-init` has two gates: Gate 1 records and smoke-checks the department stack, and Gate 2 profiles the real source dataset. Day 1 development starts only after both gates pass. Day 1 certification now waits for the Maker-Checker gate. Day 2 operates live pipelines with Service Level Agreement monitoring, dead-letter queue replay, schema-drift repair, contract evolution, performance and cost drift, and a scheduled governance audit. Day 1, Day 2, and Governance work must end in a deterministic, configurable callable script or command-line interface that a human or a Large Language Model agent can rerun. Day 1 writes a Data Product Requirements Document as `prd_XXXX.md`, story cards as `story_YYYY.md`, and a Feature Map and Dependency Graph before parallel builds, then records measured completion durations. Templates live in `references/agile-templates.md`. `data-init` records an Execution Adapter so Day 1, Day 2, and Governance read the host coding, parallel, and run paths from `env.md`. Broader data products compose those data playbooks with spec, build, verify, and ship.
- 1.0 (2026-12-21): first version. Nine playbooks, two reference files and five stack references for engineering work from init through ship, including data engineering and the Day 1 data closed loop. Core standards require strict linter rules, minimal function-contract comments only, and no shortcuts. Multi-step tasks use `step-by-step` before execution, alongside `work-ledger` and `reflect-and-improve`.

## Legend

- **API:** application programming interface, the contract a program uses to talk to another program.
- **CI:** continuous integration, automated checks that run when code changes.
- **DLQ:** dead-letter queue, a holding place for records that failed a pipeline check.
- **SLA:** Service Level Agreement, the promised time to keep data fresh and to triage and resolve a failure.
- **Execution Adapter:** the host-specific coding, parallel-build, and run paths recorded in `env.md`.
- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **Maker-Checker:** a two-role control. The Maker creates or updates the work. The Checker is a different reviewer who verifies it.
- **PRD:** Product Requirements Document, the written specification of what the product or change must deliver and why. A Data PRD is the data-project form of that document.
- **TDD:** Test-Driven Development, writing the failing test before the production code.
