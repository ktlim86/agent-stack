# Playbook: validate

The full test battery for an idea that survived the quick test and iterations. Each test below says how to run it.

## Before you start
Do not start this playbook until `init` has run for this workspace: `env.md` and `README.md` exist, and the root has `spec/`, `research/`, `src/`, `tests/` and `backtests/`. If any is missing, stop, say so in one line, and run `playbooks/init.md` first. Then read `env.md` and `README.md` and continue.

## When to use
An idea passed its locked levels in `quick-test` or `iterate` and is a candidate for a spec.

## Inputs
- The frozen code and frozen parameters (record the commit and a fingerprint of the parameters).
- The plan file with the locked pass levels and reasons, the sealed out-of-sample dates, and the version count.
- The data check report.

## Steps
Pass levels for every test below come from the locked plan. This playbook sets none. Record each result in the ledger with the seed and data snapshot date. Follow **Start small, always** in `references/core-standards.md` before each full run.

1. **In-sample.** Run the final rules on the training range, after costs. Compare with the baseline and SPY. Purpose: confirm the rules do what the thinking note said. A good in-sample result is not evidence of an edge.
2. **Walk-forward.** Fit on one window, test on the next unseen window, then roll forward until the data ends. Purge and embargo the boundary so no information leaks. Report every window and the combined result. One strong window carrying the rest is a warning.
3. **Parameter sensitivity.** For each main parameter (lookback, threshold, stop), move it up and down in steps set in the plan. Lay the results out in a grid or line. **Sensitivity chart:** draw a heatmap when two parameters are varied together, and a line chart when one parameter is varied. Mark the real chosen value on the chart. A broad region of similar results is a plateau and is good. A single spike with poor neighbours is overfitting.
4. **Luck tests.**
   - **Permutation test:** shuffle the signal against the returns many times, keep everything else, and rerun. Report the share of shuffled runs that did as well or better.
   - **Random-entry baseline:** random entries with the same number of trades and the same holding time. Same report.
   - **Coin-flip test:** a seeded coin flip decides each entry (long or flat), with the same number of trades, the same holding time and the same exposure as the strategy. Run it for many paths (the count is set in the plan). Report the share of coin-flip paths that did as well or better.
   - **Luck chart:** draw one histogram for each luck test (permutation, random-entry, coin-flip) of the random results' final return, or their Sharpe ratio, as set in the plan. Add a vertical line at the strategy's real result, and write on the chart the share of random runs that beat it. Save the charts as image files under `backtests/`, with the seed and the data snapshot date in the caption.
   - **Deflated Sharpe ratio** (a return-to-risk score adjusted for how many versions you tried): use the full version count from the ledger.
5. **Monte Carlo.** Reshuffle the order of trades, and resample trades with replacement, for many paths (the count is set in the plan). Report the spread of final return and of the worst drawdown, not only the average. **Monte Carlo charts:** draw an equity fan (percentile bands of the resampled equity paths, with the real path overlaid) and a histogram of the worst drawdowns. Save them under `backtests/` with the seed and data snapshot date in the caption.
6. **Stress tests.** Run each and report the change:
   - Raise costs and slippage by the amount set in the plan.
   - Delay every fill by one bar.
   - Fill stops at the worse price.
   - Run inside the crisis windows named in the plan.
   - Split by regime: rising, falling, quiet and stressed markets.
   - **Drawdown and tail risk.** A high Sharpe ratio (return compared with how much it swings) can hide crash risk, especially in mean-reversion or short-volatility ideas. Report the maximum drawdown, the tail losses (the worst trades and the worst periods) and the recovery time after each large drawdown, and judge them against the levels in the locked plan.
   - **No manual overrides.** Run the model signals exactly as the rules give them. Do not add, drop or change a trade by hand during a backtest or in live trading. Any manual override makes the statistical validation invalid.
7. **Archetype check.** The numbers should fit the idea's type. A trend rule should show a lower win rate and a few large winners. A mean-reversion rule should show a higher win rate and rare sharp losses. A mismatch means the rules are not doing what you think.
8. **Final out-of-sample gate. Once only.**
   - Before running: confirm code and parameters are frozen, and write the commit and fingerprint in the ledger.
   - Run the sealed date range one time, after costs, against the locked levels.
   - Report the result whatever it is. **No edit, no retry, no repair after this run.** A miss ends the idea.
9. **Write why the edge exists.** If the locked hypothesis named a verified cause, this paragraph must match that cause. If the locked hypothesis was labelled an unexplained empirical anomaly, keep that label. A new story fitted to a winner does not count. If you cannot name what stops others from trading the edge away, say so.

Any new test code, including the code that draws the charts, follows `references/core-standards.md` (Code standard).

## Skills used
- `quant-mode` references: `core-standards.md`
- `work-ledger`
- `quant-mode` `references/core-standards.md` (the testing standard for this playbook) and the steps in `playbooks/validate.md`
- `delegate-coding-cursor` for any new test code, with unit tests
- `write-clean-codes` for any new test code
- `momentum-strategy-architect`, only for cross-sectional momentum or value-momentum ideas
- `self-review` playbook before the result is reported

## Verification gate
- Every test in steps 1 to 8 ran, or the report says which did not and why.
- Drawdown, tail losses and recovery time are reported, whatever the Sharpe ratio.
- No trade was added, dropped or changed by hand.
- Every result is judged against a level that was locked before it.
- The out-of-sample run happened exactly once, after the freeze, and the ledger shows it.
- The version count used in the luck tests equals the ledger's.
- The luck, Monte Carlo and sensitivity charts were produced and are in the report.
- The small step passed before the full run.
- Code met the Code standard (tests passed before the run).

## Output
A table: test, how it was run, locked level, result, pass or fail. Then the charts (luck histograms, Monte Carlo fan and drawdown histogram, sensitivity heatmap), each with a one-line plain reading, the out-of-sample result on its own line, the "why the edge exists" paragraph, known failure modes, the keep-drop decision, one next step, and the legend.
