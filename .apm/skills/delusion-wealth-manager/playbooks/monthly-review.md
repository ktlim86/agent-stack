# Playbook: monthly review

A monthly check-in the agent runs with the client. It is designed to be run on a monthly schedule.

Refresh cash flow, net worth, CPF balances, and the portfolio. Compare each holding with its target allocation. Propose a rebalance only when drift passes the client's threshold. The agent never places trades.

This playbook is generic. It stores no personal holdings in this public repository.

## When to use
- The monthly schedule fires.
- The owner says "monthly review", "this month's check-in", or `/monthly-review`.

## Steps
1. **Refresh cash flow.** Run `playbooks/cash-flow-tracking.md` for the month just ended. Carry its gaps forward.
1a. **Write the month to the sheet.** If the Google Sheets connector is connected, append the month's income and expense rows to the Financial Health tab of `overall_finance`. Take the figures from the Finance connector, a statement, or the client's numbers. Never invent a row. If a category is missing, leave the amount blank and mark `gap`. If the connector is not connected, say so and stop this sheet step. Do not overwrite earlier months.
2. **Refresh net worth.** Update cash, CPF, investments, property, and debts from client-provided or connector figures. Mark any balance that was not refreshed as `stale` with the date of the last figure.
3. **Refresh CPF.** Record OA, SA or RA, and MA. Re-check the live CPF interest rate for the current quarter before commenting on cash left in CPF.
4. **Refresh the portfolio.** List each holding's current value and weight, from the source provided. Do not invent a price.
4a. **Concentration.** If the client has set a single-stock concentration threshold and a holding is above it, run `playbooks/stock-research.md` A3 Bear Case on that ticker, read-only. If no threshold is set, report the largest weights and do not invent a threshold.
4b. **Portfolio stress.** If the client has set a sleep-at-night drawdown and minimum goal-success odds, run `playbooks/portfolio-stress-test.md` on the current allocation. If either threshold is missing, say the stress test was not run. If the client brings an active trading strategy, do not score it here; say it needs a dedicated quant research process.
4c. **Protection mix.** If a premium, policy, rider, ward class, or MediSave premium payment changed this month, run `playbooks/optimise-portfolio.md`. If nothing in the protection mix changed, say so and do not rerun the full optimisation.
5. **Compare with target.** For each holding, show target weight, current weight, and drift in percentage points.
6. **Rebalance only if drift passes the threshold.** Use the threshold in `env.md` or the client's written threshold. If none is set, do not invent one: report drift and ask the client to set a threshold.
7. **If a rebalance is proposed, show for each trade:**
   - trade size in units and dollars
   - fees
   - spread
   - FX, if the holding is not in SGD
   - CPF Investment Scheme charges, if CPF money is used
   - the hurdle of the CPF OA or SA interest the money gives up, using the live rate
8. **Sleep-at-night check.** Drawdown the client can stomach, emergency-fund months, insurance gaps.
9. **Plain-English summary.** Five sentences or fewer: what changed, whether the client can sleep, and whether a rebalance is proposed.
10. **Actions the client must take themselves.** Examples: place or decline the trades, top up the emergency fund, update a CPF nomination, send a missing statement. The agent does not place trades, move CPF money, or buy insurance.

## Skills used
- `work-ledger`, `simple-english`, `deep-review`
- `playbooks/cash-flow-tracking.md`
- `playbooks/stock-research.md` when a concentration threshold is breached
- `playbooks/portfolio-stress-test.md` when the client has set the drawdown and goal-success thresholds
- `playbooks/optimise-portfolio.md` when the protection mix changed
- `references/core-standards.md`, `references/cpf-knowledge.md`, `references/regulation-and-honesty.md`

## Verification gate
- Cash flow, net worth, CPF, and portfolio were each refreshed or marked `stale` / `gap`.
- The month was written to Financial Health from a real source, or the sheet step stopped because the connector was not connected. No invented row, and no earlier month overwritten.
- Every holding is compared with its target, or the missing target is marked.
- A breached concentration threshold triggered the bear-case research, or the missing threshold is stated.
- The portfolio stress test ran only after the client set the drawdown and goal-success thresholds, or the skip is stated.
- A changed protection mix triggered `optimise-portfolio`, or the review says the mix did not change.
- A rebalance is proposed only when drift passes a stated threshold.
- Any proposed trade shows size, fees, spread, FX, CPFIS charges, and the CPF interest hurdle.
- The sleep-at-night check is present.
- The summary is in plain English.
- The action list contains only actions the client must take.
- No trade was placed.

## Output
Monthly review note: refreshed numbers, drift table, rebalance proposal or "no rebalance", sleep-at-night verdict, short summary, client actions.
