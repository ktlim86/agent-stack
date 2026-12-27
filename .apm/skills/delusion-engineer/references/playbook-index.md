# Playbook index

Playbooks live in four folders:

- `playbooks/software-engineering/`: init, spec, build, verify, optimize, debug, ship, ui-test, and auto end to end.
- `playbooks/data-engineering/`: data init, Day 1, and Day 2.
- `playbooks/data-governance/`: the Maker-Checker gate and governance audit.
- `playbooks/shared/`: refactor, shared by software engineering and data engineering.

A multi-part build writes `prd_XXXX.md`, `story_YYYY.md`, and `feature-map.yaml` from `references/agile-templates.md`.

| # | Playbook | Use it when | It ends in |
|---|---|---|---|
| 0 | `playbooks/software-engineering/init.md` | A new workspace is needed, or the workspace is missing `env.md`, `README.md`, pinned runtimes, check commands, a continuous integration (CI) workflow, or secrets hygiene. | A workspace whose language, versions, lockfiles, lint, type-check and test commands, CI workflow and secrets rules are recorded, with no secret written into a file. |
| 1 | `playbooks/software-engineering/spec.md` | The problem is known and code has not started, or the design is not locked. | A locked architecture and design specification: problem, minimal viable scope, data model, application programming interface (API) contracts, failure modes, security boundaries, and measurable latency, throughput and reliability targets. Story cards and `feature-map.yaml` keep each pull request at or under 800 changed production lines. |
| 2 | `playbooks/software-engineering/build.md` | A locked specification is ready for one pull-request-sized slice. | One vertical slice, written through `delegate-coding-cursor`, with mirrored tests under `tests/` passing on that slice, and a production diff at or under 800 lines. |
| 3 | `playbooks/software-engineering/verify.md` | A slice or a release candidate needs full proof on the real artifact. | Passing unit, integration and end-to-end checks, a planted-bug check on critical invariants, failure-mode checks, a security check, and a `deep-review` verdict. |
| 4 | `playbooks/software-engineering/optimize.md` | Performance targets exist, a bottleneck is known, or the owner asks for a speedup. | A locked correctness harness, a profile of the true bottleneck, a structural or algorithmic change, before-and-after measurements on identical inputs, and a log of remaining bottlenecks. |
| 5 | `playbooks/software-engineering/debug.md` | Something failed or behaved unexpectedly. | A reproduced failure, a root cause with evidence, a failing regression test, a fix, and a blast-radius check. |
| 6 | `playbooks/software-engineering/ship.md` | The verified work is ready for a pull request, staging check, or release. | A release-readiness checklist, staging or preview verification, observability, a tested rollback plan, pull-request hygiene, and an owner approval gate before any production deploy. |
| 7 | `playbooks/software-engineering/auto-end-to-end.md` | The owner wants one build run through the whole loop (`/build`, "build end to end"). | One report to the owner: the pull request is ready for review, or a hard blocker. Production is not deployed. |
| 8 | `playbooks/data-engineering/data-day1.md` | The owner wants a Day 1 data build: "day 1 data", "build a data pipeline", "data contract", or "ingest dataset". | A profiled dataset, a machine-readable data contract, a Data Product Requirements Document, story cards with story points, a Feature Map and Dependency Graph with sprint totals and a critical path, parallel builds in sprint order using the Execution Adapter path from `env.md`, measured completion durations, a tested pipeline scaled 1% → 10% → 100%, reconciliation and quality metrics, a Maker-Checker governance gate (the Maker creates or updates the work, and a different Checker verifies it), a configurable callable script, and a `certified` / `production-ready` tag only after every gate passes. |
| 9 | `playbooks/data-engineering/data-day2.md` | The owner wants to operate a live data pipeline: "day 2 data", "operate data pipeline", "dead letter queue", "schema drift", or "contract evolution". | Service Level Agreement (SLA) monitoring and breach alerts without an automatic certification downgrade, dead-letter queue triage and idempotent replay, schema-drift repair on a branch, contract evolution, performance and cost drift handling, and a scheduled governance audit. |
| 10 | `playbooks/data-governance/data-governance.md` | The owner wants a governance check: "data governance", "maker checker", "audit data tags", or "governance dashboard". Day 1 calls it before certification. Day 2 calls it on a schedule. | An independent Maker-Checker result, Policy as Code checks from Git, time-bound waivers, a completeness audit of mandatory tags and contract settings, a governance dashboard of compliant versus flagged assets, and escalations logged in `work-ledger`. Bootstrap mode builds the policy runner when `env.md` has none. |
| 11 | `playbooks/data-engineering/data-init.md` | A data engineering workspace is needed, or `env.md` is missing the data platform, profiling, quality, contract, governance, dead-letter queue, policy runner, or Execution Adapter settings: "data init", "set up a data workspace", or "data engineering workspace". | Gate 1 records the workspace, department stack, policy runner command or the Bootstrap-mode mark, and Execution Adapter, and proves the tools are reachable. Gate 2 profiles the real source dataset. Both gates must pass before Day 1 development starts. |
| 12 | `playbooks/shared/refactor.md` | The owner asks to restructure code or a data pipeline, or `build`, `data-day1`, or `data-day2` finds structural cleanup: "refactor this", "clean up the structure", "extract the duplicate", "split this module", or "refactor this pipeline". Shared by software engineering and data engineering. | A behavior-preserving pull request: characterization tests locked first, mirrored tests updated, dead code removed, and cyclomatic complexity, duplication, and function and file length lower or equal. A data pipeline refactor also proves shadow-run output parity and keeps the same Data Contract and governance metadata. |
| 13 | `playbooks/software-engineering/ui-test.md` | The owner asks to test screens, or `verify` finds a user interface change: "test the UI", "run the browser tests", or "check the screens". | Passing real-artifact user interface checks: user-facing selectors, no arbitrary waits, three consecutive passes, zero unexpected runtime or network errors, desktop and mobile viewports, and an automated accessibility gate. |

| Stack reference | Use it when | It wires in |
|---|---|---|
| `references/stacks/web.md` | The work is a browser user interface. | `nextjs-frontend`, `react-frontend`, `vue-frontend`, `vanilla-frontend`, `ui-prototyper` |
| `references/stacks/mobile.md` | The work is a mobile app. | `ios-development`, `ios-testing`, and the project's cross-platform or Android equivalents when it uses them |
| `references/stacks/backend.md` | The work is a service, API, database or worker. | `owasp`, `write-clean-codes` |
| `references/stacks/data.md` | The work is a data pipeline, warehouse, lake, extract-transform-load job, or analytical query path. | `write-clean-codes`, `owasp`, `cloud-security` |
| `references/stacks/infra.md` | The work is containers, clusters, cloud accounts, pipelines or deploy. | `docker`, `kubernetes`, `github-actions`, `aws-cloud`, `gcp-cloud`, `azure-cloud`, `cloud-security` |

Playbook 0 runs once per general software engineering workspace. Playbook 11 (`data-init`) runs once per data engineering workspace. Recommended order for a new build: 0 → 1 → 2 → 3 → 4 → 6. Playbook 5 (`debug`) runs whenever something fails or behaves unexpectedly. Playbook 4 (`optimize`) runs when performance targets or bottlenecks exist. Playbook 12 (`refactor`) runs as its own pull request when structural cleanup is required. Playbook 13 (`ui-test`) runs during `verify` when the repository has a user interface. Playbook 8 (`data-day1`) runs for a Day 1 data build after playbook 11, and calls playbook 10 (`data-governance`) before certification. Playbook 9 (`data-day2`) runs to operate a live data pipeline after playbook 11, and calls playbook 10 on a schedule. Playbook 10 (`data-governance`) also runs on its own after playbook 11. The `reflect-and-improve` skill runs at the end of each task.

## Skill map

This map shows which playbooks depend on which earlier playbooks, and which skills each playbook uses. Existing skills are named here. Their content is not copied.

```mermaid
flowchart TD
    init[0 init]
    spec[1 spec]
    build[2 build]
    verify[3 verify]
    optimize[4 optimize]
    debug[5 debug]
    ship[6 ship]
    e2e[7 auto-end-to-end]
    data[8 data-day1]
    day2[9 data-day2]
    gov[10 data-governance]
    datainit[11 data-init]
    refactor[12 refactor]
    uitest[13 ui-test]
    reflect[reflect-and-improve skill]

    init --> spec --> build --> verify
    build -->|structural cleanup| refactor
    refactor --> verify
    verify -->|user interface change| uitest
    uitest --> verify
    verify -->|fails| debug
    debug --> build
    verify -->|passes| optimize
    optimize --> verify
    verify --> ship
    e2e --> init
    e2e --> reflect
    datainit --> data
    data -->|fails| data
    data --> gov
    datainit --> day2
    day2 --> gov
    day2 -->|performance or cost drift| optimize
    datainit --> gov
```

| Playbook | Depends on these playbooks | Uses these skills |
|---|---|---|
| 0 `init` | None. It runs first. | `work-ledger`, `git`, `references/env-template.md`, and `delegate-coding-cursor` and `write-clean-codes` only if setup needs code |
| 1 `spec` | `init` | `work-ledger`, `step-by-step`, `mvp-prd-writer`, `ui-prototyper`, `coding-handoff-packager`, `simple-english`, `deep-review`, and `references/agile-templates.md` when the build has more than one part |
| 2 `build` | `init` and `spec` | `work-ledger`, `step-by-step`, `hand-off`, `hand-back`, `delegate-coding-cursor`, `write-clean-codes`, `code-refactor`, `git`, `references/agile-templates.md` when the build has more than one part, and the matching stack skills |
| 3 `verify` | `build` | `work-ledger`, `step-by-step`, `write-clean-codes`, `owasp`, `cloud-security`, `deep-review`, and the matching stack skills |
| 4 `optimize` | `verify` | `work-ledger`, `step-by-step`, `delegate-coding-cursor`, `write-clean-codes`, `code-refactor`, `deep-review` |
| 5 `debug` | `init` | `work-ledger`, `step-by-step`, `hand-off`, `hand-back`, `delegate-coding-cursor`, `write-clean-codes`, `deep-review` |
| 6 `ship` | `verify` | `work-ledger`, `step-by-step`, `git`, `auto-pr-merge`, `deep-review`, `github-actions`, `cloud-security` |
| 7 `auto-end-to-end` | Every other playbook | The skills those playbooks use, including `step-by-step` |
| 8 `data-day1` | `data-init`, then `data-governance` before certification | `work-ledger`, `step-by-step`, `mvp-prd-writer` when it helps write the Data PRD, `hand-off`, `hand-back`, `git` and `delegate-coding-cursor` when the Execution Adapter names them, `write-clean-codes`, `owasp`, `cloud-security`, `deep-review` |
| 9 `data-day2` | `data-init`; calls `data-governance` on a schedule and `optimize` on performance or cost drift | `work-ledger`, `step-by-step`, `hand-off`, `hand-back`, `delegate-coding-cursor` when the Execution Adapter names it, `write-clean-codes`, `owasp`, `cloud-security`, `deep-review` |
| 10 `data-governance` | `data-init`. Called by `data-day1` and `data-day2`, and runnable on its own. Bootstrap mode also uses `spec` and `build` | `work-ledger`, `step-by-step`, `hand-off`, `hand-back`, `delegate-coding-cursor` when the Execution Adapter names it, `write-clean-codes`, `deep-review`, and `references/data-policy-templates.md` |
| 11 `data-init` | None for a data workspace. It runs before Day 1, Day 2, and Governance. | `work-ledger`, `step-by-step`, `git`, `references/env-template.md`, and `delegate-coding-cursor` and `write-clean-codes` only if setup needs code |
| 12 `refactor` | `init` | `work-ledger`, `step-by-step`, `hand-off`, `hand-back`, `delegate-coding-cursor`, `write-clean-codes`, `code-refactor`, `git`, and the matching stack skills |
| 13 `ui-test` | `init`, and `build` when a slice exists | `work-ledger`, `step-by-step`, `write-clean-codes`, `ios-testing` when the work is iOS, and the matching stack skills |

At the end of each task, every playbook is followed by the `reflect-and-improve` skill.

Every playbook also follows `references/core-standards.md`. Init, build, verify, refactor, ui-test, data-init, and Day 1 data also follow `references/engineering-guardrails.md` for mechanical linter, test-structure, user interface, and refactoring gates. Spec, build, and Day 1 data also follow `references/agile-templates.md` when they write a Product Requirements Document, story cards, and a Feature Map. Data governance also follows `references/data-policy-templates.md` when it writes Policy as Code, waivers, or a policy runner result.

## Legend

- **API:** application programming interface.
- **CI:** continuous integration, automated checks that run when code changes.
- **Maker-Checker:** a two-role control. The Maker creates or updates the work. The Checker is a different reviewer who verifies it.
- **PRD:** Product Requirements Document. A Data PRD is the written specification of what the data product must deliver and why.
- **SLA:** Service Level Agreement, the promised time to keep data fresh and to triage and resolve a failure.
- **UI:** user interface, the screens a person uses.
