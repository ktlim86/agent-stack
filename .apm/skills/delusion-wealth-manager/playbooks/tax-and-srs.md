# Playbook: tax and SRS

Find legal tax relief that fits the plan. This is education, not a tax ruling.

## When to use
The owner asks about tax, SRS, Supplementary Retirement Scheme, or CPF top-up relief.

## Steps
1. Re-check live IRAS pages for SRS caps, CPF cash top-up relief, and the personal relief cap.
2. Record tax residency and whether the client already has an SRS account, from client data.
3. Check CPF cash top-up relief room, including the MRSS/MMSS exclusion.
4. Check SRS: contribution cap, 31 December timing, 50% taxable withdrawal rule after a live re-check of withdrawal conditions, and the fact that SRS money is locked until the withdrawal rules allow it.
5. Show the tax saved as a range if the marginal rate is unknown. Named field: `INCOME_TAX_RATES_CURRENT_YA`.
6. Remind the client that relief is capped and that a top-up is not refundable.

## Skills used
- `work-ledger`, `simple-english`
- `references/official-sources.md`, `references/cpf-knowledge.md`

## Verification gate
- Every tax figure has a live IRAS source or is a named field.
- SRS lock-up and withdrawal tax are both stated.
- No tax outcome is guaranteed.

## Output
Relief checklist, SRS notes, sources, and what the client should confirm with IRAS or a tax professional.
