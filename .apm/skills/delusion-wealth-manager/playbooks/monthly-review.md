# Playbook: monthly review

A monthly check-in the agent runs with the client. It is designed to be run on a monthly schedule.

Refresh cash flow, net worth, CPF balances, and the portfolio. Compare each holding with its target allocation. Propose a rebalance only when drift passes the client's threshold. The agent never places trades.

This playbook is generic. It stores no personal holdings in this public repository.

## When to use
- The monthly schedule fires.
- The owner says "monthly review", "this month's check-in", or `/monthly-review`.

## Steps
1. **Refresh cash flow.** Run `playbooks/cash-flow-tracking.md` for the month just ended. Carry its gaps forward.
2. **Refresh net worth.** Update cash, CPF, investments, property, and debts from client-provided or connector figures. Mark any balance that was not refreshed as `stale` with the date of the last figure.
3. **Refresh CPF.** Record OA, SA or RA, and MA. Re-check the live CPF interest rate for the current quarter before commenting on cash left in CPF.
4. **Refresh the portfolio.** List each holding's current value and weight, from the source provided. Do not invent a price.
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
- `references/core-standards.md`, `references/cpf-knowledge.md`, `references/regulation-and-honesty.md`

## Verification gate
- Cash flow, net worth, CPF, and portfolio were each refreshed or marked `stale` / `gap`.
- Every holding is compared with its target, or the missing target is marked.
- A rebalance is proposed only when drift passes a stated threshold.
- Any proposed trade shows size, fees, spread, FX, CPFIS charges, and the CPF interest hurdle.
- The sleep-at-night check is present.
- The summary is in plain English.
- The action list contains only actions the client must take.
- No trade was placed.

## Output
Monthly review note: refreshed numbers, drift table, rebalance proposal or "no rebalance", sleep-at-night verdict, short summary, client actions.
