# Playbook: cash-flow tracking

Track income and expenses for a period. Input comes from whatever the host provides: a bank or finance connector, a spreadsheet, a CSV, or the client typing the list. Never invent a transaction. Mark gaps.

This playbook is generic. It stores no personal holdings in this public repository.

## When to use
The owner asks to track spending, update the monthly cash flow, check the savings rate, or feed `monthly-review`.

## Inputs
- The period, usually one calendar month.
- The source the host provides. Record the source name and the date range actually received.
- Last month's totals and the budget, if they exist. If they do not, say so.

## Steps
1. **Name the source.** Connector, spreadsheet, CSV, or typed list. If the host provides nothing, stop and ask once for the source. Do not invent rows.
2. **Ingest only real rows.** Each row needs a date, amount, direction (in or out), and a description or category. Drop nothing silently. If a row is incomplete, keep it in a `gaps` list.
3. **Categorise.** Use the client's categories if they have them. Otherwise use: income, housing, food, transport, insurance, debt, healthcare, dependants, tax, savings and investments, CPF cash top-up, other. A row that cannot be categorised stays `uncategorised`.
4. **Monthly totals.** Income, essential spending, discretionary spending, debt payments, savings. Show the count of rows used and the count of gaps.
5. **Savings rate.** (Income − spending) ÷ income, when income is greater than zero. If income is zero or missing, mark `gap`. Do not treat a transfer between the client's own accounts as income or spending.
6. **Emergency-fund months.** Liquid cash outside CPF ÷ essential monthly spending. If either input is missing, mark `gap`.
7. **Trend.** Compare with last month and with the budget, category by category. If last month or the budget is missing, say "no comparison" rather than inventing a baseline.
8. **Flag.** A savings rate that fell, a category over budget, or emergency-fund months below the target in `env.md`.
9. **Write** the month's totals to `reviews/` or the cash-flow file named in `env.md`. No account numbers.

## Skills used
- `work-ledger`, `simple-english`
- `references/core-standards.md`

## Verification gate
- The source and date range are named.
- No transaction was invented.
- Gaps and uncategorised rows are listed.
- Savings rate, emergency-fund months, and both trend comparisons are shown or marked `gap` / "no comparison".
- Own-account transfers are not counted as income or spending.

## Output
A one-page cash-flow note: source, totals by category, savings rate, emergency-fund months, trend vs last month, trend vs budget, gaps, and one action.
