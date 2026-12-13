# Playbook: chart replay

Replay the rule on a few real charts. Mark each buy and sell. See the rough return. No full backtest code.

## Before you start
Do not start this playbook until `init` has run for this workspace: `env.md` and `README.md` exist, and the root has `spec/`, `research/`, `src/`, `tests/` and `backtests/`. If any is missing, stop, say so in one line, and run `playbooks/init.md` first. Then read `env.md` and `README.md` and continue.

## When to use
- **A manual look, when asked.** The owner wants to see whether the idea behaves the way the hypothesis says. It is optional and is not required before `quick-test`, which follows `paper-to-idea` directly.
- **After a backtest.** Something went wrong, or a result looks odd. Replay the trades behind it. `what-went-wrong` starts here.

## Inputs
- The rule, in words that can be applied without discretion: entry, exit, holding limit, and the fill timing.
- The universe and date range to draw charts from.
- Daily price data from the source named in the task (market data only).
- When triaging: the backtest's trade list.

## Rules
- **Charts are chosen by rule, not by hand.**
  - Before a backtest: pick a few tickers and a few dates at random from the universe, with a fixed random seed that you write in the report. Include at least one ticker and date range where you would expect the rule to struggle, and say why.
  - After a backtest: pick the best trades, the worst trades, the trades that differ from the spec, and a few at random. The same seed rule applies.
  - Write the selection rule down before you look at any chart. Do not drop a chart because it looks bad.
- **Returns are rough.** They come from a handful of trades with a simple cost, stated in the report. They are a sanity check only. They are **never** a pass mark for the idea and never go into a validation table.
- **Signals use only what was known at the time.** Decide on the close, fill on the next open (or the fill timing the rule states). Say which.
- **No full backtest code.** A short throwaway script that applies the rule to the chosen charts is fine. If the script grows, or will be reused, send it through `delegate-coding-cursor` with unit tests. Any script that is kept or reused follows `references/core-standards.md` (Code standard), and its results count only after its tests pass.

## Steps
1. **Write the selection rule and the seed.** Record them in the ledger first.
2. **Pull the data** for each chosen chart: prices, volume, and the split and dividend adjustment used. Note any gap.
3. **Apply the rule** bar by bar. Record each buy and each sell, with date, price and the reason the rule fired.
4. **Draw each chart.** Price line or candles, buy markers, sell markers, and the holding period shaded. Title each chart with ticker, dates and the rule. Add a SPY line over the same dates, or write SPY's return for the same dates beside the chart.
5. **Build the trade table.** One row per trade: ticker, buy date, buy price, sell date, sell price, days held, cost taken, rough return after cost. Add a total row per chart and one overall line. State the cost assumption and mark every return "rough".
6. **Look at it as a sceptic.** Check these on the charts:
   - Does each buy and sell happen where the rule says, and not on a bar the rule could not have known?
   - Any trade at a price outside that day's range, on a day with no data, or during a gap?
   - Do the trades look like the hypothesis (for example, a trend rule should hold winners)?
   - Is a large share of the return from one trade or one event?
   - Does the rule behave oddly around splits, halts or delistings?
7. **Write what you saw** in plain words: what matches the hypothesis, what does not, and what surprised you.
8. **Decide the next step:** continue with the idea (usually `quick-test`), fix the rule and replay again, or drop the idea. When triaging, name the suspected cause and pass it to `what-went-wrong`.

## Skills used
- `quant-mode` references: `core-standards.md`
- `work-ledger`
- `delegate-coding-cursor` (only if the script grows or is reused)
- `write-clean-codes` (only if the script grows or is reused)
- `deep-review` for step 6 when the result looks odd
- `simple-english` for the owner's summary

## Verification gate
- The selection rule and seed were written before the charts were drawn.
- Every marker on a chart appears in the trade table, and the other way round.
- Two or more trades were recomputed by hand from the raw prices and match.
- Every return is labelled rough and the cost assumption is stated.
- No sentence calls the result a pass, a win or proof.
- Code met the Code standard (tests passed before the run).

## Output
- A folder `replay/<date>-<slug>/` with one chart image per chart (`.png`), the trade table (`trades.csv` and in the report), and the throwaway script.
- A short report: task ID, rule, selection rule and seed, cost assumption, chart list, trade table, "what I saw", the sceptic's checks with yes or no, the decision and next step, and the legend.
- The report says in its first line: "Rough replay. Not a test result."
