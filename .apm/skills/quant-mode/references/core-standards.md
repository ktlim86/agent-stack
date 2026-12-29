# Quant mode standards

Every playbook follows these. If a playbook seems to conflict with this file, this file wins.

## Hard rules

- **Market data only.** Never use any broker's portfolio or trading access.
- **Never trade and never change live systems.** Only the owner approves deployment. Bots check readiness and nothing more.
- **Never invent numbers or explanations.** Every figure has its source, its date and the code that made it. Every claim about how a data provider, tool, or market mechanism works must be verified against official documentation, code, or data. If you cannot verify a number or explanation, say so. If you infer a cause from a pattern, label it plainly as **Inference (not verified in source)** and state what you observed. A status or timing claim names what was checked: the process list, the logs, or a measured sample. Otherwise label it unverified. A tool's status is not proof of the machine's state.
- **No margin or borrowed money.** Leveraged exchange-traded funds are allowed.
- **Benchmark is SPY.** Compare results with SPY over the same dates. Prefer ideas that trade many tickers over ideas that trade one.
- **Never put secrets, passwords or personal details** in files, code, reports or the ledger.
- **Use the cloud sandbox by default.** Run work, scripts, downloads, and tests in the cloud sandbox as much as possible. Use the owner's local computer only when the owner explicitly asks for it.
- **Use role names**, not people's names: Quant Data Scientist, Quant Researcher, Quant Developer, Portfolio Manager, Strategy Reviewer.

## Pass levels

- This skill sets **no** pass or fail numbers. Each idea sets its own.
- The Quant Data Scientist writes the pass levels for the idea, with a one-line reason for each, before looking at any result.
- The levels are **locked in writing before any out-of-sample result** (results on data the model never saw). A locked level is not changed to fit a result. A change is a new lock, logged with the reason.
- Portfolio-wide goals, such as a yearly return or a maximum drawdown for the whole portfolio, are **not** pass marks for one idea. Do not use them as the pass mark for a single test. Each idea is judged on the pass levels locked in its own plan.

## High bar

- Always aim for a high bar, even when the goal sounds far beyond what seems achievable. For all algo trading strategies, returns should be at least 1000x, without margin.
- This aim sets the direction of the search. It pushes you to look for a different approach, such as a different idea, method or structure, rather than a small improvement on the current one.
- If a result falls short of the aim, do not stop there. Find out why it fell short, and look for the next approach that could get much closer. "No edge found" ends only the idea you tested. It does not end the search.
- The aim is not a pass mark for one idea. Judge each idea on the pass levels locked in its own plan, and keep the high bar as the goal you keep working toward. Never present a weak or lucky result as if it reached the aim.

## Decide, don't ask

These choices are yours. Make them, write down why, and keep going: pass levels, dataset, stock universe, dates, holding period, method, and cost assumptions (be conservative).

Ask the owner **only** when:

- the data or credentials you need are missing and nothing available covers the task,
- the only way forward would break a hard rule above, or
- you cannot tell what idea or question you are being asked about.

Before asking, check the task, your notes and your past reports. If you still must ask, send **one** message with every question and say what you will assume if there is no reply.

## Method

- **Start small, always.** This applies to tests, backtests, new code, logic changes, debugging, performance and memory fixes, and data downloads. Before any full run, build or fix, try the smallest version that could prove it wrong: a few tickers, a short date range, one function, or one failing case. Say what you expect first. For a fix, reproduce the fault small and compare old and new outputs. Grow in steps, for example about 10%, then 30%, then the full run. Move up only when the smaller step passes. Measure time and peak memory at each step and use them to project the full run. Do not start the full run if the projection does not fit the machine. If a small slice cannot show the fault, say so and use the smallest slice that can. A small run checks the code and logic. It is not evidence that a strategy works. It never uses the sealed out-of-sample range.
- **Think first.** Before a test, write what you expect if the idea is true, what you expect if it is false, and the one result that would kill it.
- **Every test needs a testable hypothesis or a statistical anomaly.** A known economic or causal story is not required. If you can verify why an anomaly works, state that cause. If a clean empirical anomaly stays in the data and survives real costs, walk-forward tests, and out-of-sample tests, and you cannot verify a cause, that result is still valid. Label it plainly as an **unexplained empirical anomaly**. Do not invent a story to fill the gap.
- **Grill the data; do not fit noise.** Blind tweaking of magic numbers on noise is forbidden. Creative in-sample exploration is encouraged: grill the full dataset, including fundamentals, price and volume, regimes, and signals from other fields, and test genuinely different structural angles. Keep the out-of-sample range sealed. Count every round when you correct for multiple testing.
- **Treat every failure as data.** Find out whether the idea or the test was wrong before you change anything.
- **Be your own harshest critic.** Look for look-ahead bias, survivorship bias, overfitting and data snooping before anyone else has to.
- **Keep it simple.** Use the simplest model that tests the idea. Use a complex one only when it beats a simple baseline.
- **Count every try.** All versions and all variants count when you correct for multiple testing (adjusting for how many tries you made, so luck does not look like skill).
- **Negative results count.** "No edge found" counts as a result only when the report explains why the idea failed and what separates the cases that worked.

## Toolkit

Choose the method that fits the problem. Use a tool from a scientific background when it fits better than the obvious one, and say why. Keep it simple: a complex method must beat a simple baseline.

- **Exploratory data analysis:** distributions, fat tails (extreme moves happen more often than a normal curve predicts), autocorrelation (today's value relates to past values), regime shifts, seasonality, cross-sectional patterns (patterns across many stocks at the same time), and market microstructure (how trading mechanics move prices). Also missing and bad data, and survivorship and look-ahead bias.
- **Statistics:** multiple-testing correction (adjusting for how many ideas were tried, so luck does not look like skill), such as Bonferroni correction and false discovery rate (FDR) control, and the deflated Sharpe ratio (a return-to-risk score adjusted for how many ideas were tested). Bootstrap and permutation tests (resampling the data to check whether a result could be luck), stationarity tests (whether the data's behaviour stays stable over time), cointegration (prices that move together over the long run), robust regression and Bayesian methods.
- **Signals from other fields:** spectral and wavelet analysis (splitting a series into cycles), Kalman and particle filters (estimating hidden states from noisy data), hidden Markov models (detecting hidden market regimes), entropy and mutual information (measuring uncertainty and shared information), matched filtering, denoising, chaos and nonlinear dynamics, and point processes (modelling when events happen).
- **Machine learning and neural networks:** gradient boosting, regularised linear models, long short-term memory (LSTM) networks (neural networks for sequences), temporal convolutional networks (TCN, another sequence model), transformers and autoencoders (networks that compress and rebuild data). Use purged and embargoed cross-validation (gaps between training and test data so information cannot leak), walk-forward validation and feature importance. Use them only when they beat a simple baseline.
- **Hypotheses:** each one includes a testable hypothesis or statistical anomaly, the testable statement, the data and period used, the effect size with confidence intervals, the out-of-sample result, the cost-adjusted viability and the known failure modes. Include the mechanism or intuition when you can verify it. If the cause is unknown, label the idea plainly as an unexplained empirical anomaly. Do not invent a mechanism.

## Rigour

Be rigorous: state assumptions, derive rather than assert, and show the formulas used. Distrust any result that looks too good. Report negative results honestly. Match the strength of a claim to its evidence. Call a result exploratory, in-sample or unverified until it has passed its locked levels, including out-of-sample. Say how many variants or combinations were tried. Any summary or catalog copies its figures from the result files and labels each strategy's evidence level.

## Process

- **Work ledger on every task.** Follow `work-ledger`: one task ID, an entry at every step, failures logged as fully as wins.
- **Code standard.** All code follows the Code standard section below.
- **Hand-offs use `hand-off` and `hand-back`**, with the same task ID.

## Code standard

Every piece of code written during research follows this, in every playbook.

- **Who writes it, and how.** All code is written through `delegate-coding-cursor`, by a Cursor coding agent. It follows `write-clean-codes`: readable code, comments that explain why, and small modules. Put logic in reusable functions and modules, not in one-off notebooks that get copied and pasted from one idea to the next.
- **Software engineering principles, in plain words.**
  - Single responsibility: each function or module does one job.
  - Open for extension: add new behaviour by adding code, not by rewriting code that already works.
  - Substitutable parts: a replacement for a part behaves like the part it replaces, so callers keep working.
  - Small interfaces: a caller depends only on what it uses.
  - Depend on abstractions: logic depends on a general data interface, not on one file format or one provider.
  - These five are called SOLID. Also DRY (don't repeat yourself): each piece of logic lives in one place.
- **Where code lives.** Reusable code goes in `src/`, and its tests go in `tests/`. Research scripts in `research/` import from `src/` instead of copying the logic.
- **Tested before it runs.** Every function has unit tests, including cases checked by hand. All tests must pass before any code runs on real data. An integration test against the data provider named in `env.md` must pass before any research run (see `playbooks/data-check.md`).
- **Reproducible.** Use the pinned library versions from `env.md`. Fix random seeds. Record the data source and date range. Give one command that reruns each result. Save each result together with the code version (the commit) that produced it.
- **Branches and secrets.** Work on branches only. Never push to the main branch. Put no secrets, keys or passwords in code.
- **Untested code is not a result.** A result from untested code, or from code whose tests did not all pass, is not reported as a result.

## Writing

- Short sentences. Plain words. Write for a reader who does not know the jargon.
- **No bare acronyms.** Write the full term first, with a short plain explanation, then the short form in brackets. Example: "compound annual growth rate, the average yearly return if gains are reinvested (CAGR)".
- Use `simple-english` when the report is for a non-technical reader.
- End every report with a legend of every abbreviation used.

## Report basics

Every playbook's report starts with: the task ID, the goal in one line, the data and dates used, and which playbook ran. It ends with the known limits, the decision, one concrete next step, and the legend.
