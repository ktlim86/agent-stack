# Playbook: portfolio stress test

Stress-test the client's proposed portfolio and plan. This is a wealth-plan test, not a trading-strategy backtest. The agent does not place trades or change live systems.

## When to use
- The client has a proposed allocation or retirement plan and wants to know whether it can survive a bad path.
- `investment-portfolio`, `retirement-decumulation`, or `monthly-review` needs a downside case.
- The owner asks for a stress test, a Monte Carlo check, or "what if markets fall".

## Thresholds come from the client
Before the first test, the client sets:
- the sleep-at-night drawdown: the fall in portfolio value the client can live through without abandoning the plan
- the minimum goal-success odds: the chance, across simulated paths, that the named goal is still met

Never assume either value. If one is missing, ask once and stop. Do not invent it.

## Tests
Run every test that applies. A test that cannot run is marked DID NOT RUN, with the reason.

1. **Monte Carlo worst-case drawdown.** Resample or simulate paths and report the 95th percentile maximum drawdown, meaning the bad-path fall, not the average fall. PASS only if it is within the client's sleep-at-night drawdown.
2. **Low-percentile return floor.** Report a low-percentile outcome the client has named, such as the 5th percentile annualised return or the 5th percentile ending wealth. PASS only against the client's floor.
3. **Goal success probability.** Using the client's goal amount, date, contributions, and spending, report the share of paths that meet the goal. PASS only if that share is at least the client's minimum goal-success odds.
4. **Historical crisis replay.** Apply the proposed allocation to 2008, 2020, and 2022, using a documented data source. Report the drawdown in each window. If a window is outside the available history, mark that window DID NOT RUN.
5. **Cost shock.** Double the fees used in the plan, including fund expense ratios and platform fees. Report the effect on goal success and on ending wealth.
6. **Sequence-of-returns risk.** If retirement or withdrawals start within 10 years, test a poor-return stretch in the first years of withdrawals. Report whether the plan still funds the spending floor.
7. **Emergency-fund and insurance shocks.** Test a job loss lasting the number of months the client names, and a hospital bill the client names or that the protection playbook has already sized. PASS only if cash outside CPF and insurance cover the shock without selling the long-term portfolio at the bottom.
8. **Interest-rate and currency shocks.** Raise the mortgage or debt rate by the amount the client names, and move the foreign-currency holdings by the amount the client names. If the client names no size, ask. Do not invent the shock.

## Active trading strategies
Walk-forward efficiency, parameter sensitivity, out-of-sample Sharpe ratio, and minimum trade count are trading-strategy tests. They do not belong in this wealth-plan test.

If the client brings an active trading strategy, do not judge it inside this playbook. Say that it needs a dedicated quant research process, with its own locked pass levels, and stop. Do not invent those trading thresholds here.

## How to work
- Use one documented data source. Record the source, the date range, the seed, the number of paths or runs, and the command or method.
- Show each test, the client's threshold, the result, and PASS, FAIL, or DID NOT RUN.
- Give one overall verdict: PASS only if every test that ran passed and no required test was skipped without a recorded reason.
- Grill the result. Flag anything that looks too good, depends on one period, or ignores fees, tax, or CPF rules.
- Compare the stress drawdown with the sleep-at-night check.

## Report
A table: test, threshold, result, verdict.
Then: overall verdict, fragile points, the reproducibility record, and the sleep-at-night verdict.
Define each technical term on first use. Example: Monte Carlo means many simulated paths, not one forecast.

## Rules
- Never invent a number, a threshold, or a path result. If a test did not run, say so.
- Ask when data, access, or a threshold is missing.
- Never place a trade or change a live system.

## Skills used
- `work-ledger`, `simple-english`, `deep-review`
- `references/core-standards.md`, `references/certification-syllabus.md`

## Verification gate
- The sleep-at-night drawdown and the minimum goal-success odds came from the client.
- Each applicable test has a result or a DID NOT RUN reason.
- Crisis replays name the data source and the three windows, or say which window could not run.
- An active trading strategy was handed off, not scored with trading-only tests inside this playbook.
- The report has a PASS or FAIL line per test and one overall verdict.
- No trade was placed.
