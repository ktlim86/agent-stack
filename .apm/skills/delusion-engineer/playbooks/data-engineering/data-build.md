# Playbook: data build

Day 1 Stage 6. Build the pipeline and load data incrementally, using Test-Driven Development, writing the failing test before the code (TDD), and progressive scaling 1% → 10% → 100%. Always strive for **1000x faster, better, trusted, and high-quality data**. Take no shortcuts unless the owner explicitly requests a one-off, and even then log the shortcut, reason, accepted risk, and required future improvement in `work-ledger`.

This playbook is standalone. For a full Day 1 automatic run, use `playbooks/data-engineering/data-day1.md`.

## Before you start
Do not start until both `playbooks/data-engineering/data-init.md` gates have passed and the Stage 5 specification exists, or the owner asked to build from a locked specification. If the specification is missing, run `playbooks/data-engineering/data-spec.md` first. Then read `env.md`, `README.md`, `references/core-standards.md`, `references/engineering-guardrails.md`, `references/ready-to-merge.md`, and `references/stacks/data.md`. Use the Execution Adapter recorded in `env.md`. Follow `step-by-step`. Log every step in `work-ledger`. Work in the cloud sandbox unless the owner explicitly asked to use their local computer. Follow `git` when the host can use Git: feature branches only, never push to `main`.

## When to use
The owner says "data build", "build the pipeline", "incremental load", "scale 1% 10% 100%", or asks for Stage 6 of a Day 1 data build.

## Inputs
- The Stage 5 Data Product Requirements Document (Data PRD), story cards, and Feature Map.
- The Stage 3 data contract.
- The Execution Adapter paths in `env.md`.
- An external configuration file, for example YAML (a human-readable settings format) or JavaScript Object Notation (JSON), plus optional command-line flag overrides. Do not hardcode source or target locations, environment or profile, scaling percentages, contract path, quality thresholds, Service Level Agreement (SLA) limits, dead-letter queue paths, or alert targets.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Then list the small numbered steps, each with one action, one observable check, and what it depends on. Record the plan in the work ledger.
1b. **Capture the before metrics.** At the start, pick the relevant metrics from `references/core-standards.md` section "How 1000x is measured" for this pipeline. Never ask the owner which metrics to use. Measure each relevant metric with a recorded command and input, and save the before figures.
2. **Parallel build using the Execution Adapter and the Feature Map.** Read the parallel build path from `env.md`. Work from the Stage 5 Feature Map. When the host supports a local filesystem and Git, the default is Git worktrees (isolated working directories on separate branches from the same repository) plus an agent swarm. First confirm `.gittrees/` is listed in the project's `.gitignore`. If it is missing, add it idempotently and do not create any worktree until that ignore is in place. Create every worktree at `<project root>/.gittrees/<name>`, where `<name>` is the Feature Map story id or sprint id. Record that path on the matching Feature Map entry so the map shows which worktree owns which feature. After that worktree's branch is merged, run `git worktree remove` on that path and then `git worktree prune`, and set the Feature Map `worktree` field back to `null`. If the host is workspace-job-based, query-only, or a cloud agent with no local Git, use the recorded path instead: separate branches, separate notebooks or jobs, or sequential sprints. Give each worker non-overlapping `owned_paths`. Finish a sprint only after every story card in that sprint passes its tests and contract checks. Record real `started_at`, `completed_at`, and `actual_duration`. Never invent a duration.
3. **Test-Driven Development small vertical slice.** Write failing tests first covering **happy cases**, **unhappy cases**, and **explicit safeguarding fail points**. Put each unit test in the mirrored test file named after the production module, and import the real unit under test. Follow `references/engineering-guardrails.md`. Make code changes through the coding path recorded in `env.md`. When that path is `delegate-coding-cursor`, use it. If the host is query-only or workspace-job-based, run the pre-deployed configurable job or script, or hand off the code change per `env.md`. When cleaning up pipeline code, follow `playbooks/shared/refactor.md` as a separate behavior-preserving pull request.
4. **Progressive scaling loop (1% → 10% → 100%).** Scale data volume against the same contract. Read the scaling percentages from the configuration file. On any failure, loop back to dataset analysis. Classify the failure as a *missed valid edge case* (refine and version-bump the data contract, and add a TDD regression test) or *genuinely bad upstream data* (keep the contract strict, route to quarantine or dead-letter, and alert the steward within the SLA). Then rerun from the failed stage. Push ingestion and transforms toward **1000x faster**. Any claimed speedup needs reproducible before-and-after benchmarks and locked output-match checks.
5. **Callable, configurable script.** The deliverable is a deterministic, reusable script or command-line interface (CLI) that either a human or a Large Language Model (LLM) agent can call. It reads the configuration file and the Feature Map, accepts `--feature <id>`, `--sprint <n>`, or the full pipeline, returns `0` on pass and a non-zero exit code on failure, emits human-readable and machine-readable output, and is idempotent.
5b. **Capture the after metrics and show the table.** At the end, measure the same metrics with the same command and the same input used for the before figures. Show the report table from `references/core-standards.md` section "How 1000x is measured": `Metric | Goal | Before | After | Ratio | Hit?`. If a 1000x goal was missed, show the real ratio and the blocker to the next 10x. Do not round up. Never write "perfect" or "1000x" without a measured number, command and input behind it.
6. **Ready to merge.** Before opening a pull request for code, Structured Query Language (SQL), or configuration, run `references/ready-to-merge.md`, including the data engineering additions.
7. **Carry out the numbered steps in order.** Mark a step done only when its check passes.

## Skills used
- `delusion-engineer` references: `core-standards.md`, `engineering-guardrails.md`, `ready-to-merge.md`, and `references/stacks/data.md`
- `delusion-engineer` playbooks: `playbooks/shared/refactor.md` when pipeline code is restructured as a separate behavior-preserving pull request
- `work-ledger`
- `step-by-step`
- `hand-off` and `hand-back`
- `git`, when the Execution Adapter coding or parallel build path uses Git
- `delegate-coding-cursor`, when the Execution Adapter coding path names it
- `write-clean-codes`
- `owasp`, when the pipeline reads or writes untrusted input, credentials, or personal details
- `cloud-security`, when the data store, warehouse, or job runs in a cloud account
- `deep-review`

## Verification gate
- Parallel workers used the recorded parallel build path and the Feature Map. No two workers owned the same path. A sprint finished only after tests and contract checks passed.
- When the host used Git worktrees, every worktree lived under `<project root>/.gittrees/`, `.gittrees/` was ignored before any worktree was created, each Feature Map entry named the worktree that owned it, and a merged worktree was removed with `git worktree remove` and `git worktree prune`. When the host had no local Git, the build used separate branches, separate notebooks or jobs, or sequential sprints.
- Each story card and sprint has real `started_at`, `completed_at`, and `actual_duration` values. No duration was invented.
- Happy-case, unhappy-case, and safeguarding fail-point tests were written first in mirrored test files, then passed. Strict linter rules and the mechanical engineering guardrail check passed.
- Scaling ran 1% → 10% → 100% against the same contract, with those percentages read from configuration. Any failure looped back to dataset analysis and was classified before a rerun.
- A deterministic, reusable script or CLI exists. Settings are not hardcoded. The script is idempotent and safe to rerun.
- Before metrics were captured at the start and after metrics at the end, with the same command and the same input, for the relevant metrics in `references/core-standards.md` section "How 1000x is measured". The report shows the `Metric | Goal | Before | After | Ratio | Hit?` table. A missed 1000x goal shows the real ratio and the blocker to the next 10x.
- Any pull request ran `references/ready-to-merge.md` before it opened.

## Output
A Stage 6 build report: Execution Adapter paths used, parallel build results, the story points versus actual completion duration table, test results, scaling results at 1%, 10% and 100%, the `Metric | Goal | Before | After | Ratio | Hit?` table from `references/core-standards.md` section "How 1000x is measured", the configuration file path, the callable script or CLI path, any pull request link, known limits, and the next playbook (`data-verify.md`).

## Legend

- **CLI:** command-line interface, a script a human or an agent can call with explicit arguments.
- **JSON:** JavaScript Object Notation, a machine-readable text format for structured results.
- **LLM:** Large Language Model, an automated agent that can call the same script a human can call.
- **SLA:** Service Level Agreement, the promised time to keep data fresh and to triage and resolve a failure.
- **SQL:** Structured Query Language, the language used to query a relational database.
- **TDD:** Test-Driven Development, writing the failing test before the code.
- **YAML:** a human-readable text format for configuration files.
