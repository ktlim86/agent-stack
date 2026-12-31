# Playbook: market scan

Periodic research on protection products and on bank accounts and credit cards. It is meant to run on a schedule, for example quarterly, and on demand.

Every number is dated and sourced. Never invent a premium, earn rate, or fee. Never apply for a card, account, or policy. Never tell the client to cancel a policy before replacement cover is in force. A recommendation to buy, switch, or surrender a specific regulated product needs a Monetary Authority of Singapore (MAS) licensed representative.

## When to use
- The quarterly schedule fires.
- The owner asks for a market scan, a hospital-plan comparison, an insurance comparison, or a card and bank comparison.
- `periodic-review` asks for the scan.

## Before you start
Read the `overall_finance` sheet if the Google Sheets connector is connected: Wealth Protection, Financial Health, and Goals. If the connector is not connected, say so and use only figures the client supplied. Mark gaps. Run `playbooks/cpf-update.md` first so CPF and MediSave figures used in the scan are current.

## Part A. Protection scan

1. Re-check the Ministry of Health Integrated Shield Plan comparison, including the ward-class tables and lifetime-premium notes, and record the page date.
2. Use compareFIRST for term life, critical illness, and related life cover. Use insurer product summaries for riders, disability income, panel rules, and exclusions.
3. Build one comparison table. For each plan or policy type, show:
   - premium by age band, and how the premium changes over time
   - cash versus MediSave split, using the live MediSave withdrawal limits
   - panel and pre-authorisation
   - co-payment or co-insurance
   - claim limits
   - exclusions
   - waiting periods
4. Fit each row to the client's Wealth Protection tab: gap, overlap, or already covered. Do not invent a policy the sheet does not list.
5. Flag switching risks: new waiting periods, pre-existing condition exclusions, surrender loss, and underwriting.
6. Never advise cancelling current cover before replacement cover is in force.
7. Mark which next steps need a licensed representative.

Sources to re-check live:
- https://www.moh.gov.sg/managing-expenses/schemes-and-subsidies/integrated-shield-plans/comparision-of-integrated-shield-plans/
- https://www.comparefirst.sg/wap/homeEvent.action
- insurer product summaries, with the document date

## Part B. Bank and credit card scan

1. Read the client's actual spending categories from Financial Health. If a category has no amount, mark it `gap` and do not invent spend.
2. Compare Singapore credit cards and bank accounts on official bank pages, with the page date:
   - cashback or miles earn rate
   - caps
   - minimum spend
   - exclusions
   - annual fee and waiver
   - foreign-exchange fee
   - bonus-interest account conditions
3. For each product, show the dollars or miles per year it would give on the client's real spend, after caps, exclusions, and the annual fee. If a condition cannot be checked from the client's data, say the result is incomplete.
4. Warn about minimum-spend traps: spending more just to unlock a rate can cost more than the reward.
5. Warn about debt: a card balance that is not paid in full can wipe out the reward. Do not encourage borrowing to earn rewards.
6. Never apply for a card or account.

## Skills used
- `work-ledger`, `simple-english`, `deep-review`
- `playbooks/cpf-update.md`
- `references/healthcare-protection.md`, `references/regulation-and-honesty.md`, `references/overall-finance-sheet.md`
- Google Sheets connector, when connected

## Verification gate
- The scan says whether it ran on the quarterly schedule or on demand.
- `cpf-update` ran, or the report says why it could not.
- Every premium, earn rate, cap, and fee has a source and a date, or is marked unavailable.
- The protection table includes premium by age band, cash versus MediSave, panel and pre-authorisation, co-payment, claim limits, exclusions, and waiting periods.
- The fit to Wealth Protection uses the sheet or client figures, with gaps marked.
- Card and account results use the client's real spending categories.
- The report warns about minimum-spend traps and debt.
- Nothing was applied for, and no policy cancellation was advised before replacement cover is in force.
- Licensed-representative steps are flagged.

## Output
Two tables, the fit to the client's sheet, warnings, ranked next steps, sources with dates, and the legend.
