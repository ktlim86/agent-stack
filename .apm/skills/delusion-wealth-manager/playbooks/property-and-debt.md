# Playbook: property and debt

Test whether the home and the debts leave the client able to sleep.

## When to use
The owner asks about property, HDB, mortgage, loan, or debt.

## Steps
1. Record property value, loan balance, rate, remaining term, and monthly payment, from client data. Mark gaps.
2. Record CPF OA used and the accrued interest if the client provides it. Explain the refund on sale.
3. List other debts by interest rate. Highest rate first.
4. Stress cases: rate +2 percentage points, income stop of 12 months, sale at a lower price. Look up TDSR/MSR live if a new loan is in view. Named field: `TDSR_MSR_CURRENT`.
5. Check that housing payments do not empty the emergency fund.
6. Do not recommend a specific loan product. A regulated mortgage advice step needs the appropriate licensed person.

## Skills used
- `work-ledger`, `simple-english`
- `references/cpf-knowledge.md`, `references/official-sources.md`

## Verification gate
- Debts are listed with rates or marked `gap`.
- CPF refund risk is explained if CPF was used.
- Stress cases are shown.
- No invented TDSR, stamp duty, or loan rate.

## Output
Debt table, housing cash-flow, stress cases, actions.
