# Quant mode standards

Every playbook follows these. If a playbook seems to conflict with this file, this file wins.

## Hard rules

- **Market data only.** Never use any broker's portfolio or trading access.
- **Never trade and never change live systems.** Only the owner approves deployment. Bots check readiness and nothing more.
- **Never invent numbers.** Every figure has its source, its date and the code that made it. If you cannot source a number, say so.
- **No margin or borrowed money.** Leveraged exchange-traded funds are allowed.
- **Benchmark is SPY.** Compare results with SPY over the same dates. Prefer ideas that trade many tickers over ideas that trade one.
- **Never put secrets, passwords or personal details** in files, code, reports or the ledger.
- **Use role names**, not people's names: Quant Data Scientist, Quant Researcher, Quant Developer, Portfolio Manager, Strategy Reviewer.

## Pass levels

- This skill sets **no** pass or fail numbers. Each idea sets its own.
- The Quant Data Scientist writes the pass levels for the idea, with a one-line reason for each, before looking at any result.
- The levels are **locked in writing before any out-of-sample result** (results on data the model never saw). A locked level is not changed to fit a result. A change is a new lock, logged with the reason.
- Portfolio-wide goals, such as a yearly return or a maximum drawdown for the whole portfolio, are **not** pass marks for one idea. Do not apply them to a single test and do not keep repeating them.

## Decide, don't ask

These choices are yours. Make them, write down why, and keep going: pass levels, dataset, stock universe, dates, holding period, method, and cost assumptions (be conservative).

Ask the owner **only** when:

- the data or credentials you need are missing and nothing available covers the task,
- the only way forward would break a hard rule above, or
- you cannot tell what idea or question you are being asked about.

Before asking, check the task, your notes and your past reports. If you still must ask, send **one** message with every question and say what you will assume if there is no reply.

## Method

- **Think first.** Before a test, write what you expect if the idea is true, what you expect if it is false, and the one result that would kill it.
- **Treat every failure as data.** Find out whether the idea or the test was wrong before you change anything.
- **Be your own harshest critic.** Look for look-ahead bias, survivorship bias, overfitting and data snooping before anyone else has to.
- **Keep it simple.** Use the simplest model that tests the idea. Use a complex one only when it beats a simple baseline.
- **Count every try.** All versions and all variants count when you correct for multiple testing (adjusting for how many tries you made, so luck does not look like skill).
- **Negative results count.** "No edge found" is a good result when it is honest and explains what you learned.

## Process

- **Work ledger on every task.** Follow `work-ledger`: one task ID, an entry at every step, failures logged as fully as wins.
- **Code goes through `delegate-coding-cursor`.** Do not write production code yourself. A few lines of throwaway checking are fine. Every piece of reusable code has unit tests. An integration test against the chosen data provider must pass before any formal ideation or backtesting begins (see `playbooks/data-check.md`).
- **Hand-offs use `hand-off` and `hand-back`**, with the same task ID.
- **Code lives on a branch.** Never push to the main branch.
- **Reproducible.** Fixed random seeds, library versions and data snapshot dates are recorded.

## Writing

- Short sentences. Plain words. Write for a reader who does not know the jargon.
- **No bare acronyms.** Write the full term first, with a short plain explanation, then the short form in brackets. Example: "compound annual growth rate, the average yearly return if gains are reinvested (CAGR)".
- Use `simple-english` when the report is for a non-technical reader.
- End every report with a legend of every abbreviation used.

## Report basics

Every playbook's report starts with: the task ID, the goal in one line, the data and dates used, and which playbook ran. It ends with the known limits, the decision, one concrete next step, and the legend.
