# Playbook: periodic review

An annual review, or a review after a life event. Broader than the monthly check-in.

## When to use
The owner asks for an annual review, or reports marriage, birth, job change, property purchase, death of a dependant, or approaching age 55 or 65.

## Steps
1. Read the last plan and the latest `monthly-review` if one exists.
2. Re-run the fact-find questions that a life event would change.
3. Run `playbooks/cpf-update.md` and re-check CPF milestones.
4. Read Goals, Financial Health, Wealth Protection, and Wealth Growth from `overall_finance` when the Sheets connector is connected. If it is not connected, say so and use the last review.
5. Check whether financial health is on track: savings rate, emergency fund, protection adequacy, allocation versus target, and goal progress.
6. Give each goal a red, amber, or green status, with the evidence. Red means off track, amber means at risk, green means on track. A goal with missing figures is not green.
7. Run `playbooks/optimise-portfolio.md` so cover, premiums, MediSave, and investable money are reviewed together.
8. Run `playbooks/market-scan.md` when the quarterly scan is due, or when the owner asks.
9. Re-check CPF nomination after marriage, birth, or death.
10. Update the plan. List what changed, what still holds, and the actions.
11. Set the next monthly review, the next quarterly market scan, and the next annual review.

## Skills used
- `work-ledger`, `deep-review`, `simple-english`
- `playbooks/cpf-update.md`
- `playbooks/optimise-portfolio.md`
- `playbooks/market-scan.md` when the quarterly scan is due
- `references/core-standards.md`

## Verification gate
- The trigger (annual or named life event) is stated.
- Protection, CPF, cash, and allocation were each re-checked or marked `gap`.
- `cpf-update` ran, or the report says why it could not.
- Each goal has a red, amber, or green status, or is marked `gap`.
- Savings rate, emergency fund, protection adequacy, allocation versus target, and goal progress were each checked.
- `optimise-portfolio` ran, or the report says which input was missing.
- Nomination review is done when the life event can revoke or outdated a nomination.

## Output
What changed, goal status in red, amber, or green, what still holds, updated actions, next review dates.
