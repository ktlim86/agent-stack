# Playbook: validate

The full test battery for an idea that survived the quick test and iterations. Each test below says how to run it.

## When to use
An idea passed its locked levels in `quick-test` or `iterate` and is a candidate for a spec.

## Inputs
- The frozen code and frozen parameters (record the commit and a fingerprint of the parameters).
- The plan file with the locked pass levels and reasons, the sealed out-of-sample dates, and the version count.
- The data check report.

## Steps
Pass levels for every test below come from the locked plan. This playbook sets none. Record each result in the ledger with the seed and data snapshot date.

1. **In-sample.** Run the final rules on the training range, after costs. Compare with the baseline and SPY. Purpose: confirm the rules do what the thinking note said. A good in-sample result is not evidence of an edge.
2. **Walk-forward.** Fit on one window, test on the next unseen window, then roll forward until the data ends. Purge and embargo the boundary so no information leaks. Report every window and the combined result. One strong window carrying the rest is a warning.
3. **Parameter sensitivity.** For each main parameter (lookback, threshold, stop), move it up and down in steps set in the plan. Lay the results out in a grid or line. A broad region of similar results is a plateau and is good. A single spike with poor neighbours is overfitting.
4. **Luck tests.**
   - **Permutation test:** shuffle the signal against the returns many times, keep everything else, and rerun. Report the share of shuffled runs that did as well or better.
   - **Random-entry baseline:** random entries with the same number of trades and the same holding time. Same report.
   - **Deflated Sharpe ratio** (a return-to-risk score adjusted for how many versions you tried): use the full version count from the ledger.
5. **Monte Carlo.** Reshuffle the order of trades, and resample trades with replacement, for many paths (the count is set in the plan). Report the spread of final return and of the worst drawdown, not only the average.
6. **Stress tests.** Run each and report the change:
   - Raise costs and slippage by the amount set in the plan.
   - Delay every fill by one bar.
   - Fill stops at the worse price.
   - Run inside the crisis windows named in the plan.
   - Split by regime: rising, falling, quiet and stressed markets.
7. **Archetype check.** The numbers should fit the idea's type. A trend rule should show a lower win rate and a few large winners. A mean-reversion rule should show a higher win rate and rare sharp losses. A mismatch means the rules are not doing what you think.
8. **Final out-of-sample gate. Once only.**
   - Before running: confirm code and parameters are frozen, and write the commit and fingerprint in the ledger.
   - Run the sealed date range one time, after costs, against the locked levels.
   - Report the result whatever it is. **No edit, no retry, no repair after this run.** A miss ends the idea.
9. **Write why the edge exists.** It must match the cause in the locked hypothesis. A new story fitted to a winner does not count. If you cannot name what stops others from trading the edge away, say so.

## Skills used
- `quant-mode` references: `core-standards.md`
- `work-ledger`
- `quant-scientific-validator` (testing standard)
- `delegate-coding-cursor` for any new test code, with unit tests
- `momentum-strategy-architect`, only for cross-sectional momentum or value-momentum ideas
- `self-review` playbook before the result is reported

## Verification gate
- Every test in steps 1 to 8 ran, or the report says which did not and why.
- Every result is judged against a level that was locked before it.
- The out-of-sample run happened exactly once, after the freeze, and the ledger shows it.
- The version count used in the luck tests equals the ledger's.

## Output
A table: test, how it was run, locked level, result, pass or fail. Then the out-of-sample result on its own line, the "why the edge exists" paragraph, known failure modes, the keep-drop decision, one next step, and the legend.
