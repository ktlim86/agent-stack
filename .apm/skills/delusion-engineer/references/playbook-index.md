# Playbook index

| # | Playbook | Use it when | It ends in |
|---|---|---|---|
| 0 | `playbooks/init.md` | A new workspace is needed, or the workspace is missing `env.md`, `README.md`, pinned runtimes, check commands, a continuous integration (CI) workflow, or secrets hygiene. | A workspace whose language, versions, lockfiles, lint, type-check and test commands, CI workflow and secrets rules are recorded, with no secret written into a file. |
| 1 | `playbooks/spec.md` | The problem is known and code has not started, or the design is not locked. | A locked architecture and design specification: problem, minimal viable scope, data model, application programming interface (API) contracts, failure modes, security boundaries, and measurable latency, throughput and reliability targets. |
| 2 | `playbooks/build.md` | A locked specification is ready for one pull-request-sized slice. | One vertical slice, written through `delegate-coding-cursor`, with tests passing on that slice. |
| 3 | `playbooks/verify.md` | A slice or a release candidate needs full proof on the real artifact. | Passing unit, integration and end-to-end checks, a planted-bug check on critical invariants, failure-mode checks, a security check, and a `deep-review` verdict. |
| 4 | `playbooks/optimize.md` | Performance targets exist, a bottleneck is known, or the owner asks for a speedup. | A locked correctness harness, a profile of the true bottleneck, a structural or algorithmic change, before-and-after measurements on identical inputs, and a log of remaining bottlenecks. |
| 5 | `playbooks/debug.md` | Something failed or behaved unexpectedly. | A reproduced failure, a root cause with evidence, a failing regression test, a fix, and a blast-radius check. |
| 6 | `playbooks/ship.md` | The verified work is ready for a pull request, staging check, or release. | A release-readiness checklist, staging or preview verification, observability, a tested rollback plan, pull-request hygiene, and an owner approval gate before any production deploy. |
| 7 | `playbooks/auto-end-to-end.md` | The owner wants one build run through the whole loop (`/build`, "build end to end"). | One report to the owner: the pull request is ready for review, or a hard blocker. Production is not deployed. |
| 8 | `playbooks/data-day1.md` | The owner wants a Day 1 data build: "day 1 data", "build a data pipeline", "data contract", or "ingest dataset". | A profiled dataset, a machine-readable data contract, a tested pipeline scaled 1% → 10% → 100%, reconciliation and quality metrics, and a `certified` / `production-ready` tag only after every gate passes. |

| Stack reference | Use it when | It wires in |
|---|---|---|
| `references/stacks/web.md` | The work is a browser user interface. | `nextjs-frontend`, `react-frontend`, `vue-frontend`, `vanilla-frontend`, `ui-prototyper` |
| `references/stacks/mobile.md` | The work is a mobile app. | `ios-development`, `ios-testing`, and the project's cross-platform or Android equivalents when it uses them |
| `references/stacks/backend.md` | The work is a service, API, database or worker. | `owasp`, `write-clean-codes` |
| `references/stacks/data.md` | The work is a data pipeline, warehouse, lake, extract-transform-load job, or analytical query path. | `write-clean-codes`, `owasp`, `cloud-security` |
| `references/stacks/infra.md` | The work is containers, clusters, cloud accounts, pipelines or deploy. | `docker`, `kubernetes`, `github-actions`, `aws-cloud`, `gcp-cloud`, `azure-cloud`, `cloud-security` |

Playbook 0 runs once per workspace. Recommended order for a new build: 0 → 1 → 2 → 3 → 4 → 6. Playbook 5 (`debug`) runs whenever something fails or behaves unexpectedly. Playbook 4 (`optimize`) runs when performance targets or bottlenecks exist. Playbook 8 (`data-day1`) runs for a Day 1 data build. The `reflect-and-improve` skill runs at the end of each task.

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
    reflect[reflect-and-improve skill]

    init --> spec --> build --> verify
    verify -->|fails| debug
    debug --> build
    verify -->|passes| optimize
    optimize --> verify
    verify --> ship
    e2e --> init
    e2e --> reflect
    init --> data
    data -->|fails| data
```

| Playbook | Depends on these playbooks | Uses these skills |
|---|---|---|
| 0 `init` | None. It runs first. | `work-ledger`, `git`, and `delegate-coding-cursor` and `write-clean-codes` only if setup needs code |
| 1 `spec` | `init` | `work-ledger`, `step-by-step`, `mvp-prd-writer`, `ui-prototyper`, `coding-handoff-packager`, `simple-english`, `deep-review` |
| 2 `build` | `init` and `spec` | `work-ledger`, `step-by-step`, `hand-off`, `hand-back`, `delegate-coding-cursor`, `write-clean-codes`, `code-refactor`, `git`, and the matching stack skills |
| 3 `verify` | `build` | `work-ledger`, `step-by-step`, `write-clean-codes`, `owasp`, `cloud-security`, `deep-review`, and the matching stack skills |
| 4 `optimize` | `verify` | `work-ledger`, `step-by-step`, `delegate-coding-cursor`, `write-clean-codes`, `code-refactor`, `deep-review` |
| 5 `debug` | `init` | `work-ledger`, `step-by-step`, `hand-off`, `hand-back`, `delegate-coding-cursor`, `write-clean-codes`, `deep-review` |
| 6 `ship` | `verify` | `work-ledger`, `step-by-step`, `git`, `auto-pr-merge`, `deep-review`, `github-actions`, `cloud-security` |
| 7 `auto-end-to-end` | Every other playbook | The skills those playbooks use, including `step-by-step` |
| 8 `data-day1` | `init` | `work-ledger`, `step-by-step`, `hand-off`, `hand-back`, `delegate-coding-cursor`, `write-clean-codes`, `owasp`, `cloud-security`, `deep-review` |

At the end of each task, every playbook is followed by the `reflect-and-improve` skill.

Every playbook also follows `references/core-standards.md`.

## Legend

- **API:** application programming interface.
- **CI:** continuous integration, automated checks that run when code changes.
