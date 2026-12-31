# Playbook: data spec

Day 1 Stage 5. Lock the pipeline specification and architecture: Data Product Requirements Document (Data PRD), story cards, Feature Map, and Dependency Graph. Always strive for **1000x faster, better, trusted, and high-quality data**. Take no shortcuts unless the owner explicitly requests a one-off, and even then log the shortcut, reason, accepted risk, and required future improvement in `work-ledger`.

This playbook is standalone. For a full Day 1 automatic run, use `playbooks/data-engineering/data-day1.md`.

## Before you start
Do not start until both `playbooks/data-engineering/data-init.md` gates have passed, the Stage 2 profile exists, the Stage 3 contract exists, and Day 1 Stage 4 `playbooks/data-governance/data-governance.md` has passed on the draft contract, or the owner asked for a specification from existing artifacts. If a required artifact is missing, run the earlier playbook first. Then read `env.md`, `README.md`, `references/core-standards.md`, `references/ready-to-merge.md`, `references/agile-templates.md`, and `references/stacks/data.md`. Follow `step-by-step`. Log every step in `work-ledger`. Work in the cloud sandbox unless the owner explicitly asked to use their local computer.

## When to use
The owner says "data spec", "pipeline specification", "data architecture", "Feature Map", or asks for Stage 5 of a Day 1 data build.

## Inputs
- The Stage 2 profile report and the Stage 3 data contract.
- The Stage 4 governance result on the draft contract.
- The owner's goal from `README.md`.
- An external configuration file, for example YAML (a human-readable settings format) or JavaScript Object Notation (JSON). Do not hardcode source or target locations, contract path, or SLA limits.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Then list the small numbered steps, each with one action, one observable check, and what it depends on. Record the plan in the work ledger.
2. **Write a Data PRD.** Before breaking work down, write a concise Data PRD, the written specification of what the data product must deliver and why, as `docs/prd/prd_XXXX.md`. Cover the business goal, downstream consumers, source datasets, data contract summary, Service Level Agreement (SLA) targets, data classification, definition of done, and out-of-scope boundaries. Follow `references/agile-templates.md`. Use `mvp-prd-writer` when it helps. `XXXX` is a never-reused 4-digit running number.
3. **Decompose into story cards.** Break the Data PRD into small, independently verifiable story cards named `docs/stories/story_YYYY.md`. Each card includes `story_id`, title, value statement, acceptance criteria, Fibonacci story points (`1, 2, 3, 5, 8`), non-overlapping `outputs` / `owned_paths`, `contract_ref`, and `verify_cmd`. Split an oversized card before building. Keep each card small enough that its pull request stays at or under **800 changed production lines**, excluding tests, lockfiles, generated files, and docs.
4. **Build the Feature Map and Dependency Graph.** Compile the story cards into a machine-readable Feature Map, for example `feature-map.yaml` or `feature-map.json`, as a Directed Acyclic Graph (DAG), a graph of dependencies with no loops. Record `depends_on`. Leave `worktree` as `null` until `data-build` assigns `.gittrees/<name>` when the host uses Git worktrees. If a cycle exists, stop and fix the map. Group independent cards into **parallel execution sprints**: sprint 0 is every card with no upstream dependencies; each later sprint is every card whose dependencies all finished earlier. Record total story points per sprint and the critical path.
5. **Name the merge contract.** Any later code, Structured Query Language (SQL), or configuration change that opens a pull request must run `references/ready-to-merge.md` first.
6. **Carry out the numbered steps in order.** Mark a step done only when its check passes.

## Skills used
- `delusion-engineer` references: `core-standards.md`, `ready-to-merge.md`, `references/agile-templates.md`, and `references/stacks/data.md`
- `work-ledger`
- `step-by-step`
- `mvp-prd-writer`, when it helps write the lightweight Data PRD
- `deep-review`

## Verification gate
- A lightweight Data PRD exists, named `prd_XXXX.md`, and follows `references/agile-templates.md`.
- Story cards exist, named `story_YYYY.md`. Each card has `story_id`, title, value statement, acceptance criteria, Fibonacci story points, non-overlapping `owned_paths`, `contract_ref`, and `verify_cmd`. Each card is sized so its pull request stays at or under 800 changed production lines.
- A machine-readable Feature Map and Dependency Graph exists. The graph is a DAG with no loops. Sprint totals and the critical path are recorded.
- The specification names `references/ready-to-merge.md` for later code, SQL, or configuration merges.

## Output
A Stage 5 specification: Data PRD path, story card paths with story points, Feature Map path, sprint plan, total story points per sprint, critical path, known limits, and the next playbook (`data-build.md`).

## Legend

- **DAG:** Directed Acyclic Graph, a graph of dependencies with no loops.
- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **PRD:** Product Requirements Document. A Data PRD is the written specification of what the data product must deliver and why.
- **SLA:** Service Level Agreement, the promised time to keep data fresh and to triage and resolve a failure.
- **SQL:** Structured Query Language, the language used to query a relational database.
- **YAML:** a human-readable text format for configuration files.
