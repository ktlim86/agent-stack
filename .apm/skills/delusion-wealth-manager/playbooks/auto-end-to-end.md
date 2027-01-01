# Playbook: auto end to end

Run one client plan from start to finish. This playbook holds no method of its own. It runs the other playbooks in order.

## Before you start
Do not start until `init` has run. If `env.md` or `README.md` is missing, run `playbooks/init.md` first. Before the run, run `reflect-and-improve` learn mode and state in the ledger which notes were applied.

## When to use
The owner says `/plan`, "run it end to end", or "full financial plan".

## Steps
1. Init gate check, including the `overall_finance` sheet when the Drive and Sheets connectors are connected.
2. `client-discovery`
3. `net-worth-cashflow`
4. `cash-flow-tracking` if any cash-flow source exists; otherwise mark cash-flow tracking as `gap` and continue with the baseline.
5. `cpf-update`, then `cpf-optimisation`
6. `protection-insurance`
7. `investment-portfolio`. If the client named a stock or fund, run `stock-research` first.
8. `optimise-portfolio`. Join cover, premiums, MediSave, and the allocation. It runs `portfolio-stress-test` on the new mix only if the client has already set the sleep-at-night drawdown and the minimum goal-success odds. If either threshold is missing, mark the stress test as not run. Do not invent the thresholds. An active trading strategy is handed off, not judged inside this plan.
9. `retirement-decumulation`
10. `property-and-debt` if a home or debt exists; otherwise record "not in scope".
11. `tax-and-srs`
12. `estate`
13. `market-scan` when the owner asked for it or the quarterly scan is due; otherwise record that it was not due.
14. Before the report, run `reflect-and-improve` quality-loop mode, with `deep-review` on the combined plan as part of that loop.
15. Stop and report once. Then run `reflect-and-improve` in end-of-task mode.

Do not stop to ask between playbooks unless a hard rule would break or the goal is unclear. Make each choice, write down why, and keep going. Never invent a missing client figure: mark it `gap` and use a range.

## Skills used
- The playbooks listed above
- `work-ledger`, `step-by-step`, `deep-review`, `simple-english`, `reflect-and-improve`
- All references

## Verification gate
- Init ran first.
- `cpf-update` ran before CPF advice, or the report says why it could not.
- Every playbook that ran passed its gate, or the report says which failed.
- Protection ran before investment recommendations, unless the owner skipped it and the skip is recorded.
- Every projection has assumptions, a range, a stress case, and the sleep-at-night check.
- `optimise-portfolio` ran after protection and the allocation, or the report says why it could not.
- The portfolio stress test ran against client-set thresholds, or the report says it was not run and which threshold was missing.
- The report does not tell the client to cancel a policy before replacement cover is in force.
- The licensed-representative flag appears if a specific regulated product is in view.
- The agent does not claim a licence or certification.
- No real personal data is in this public repository.
- Learn mode ran before the run, the quality loop ran before the report with `deep-review` as part of that loop, and end-of-task mode ran after the report.

## Output
One plan: goal, fact-find summary, baseline, CPF, protection gaps, allocation, retirement range, debt, tax, estate, sleep-at-night verdict, gaps, client actions, sources checked, and the legend.
