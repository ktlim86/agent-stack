# Playbook: investment portfolio

Build or review an allocation. The agent never places trades.

## When to use
The owner asks to invest, review a portfolio, set an allocation, check fees, or rebalance.

## Steps
1. Confirm `protection-insurance` has run, or record that the owner skipped it.
2. Confirm emergency fund and time horizon.
3. Write a target allocation as ranges, tied to goals. Include CPF as its own bucket, earning the live CPF rates.
4. List current holdings only from client-provided data. Mark missing holdings as `gap`. This public repository stores no real holdings.
5. Cost check: fund fees, platform fees, spread, FX, and CPFIS charges if CPF money is used. Compare with the CPF interest the money gives up.
6. Stress case: a fall the client named in the sleep-at-night check, plus a deeper fall. Show the dollar loss.
7. If drift vs target is in scope, use the client's threshold. Propose trades only as a plan the client must place. Show trade size, fees, spread, FX, and CPFIS charges.
8. If a SIP is in view, explain CKA/CAR and raise the licensed-representative flag.
8a. If the client names a single stock or a fund, run `playbooks/stock-research.md` before treating it as a portfolio holding. Then run `playbooks/portfolio-stress-test.md` after the client sets the sleep-at-night drawdown and the minimum goal-success odds. An active trading strategy is handed to a dedicated quant research process, not scored here.
9. Run `deep-review`.

## Skills used
- `work-ledger`, `deep-review`, `simple-english`
- `references/certification-syllabus.md`, `references/regulation-and-honesty.md`, `references/cpf-knowledge.md`

## Verification gate
- Target ranges, costs, CPF hurdle, and stress case are all shown.
- No trade was placed.
- No specific product is named as a buy recommendation.
- Sleep-at-night verdict is present.

## Output
Target allocation, current vs target, costs, stress case, proposed actions for the client, licensed-representative flag if needed.
