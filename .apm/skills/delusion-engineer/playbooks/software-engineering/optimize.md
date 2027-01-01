# Playbook: optimize

The 1000x speedup playbook. Lock correctness first. Find the true bottleneck. Change structure or algorithm. Measure before and after on identical inputs. Never trade safety, security, reliability or correctness for speed.

## Before you start
Do not start this playbook until `verify` has passed on the current artifact, or the owner asked to optimize a known path and the current checks still pass. If checks fail, run `playbooks/software-engineering/debug.md` first. Read `references/core-standards.md`. Run profiles and benchmarks in the cloud sandbox unless the owner explicitly asked to use their local computer.

## When to use
The owner says "make it faster", "hit the performance target", "1000x", or `verify` passed and the specification has latency or throughput targets, or a bottleneck is already known.

## Inputs
- The locked specification targets, if any.
- The current artifact, its tests, and a realistic workload.
- The last verify report.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Then list the small numbered steps, each with one action, one observable check, and what it depends on. Use a task-based list by default. Show a feature map only when the user asks for one. Record the plan in the work ledger.
2. **Lock a correctness harness.** Record the command, the inputs, and the expected outputs. The harness must fail if outputs change. Do not change production code until this harness passes on the current artifact.
3. **Profile on a realistic workload.** Use the real artifact and inputs that match production shape. Record the profiler command, the date, and the measured hot path. Do not guess the bottleneck.
4. **Choose an architectural or algorithmic leap.** Prefer eliminating wasted work, changing data structures or algorithms, batching, vectorizing, compiling, pushing work to the database, or removing round trips. A 10–20% micro-tweak is not the finish line. Write why this leap attacks the measured bottleneck.
5. **Implement the leap** through `delegate-coding-cursor` and `write-clean-codes`. Use `code-refactor` if the change removes duplication. Do not weaken tests to make a number look better.
6. **Benchmark before and after** using `references/core-standards.md` section "How 1000x is measured". Pick the relevant metrics from that section for this task. Never ask the owner which metrics to use. Measure each relevant metric before and after the change, with the same command and the same input. Verify outputs still match the locked harness. Re-run security and failure-mode checks that the change could affect. Carry out the numbered steps in order. Mark a step done only when its check passes. If a step is wrong or missing, update the written steps before continuing.
7. **Report the measured gain honestly.** Show the report table from `references/core-standards.md` section "How 1000x is measured": `Metric | Goal | Before | After | Ratio | Hit?`. If the run falls short of the 1000x bar, do not pretend it reached the bar. Show the real ratio and the blocker to the next 10x. Do not round up. Never write "perfect" or "1000x" without a measured number, command and input behind it. Name the next structural bottleneck and the next architectural leap.
8. **Log remaining bottlenecks** in the work ledger and in the report.

## Skills used
- `delusion-engineer` references: `core-standards.md`
- `work-ledger`
- `step-by-step`
- `delegate-coding-cursor`
- `write-clean-codes`
- `code-refactor`, when eliminating duplication
- `deep-review`

## Verification gate
- The `step-by-step` big picture and numbered checkable step list were written before execution, and each step's check was recorded.
- The correctness harness was locked and passed before the change, and passed again after the change, with identical outputs.
- The bottleneck was measured on a realistic workload. The profile command and output are recorded.
- The change is a structural or algorithmic leap aimed at that bottleneck, or the report explains why a smaller change was the only safe step and what leap comes next.
- Before-and-after benchmarks used the same command and identical inputs, following `references/core-standards.md` section "How 1000x is measured". Every figure has a source, a date, and the command that produced it.
- The report shows the `Metric | Goal | Before | After | Ratio | Hit?` table from that section.
- Security and failure-mode checks that the change could affect still pass.
- If the 1000x bar was not reached, the report says so, shows the real ratio and the blocker to the next 10x, and names the next bottleneck and leap. No figure was rounded up. No "perfect" or "1000x" claim appears without a measured number, command and input.

## Output
An optimize report: the harness command, the profile result, the leap chosen and why, the `Metric | Goal | Before | After | Ratio | Hit?` table from `references/core-standards.md` section "How 1000x is measured", correctness and safety results, remaining bottlenecks, the next leap, and whether the 1000x bar was reached.

## Legend

- **1000x:** one thousand times faster, used here as the direction of search, not as a fabricated result. A 1000x claim needs a measured number, command and input, as defined in `references/core-standards.md` section "How 1000x is measured".
