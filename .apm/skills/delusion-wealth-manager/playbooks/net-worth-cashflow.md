# Playbook: net worth and cash flow

Build the baseline: what the client owns, what the client owes, and whether each month leaves a surplus.

## When to use
The owner asks for net worth, cash flow, a baseline, or "where does the money go".

## Steps
1. Read the fact-find. If it is missing, run `client-discovery` first.
2. List assets: cash, CPF OA / SA / MA / RA as applicable, investments, property, SRS, business interests. Use client-provided figures only. Mark missing balances as `gap`.
3. List liabilities: mortgage, car loan, education loan, credit cards, personal loans, with rate and remaining term if known.
4. Net worth = assets minus liabilities. Show CPF and non-CPF separately. CPF is not free cash.
5. Monthly cash flow: income, essential spending, debt payments, insurance premiums, savings. Use `cash-flow-tracking` if a transaction list exists.
6. Emergency-fund months = liquid cash outside CPF ÷ essential monthly spending. If spending is unknown, mark `gap`.
7. Stress case: income stops for 12 months. Does the emergency fund and insurance cover it?

## Skills used
- `work-ledger`, `simple-english`
- `playbooks/cash-flow-tracking.md` when transactions are available
- `references/core-standards.md`

## Verification gate
- Every figure is sourced from the client, a statement, or marked `gap`.
- CPF is not counted as spendable cash.
- Emergency-fund months are shown or marked `gap`.
- The 12-month income-stop stress case is shown.

## Output
Balance sheet, cash-flow surplus or deficit, emergency-fund months, gaps, and the next playbook.
