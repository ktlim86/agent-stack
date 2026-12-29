# Playbook: what went wrong

Find the root cause. Do not patch symptoms.

## Before you start
Do not start this playbook until `init` has run for this workspace: `env.md` and `README.md` exist, and the root has `spec/`, `research/`, `src/`, `tests/` and `backtests/`. If any is missing, stop, say so in one line, and run `playbooks/init.md` first. Then read `env.md` and `README.md` and continue.

## When to use
- A strategy test failed.
- A backtest disagrees with its specification.
- A result looks too good, or too bad, to believe.
- A live-like run or a replay behaves in a way nobody can explain.

## Inputs
- The specification, the backtest code and its commit, the results, the trade list, and the ledger.

## Steps
1. **State the symptom exactly.** What was expected, what happened, and the size of the gap. Include the source of each number.
2. **Replay the bad trades first.** Run `chart-replay` on the worst trades, the best trades, the trades that differ from the specification, and a few at random. Use its selection rules. Look at the charts before forming a theory. Compare the trades or stocks that worked with the ones that failed. State what separates them, with evidence from the data, and explain the reason behind the difference.
3. **List possible causes.** At least these: a code bug, wrong or missing data, look-ahead bias, survivorship bias, costs or slippage left out, an unclear or wrong specification, a regime change, and plain luck. Rank them by how well the charts fit.
4. **Test each cause with the smallest check that could rule it out.** Follow **Start small, always** in `references/core-standards.md`. One check per cause. Write what you expect before each run. Log passes and fails.
5. **Find the root cause.** Ask "why" until the answer is something you can fix once. A symptom ("the Sharpe ratio is high") is not a cause. A cause is something like "the signal uses the same day's close and fills at that close".
6. **Fix at the root, through the right route:**
   - Code wrong: send the failing case back to the coding agent through `delegate-coding-cursor`.
   - Specification wrong or unclear: a new specification version through `spec`.
   - Data wrong: `data-check` again.
   - Idea wrong: back to `iterate` and the post-mortem.
   Do not retune parameters to hide the problem. Do not patch the one trade that looks bad.
7. **Add a guard.** A unit test or check that would have caught it, so it cannot return. Any fix or guard code follows `references/core-standards.md` (Code standard).
8. **Check the whole result again.** One cause often hides another. Rerun after the fix and replay a fresh set of charts.
9. **Write down what you learned**, including what would have caught this earlier.

## Skills used
- `quant-mode` references: `core-standards.md`
- `work-ledger`
- `chart-replay` playbook
- `deep-review`
- `data-science-work-check`
- `hand-off` and `hand-back`
- `delegate-coding-cursor` for the guard
- `write-clean-codes` for the fix or guard code

## Verification gate
- The root cause is one sentence that names a fixable thing, with evidence.
- Every other listed cause was tested and ruled out, or is marked untested with a reason.
- A guard exists and was shown to fail on the old behaviour.
- After the fix, the symptom is gone and no new gap appeared.
- The small step passed before the full run.
- No fail verdict is reported without the comparison between winners and losers and the reason for the difference.
- Code met the Code standard (tests passed before the run).

## Output
A root-cause report: symptom, charts seen, the comparison between winners and losers and the reason for the difference, causes tested and results, root cause, fix route and owner, the guard, what changed in the numbers, what was learned, one next step, and the legend.
