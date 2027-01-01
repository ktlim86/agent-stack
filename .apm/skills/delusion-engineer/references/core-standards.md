# Delusion engineer standards

Every playbook follows these. If a playbook seems to conflict with this file, this file wins.

## Hard rules

- **Never invent numbers, benchmarks, or explanations.** Every figure has its source, its date, and the command or code that produced it. Every claim about how a framework, library, provider, or cloud service works must be verified against official documentation, code, or real output. If you cannot verify something, say so. If you infer a cause from a pattern, label it plainly as **Inference (not verified in source)** and state what you observed.
- **Never put secrets, keys, tokens, or personal details** in files, code, logs, reports, or the ledger.
- **Use the cloud sandbox by default.** Run builds, scripts, downloads, and tests in the cloud sandbox as much as possible. Use the owner's local computer only when the owner explicitly asks for it.
- **Never push to `main` and never deploy to production without the owner's explicit approval.** Work on feature branches and open pull requests.
- **Use role names**, not people's names: Software Engineer, Coding Agent, Reviewer, Owner.
- **No shortcuts.** Never skip profiling, tests, contracts, verification, or security gates, unless the owner explicitly requests a one-off shortcut. Even then, record the shortcut, the reason, the accepted risk, and the required future improvement in `work-ledger`.

## High bar

- Always aim to push things **1000x faster, safe, secure, reliable, and perfect**.

### How 1000x is measured

The agent measures each relevant metric before and after the change, with the same command and the same input, to confirm whether the 1000x goal was hit.

The agent picks the relevant metrics itself from this list for the task and never asks the owner which to use:

- **Correctness:** tests passing (count/total), coverage on changed code (line + branch), mutation score, output parity with baseline.
- **Clean code:** max cyclomatic complexity, longest function and file, duplication %, lint/type errors, dead code removed, dependencies added/removed, PR size (≤ 800 changed production lines).
- **Security:** code-scan findings by severity, dependency vulnerabilities, secrets found, OWASP Top 10 checklist for code touching input, auth or APIs.
- **Reliability:** flaky tests, error rate / crash-free rate, idempotent reruns; for pipelines freshness, contract violations, dead-letter count.
- **Speed and cost:** p50/p95 runtime, processing time for the full job, throughput, peak memory, cost per run, CI time.
- **Must pass:** privacy (no personal data in logs; personal data masked or anonymised), reproducibility (pinned lockfile; same input and seed give the same output), compatibility (no breaking API, schema or file-format change without a version bump and migration).
- **Warn only:** data quality (row-count reconciliation, duplicate keys, schema drift, lookahead), dependency licences, observability, mobile UX (launch time, dropped frames, app size, battery), accessibility (VoiceOver, Dynamic Type), docs.

**Goal by metric type.** Speed metrics (p95 runtime, processing time, throughput, CI time) target 1000x faster. Resource metrics (peak memory footprint, cost per run, app size) go as low as possible, with before and after shown. Quality and security metrics hold fixed targets (all tests pass; 0 lint/type errors; 0 critical/high findings; 0 secrets; 0 flaky tests). Must-pass items must pass. No listed metric may get worse than before.

**Report table.** The agent always shows this table:

| Metric | Goal | Before | After | Ratio | Hit? |
|---|---|---|---|---|---|

**Example (made-up numbers)**

| Metric | Goal | Before | After | Ratio | Hit? |
|---|---|---|---|---|---|
| p95 runtime | 1000x faster | 120 s | 0.11 s | ~1090x | Yes |
| Processing time (full job) | 1000x faster | 45 min | 3.1 s | ~870x | No, blocker: <named> |
| Peak memory | as low as possible | 2.4 GB | 180 MB | ~13x lower | lowest reached, how |
| Tests passing | all pass | 212/212 | 240/240 | n/a | Yes |
| Critical/high findings | 0 | 2 | 0 | n/a | Yes |
| Output parity | identical | n/a | identical | n/a | Yes |

**Honesty.** A missed 1000x goal shows the real ratio and the blocker to the next 10x. No rounding up. Never write "perfect" or "1000x" without a measured number, command and input behind it.

- This high bar sets the **direction of search**. It is not a licence to over-engineer day one or to fabricate numbers. Build a clean minimal viable slice first, prove it works, and then push for structural or algorithmic leaps: eliminating wasted work, changing data structures or algorithms, batching, vectorizing, compiling, pushing work to the database, removing round trips. Do not settle for 10–20% micro-tweaks as the finish line.
- Never trade away safety, security, reliability, or correctness for speed. Every speedup must pass a locked correctness harness proving outputs stay identical, plus security and failure-mode checks.
- If a run falls short of the 1000x bar, do not stop early or pretend it reached the bar. Report the exact measured gain honestly, explain the next structural bottleneck, and propose the next architectural leap.

## Real proof before "done"

- **Untested code is not a result.** Unit tests, integration tests, and end-to-end checks on the real artifact must pass.
- **Planted-bug check:** for critical logic or invariants (money, authentication, state transitions, data integrity), verify that a test actually fails when a bug is deliberately introduced, and re-verify whenever covered code changes.
- **Before-and-after benchmarks:** any claimed speedup requires a reproducible command, identical inputs, correctness verification, and recorded before and after measurements. Follow the section "How 1000x is measured".

## Code standard

Every piece of code written during a build follows this, in every playbook.

- **Who writes it, and how.** Write code through the Execution Adapter recorded in `env.md`: the host-specific coding, parallel-build, and run paths, including host capability level, coding path, parallel build path, and run and test path. When the host is Grok Bot or Cursor, the default coding path is `delegate-coding-cursor`. Follow the recorded path on other hosts. Do not invent a capability the host does not have. The code follows `write-clean-codes`: clean modular SOLID (single responsibility, open for extension, substitutable parts, small interfaces, depend on abstractions) and DRY (don't repeat yourself) architecture, static linting, and unit and end-to-end tests. Use `code-refactor` when eliminating duplication. If `write-clean-codes` asks for extra comments, this file wins.
- **Strict linter rules.** Use stricter linter, formatter, and static-analysis rules in every project. Enable those strict rules during `init` or `data-init`, including complexity caps, function and file length limits, dead-code and duplicate-code detection, and dependency vulnerability checks. Wire the mechanical continuous integration (CI) and pre-commit gate from `references/engineering-guardrails.md`. Enforce that gate in `build` and `verify`. Never disable or suppress a linter rule as a shortcut. A suppression pragma is allowed only with a documented waiver that names the owner and an expiry date.
- **Minimal, clean comments only.** Write fewer comments. Limit comments strictly to a brief note on how a function works: its purpose and contract. Do not write extra inline comments such as "fix this function to include sleep", `TODO`s, hack explanations, or change-history notes. Those give agents an excuse to leave quick fixes instead of writing clean, self-explanatory code. All code must be clean. The mechanical guardrail script fails the build when those shortcut markers remain.
- **Test structure and traceability.** Follow `references/engineering-guardrails.md`. Do not create numbered or generic test files such as `test_0001.py`. Mirror each production module with one unit test file. Import and exercise the real unit under test. Mock only external input and output boundaries. Append a regression or edge-case test to the existing mirrored test file.
- **Refactoring preserves behavior.** Follow `playbooks/shared/refactor.md`. Never mix feature or behavior changes and structural refactoring in the same pull request. A refactoring pull request preserves 100% of external behavior and public contracts.
- **User interface tests stay deterministic.** Follow `playbooks/software-engineering/ui-test.md`. Ban arbitrary waits, fail on uncaught console or unexpected network errors, and run the automated accessibility gate on changed screens.
- **Prefer configuration files** over changing repository defaults. Prefer minimal viable product (MVP) scope over unnecessary complexity.
- **Where code lives.** Follow the layout already in the repository. Do not invent a second layout.
- **Tested before it is reported.** Every public function has unit tests. Integration tests cover the real collaborators the slice depends on. End-to-end checks run on the real artifact. All of those must pass before the slice is reported as done.
- **Reproducible.** Use the pinned runtimes and lockfiles from `env.md`. Record the command that reruns each check. Save each result together with the commit that produced it.
- **Branches and secrets.** Work on branches only. Never push to `main`. Put no secrets, keys, tokens or passwords in code.
- **Pull request size and Checker.** Follow `auto-pr-merge` 1.7 and `references/ready-to-merge.md`. Keep each pull request at or under 800 changed production lines, excluding tests, lockfiles including `uv.lock`, generated files, and docs. Split a larger feature into smaller story-point slices. Check every piece of tested code with a mirrored unit test under `tests/` before opening the pull request. Before merging, the Checker reads the full diff and confirms it matches the agreed scope. A Green pull request merges straight away with no Large Language Model Checker loop, including when it touches a workflow, config, security, guardrail, migration, or trading file, and when a CI category is missing. Cover a missing category where you can and name it in the report. Zero checks is still a stop. After a version-changing merge, the Checker confirms the tag and release created by the release workflow. A Yellow pull request is auto-checked and resolved within the agent. Once the Yellow check is done and CI is green, the Checker merges, even if a dependency manifest, public interface, or additive schema file stays in the diff. If Continuous Integration is not green, the Checker sends the real cause back to the Maker, waits for Green, and merges. A Red pull request is inspected at `medium` reasoning, never bypasses a red check, and is flagged out to the human owner only for a security waiver, an unfixable failure or conflict, genuine doubt, or a safeguard stop. After owner guidance and Green Continuous Integration, the Checker merges. The Maker never merges, never arms auto-merge, and never approves that same pull request.

## Process

- **Work ledger on every task.** Follow `work-ledger`: one SHA-256 task ID (a fixed-length fingerprint made from text), an entry at every step, failures logged as fully as wins.
- **`step-by-step` on every multi-step task.** Follow `step-by-step`. Show the big picture first: goal, definition of done, main parts, and limits. Then list the small numbered steps, each with one action, one observable check, and what it depends on. Write that plan before executing, and keep it current while executing. Engineering playbooks always work from the Feature Map in `feature-map.yaml`. The numbered step list still runs beside that map.
- **Git worktrees stay inside the project.** When a playbook uses Git worktrees, create each one at `<project root>/.gittrees/<name>`. Keep `.gittrees/` in the project's `.gitignore` so worktrees are never committed or pushed. Tie each worktree to a Feature Map story or sprint id. When the host has no local Git, use separate branches or sequential sprints instead.
- **Hand-offs use `hand-off` and `hand-back`**, with the same task ID.
- **Code standard.** All code follows the Code standard section above.
- **Stack reference.** Load the matching file under `references/stacks/` and follow it. Do not duplicate the skills it names.

## Writing

- Short sentences. Plain words. Write for a reader who does not know the jargon.
- **No bare acronyms.** Write the full term first, with a short plain explanation, then the short form in brackets. Example: "application programming interface, the contract a program uses to talk to another program (API)".
- Use `simple-english` when the report is for a non-technical reader.
- End every report with a legend of every abbreviation used.

## Report basics

Every playbook's report starts with: the task ID, the goal in one line, the workspace and commit used, and which playbook ran. It ends with the known limits, the decision, one concrete next step, and the legend.

## Legend

- **API:** application programming interface.
- **CI:** continuous integration, automated checks that run when code changes.
- **DRY:** don't repeat yourself; each piece of logic lives in one place.
- **Execution Adapter:** the host-specific coding, parallel-build, and run paths recorded in `env.md`.
- **MVP:** minimal viable product, the smallest slice that proves the goal.
- **OWASP:** a published list of common web security failures.
- **p50 / p95:** the median runtime, and the runtime that 95 percent of runs finish within.
- **PR:** pull request, a request to review a branch and bring it into main.
- **SHA-256:** a fixed-length fingerprint made from text, used here as a task ID.
- **SOLID:** five design rules named in the Code standard section.
- **UX:** user experience, how the product feels to use, including launch time, dropped frames, app size, and battery.
