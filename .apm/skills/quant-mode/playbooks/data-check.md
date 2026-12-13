# Playbook: data check

Vet a dataset or provider before anything depends on it.

## Before you start
Do not start this playbook until `init` has run for this workspace: `env.md` and `README.md` exist, and the root has `spec/`, `research/`, `src/`, `tests/` and `backtests/`. If any is missing, stop, say so in one line, and run `playbooks/init.md` first. Then read `env.md` and `README.md` and continue.

## When to use
A new dataset, provider, field or date range is about to be used, or an existing one changed.

## Inputs
- The dataset or provider, and what the idea needs from it: fields, tickers, dates, frequency.
- Access for market data only. Never use portfolio or trading access.

## Steps
1. **Coverage.** List tickers, date range and fields. Compare with what the idea needs. Say what is missing.
2. **Gaps and quality.** Missing days, duplicate rows, zero or negative prices, stale prices, outliers, and volume of zero. Count each and keep the list.
3. **Survivorship.** Are delisted, merged and bankrupt names included? Test with a few known examples. If they are missing, say how that biases results.
4. **Adjustments.** Are prices adjusted for splits and dividends? Check a few known split dates. Say which adjustment the data uses.
5. **Look-ahead and point-in-time correctness.** For every field, was the value known on its date? Check fundamentals (reported date versus period date), index membership (as of each date, not today's list), and any later-restated values. Fields that are not point-in-time are marked unsafe for backtests.
6. **Cross-check.** Compare a sample against a second source. Pull the same data twice and confirm it matches. Record differences and their size.
7. **Known limits.** Write what the data cannot do, for example no intraday data, no event dates, or a short history. Say which ideas the limits rule out.
8. **Integration test.** Through `delegate-coding-cursor`, have a test written that reads real data from the provider end to end and checks shape, dates, fields and a few known values. The test **must pass before any formal ideation or backtesting begins**. Keep it in the repository so it can be rerun. The test code follows `references/core-standards.md` (Code standard).
9. **Verdict.** Usable, usable with limits (list them), or not usable.

## Skills used
- `quant-mode` references: `core-standards.md`
- `work-ledger`
- `delegate-coding-cursor` for the integration test and unit tests
- `write-clean-codes` for all code
- `deep-review` on any surprising finding
- `simple-english` for the summary

## Verification gate
- Each of steps 1 to 7 has a result with a count or example, not just "looks fine".
- The integration test passed, and the ledger links to the run.
- The verdict lists every limit that affects the idea at hand.
- Code met the Code standard (tests passed before the run).

## Output
A data report: what was checked, results per step with counts, limits, the integration test link, the verdict, one next step, and the legend.

A quick look such as `chart-replay` may use the data before the integration test passes. Its report must then say the test has not passed yet.
