# Playbook: optimize

The 1000x speedup playbook. Lock correctness first. Find the true bottleneck. Change structure or algorithm. Measure before and after on identical inputs. Never trade safety, security, reliability or correctness for speed.

## Before you start
Do not start this playbook until `verify` has passed on the current artifact, or the owner asked to optimize a known path and the current checks still pass. If checks fail, run `playbooks/debug.md` first. Read `references/core-standards.md`. Run profiles and benchmarks in the cloud sandbox unless the owner explicitly asked to use their local computer.

## When to use
The owner says "make it faster", "hit the performance target", "1000x", or `verify` passed and the specification has latency or throughput targets, or a bottleneck is already known.

## Inputs
- The locked specification targets, if any.
- The current artifact, its tests, and a realistic workload.
- The last verify report.

## Steps
1. **Lock a correctness harness.** Record the command, the inputs, and the expected outputs. The harness must fail if outputs change. Do not change production code until this harness passes on the current artifact.
2. **Profile on a realistic workload.** Use the real artifact and inputs that match production shape. Record the profiler command, the date, and the measured hot path. Do not guess the bottleneck.
3. **Choose an architectural or algorithmic leap.** Prefer eliminating wasted work, changing data structures or algorithms, batching, vectorizing, compiling, pushing work to the database, or removing round trips. A 10–20% micro-tweak is not the finish line. Write why this leap attacks the measured bottleneck.
4. **Implement the leap** through `delegate-coding-cursor` and `write-clean-codes`. Use `code-refactor` if the change removes duplication. Do not weaken tests to make a number look better.
5. **Benchmark before and after** with a reproducible command and identical inputs. Verify outputs still match the locked harness. Re-run security and failure-mode checks that the change could affect.
6. **Report the measured gain honestly.** If the run falls short of the 1000x bar, do not pretend it reached the bar. State the exact before and after figures, the next structural bottleneck, and the next architectural leap.
7. **Log remaining bottlenecks** in the work ledger and in the report.

## Skills used
- `delusion-engineer` references: `core-standards.md`
- `work-ledger`
- `delegate-coding-cursor`
- `write-clean-codes`
- `code-refactor`, when eliminating duplication
- `deep-review`

## Verification gate
- The correctness harness was locked and passed before the change, and passed again after the change, with identical outputs.
- The bottleneck was measured on a realistic workload. The profile command and output are recorded.
- The change is a structural or algorithmic leap aimed at that bottleneck, or the report explains why a smaller change was the only safe step and what leap comes next.
- Before-and-after benchmarks used the same command and identical inputs. Every figure has a source, a date, and the command that produced it.
- Security and failure-mode checks that the change could affect still pass.
- If the 1000x bar was not reached, the report says so, gives the measured gain, and names the next bottleneck and leap.

## Output
An optimize report: the harness command, the profile result, the leap chosen and why, before-and-after measurements, correctness and safety results, remaining bottlenecks, the next leap, and whether the 1000x bar was reached.

## Legend

- **1000x:** one thousand times faster, used here as the direction of search, not as a fabricated result.
