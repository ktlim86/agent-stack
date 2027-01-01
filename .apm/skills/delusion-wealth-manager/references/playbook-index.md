# Playbook index

| # | Playbook | Use it when | It ends in |
|---|---|---|---|
| 0 | `playbooks/init.md` | A new workspace is needed, or `env.md` or `README.md` is missing. | Local folders, plus the Drive sheet `Finance/<USER>/overall_finance` when the connectors are available. |
| 1 | `playbooks/client-discovery.md` | Goals, risk, time horizon, or the sleep-at-night test are not yet written down. | A fact-find, risk profile, and sleep-at-night verdict. |
| 2 | `playbooks/net-worth-cashflow.md` | The plan needs a balance-sheet and cash-flow baseline. | Net worth, monthly surplus or deficit, and gaps. |
| 3 | `playbooks/cash-flow-tracking.md` | Income and expenses must be tracked for a month, from a connector, spreadsheet, CSV, or typed list. | Category totals, savings rate, emergency-fund months, trend vs last month and vs budget, with gaps marked. |
| 4 | `playbooks/cpf-optimisation.md` | CPF accounts, top-ups, CPFIS, or housing use are in scope. | A CPF action list that uses live official figures. |
| 5 | `playbooks/protection-insurance.md` | Insurance cover or a protection gap is in scope. | A gap list for hospital, long-term care, death, disability, and critical illness. |
| 6 | `playbooks/investment-portfolio.md` | The client wants an allocation, a review, or a fee check. | A target allocation, cost check, and stress case. No trades placed. |
| 6a | `playbooks/stock-research.md` | On demand: a single stock, a short comparison, or a fund or ETF check. Not the core of a full plan. | A dated research report. No buy or sell instruction. No trade placed. |
| 6b | `playbooks/portfolio-stress-test.md` | The proposed portfolio or plan needs a downside test against client-set thresholds. | A PASS/FAIL report. An active trading strategy is handed off. No trade placed. |
| 6c | `playbooks/optimise-portfolio.md` | Investments, CPF Investment Scheme holdings, insurance, and the hospitalisation plan need to be optimised together. | Gaps, overlaps, yearly protection cost, dated option comparisons, switching risks, a stress test of the new mix, and ranked actions. |
| 6d | `playbooks/cpf-update.md` | CPF figures may have changed, or a review needs current figures. | A dated change list and the optimisation points. |
| 6e | `playbooks/market-scan.md` | Quarterly or on demand: protection products, or cards and bank accounts, against the client's sheet. | Dated comparison tables, fit to the sheet, and warnings. Nothing is applied for. |
| 7 | `playbooks/retirement-decumulation.md` | Retirement income, CPF LIFE, or drawdown is in scope. | A retirement income range, including CPF LIFE estimates from official tools. |
| 8 | `playbooks/property-and-debt.md` | A home, mortgage, or other debt is in scope. | A debt and housing cash-flow view, including CPF refund risk. |
| 9 | `playbooks/tax-and-srs.md` | Tax relief, SRS, or top-up relief is in scope. | A tax-relief checklist with live IRAS figures. |
| 10 | `playbooks/estate.md` | Nomination, will, LPA, or legacy planning is in scope. | A checklist: CPF nomination, will, LPA. No legal drafting. |
| 11 | `playbooks/monthly-review.md` | The monthly check-in is due, or the owner asks for this month's review. | The month written to Financial Health, refreshed numbers, drift vs target, a rebalance proposal only if the threshold is passed, sleep-at-night check, and actions the client must take. |
| 12 | `playbooks/periodic-review.md` | An annual or life-event review is due. | Goal status in red, amber, or green, what changed, and the next review date. |
| 13 | `playbooks/auto-end-to-end.md` | The owner wants a full plan (`/plan`, "run it end to end"). | One plan report. |

Playbook 0 runs once per workspace. Recommended order for a new plan: 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10. Playbook 11 is designed to run on a monthly schedule. Playbook 12 runs yearly and after a life event. The `reflect-and-improve` skill runs in learn mode before each task, in quality-loop mode before every report, in end-of-task mode after each task, and in weekly mode on the weekly check.

## Skill map

| Playbook | Depends on | Uses these skills and references |
|---|---|---|
| 0 `init` | None | `work-ledger`, Drive and Sheets connectors, `overall-finance-sheet.md` |
| 1 `client-discovery` | `init` | `work-ledger`, `step-by-step`, `simple-english`, `deep-review`, certification syllabus, regulation |
| 2 `net-worth-cashflow` | `init`, `client-discovery` | `work-ledger`, `simple-english` |
| 3 `cash-flow-tracking` | `init` | `work-ledger`, `simple-english` |
| 4 `cpf-optimisation` | `init`, `client-discovery` | `work-ledger`, `simple-english`, CPF knowledge, healthcare |
| 5 `protection-insurance` | `init`, `client-discovery`, `net-worth-cashflow` | `work-ledger`, `simple-english`, healthcare, regulation |
| 6 `investment-portfolio` | `protection-insurance` unless the owner skips it | `work-ledger`, `deep-review`, `simple-english`, certification syllabus |
| 6a `stock-research` | `init` | `work-ledger`, `simple-english`, `deep-review`, regulation, certification syllabus |
| 6b `portfolio-stress-test` | `init`. Drawdown and goal-success thresholds from the client | `work-ledger`, `simple-english`, `deep-review`, certification syllabus |
| 6c `optimise-portfolio` | `client-discovery`, `net-worth-cashflow`, `protection-insurance`, `investment-portfolio` | `work-ledger`, `step-by-step`, `simple-english`, `deep-review`, `portfolio-stress-test`, healthcare, CPF knowledge, regulation |
| 6d `cpf-update` | `init` | `work-ledger`, `simple-english`, CPF knowledge, official sources |
| 6e `market-scan` | `cpf-update`, and the `overall_finance` sheet when connected | `work-ledger`, `simple-english`, `deep-review`, healthcare, regulation |
| 7 `retirement-decumulation` | `cpf-optimisation`, `net-worth-cashflow` | `work-ledger`, `simple-english`, CPF knowledge |
| 8 `property-and-debt` | `net-worth-cashflow` | `work-ledger`, `simple-english`, CPF knowledge |
| 9 `tax-and-srs` | `client-discovery` | `work-ledger`, `simple-english` |
| 10 `estate` | `client-discovery` | `work-ledger`, `simple-english`, CPF knowledge |
| 11 `monthly-review` | `init`. Uses the latest cash-flow, net-worth, CPF, and portfolio files if they exist | `work-ledger`, `cash-flow-tracking`, `stock-research` when concentration is breached, `portfolio-stress-test` when the client has set the drawdown and goal-success thresholds, `optimise-portfolio` when the protection mix changed, `simple-english`, `deep-review` |
| 12 `periodic-review` | A prior plan | `work-ledger`, `cpf-update`, `optimise-portfolio`, `market-scan` when due, `deep-review`, `simple-english` |
| 13 `auto-end-to-end` | Every other playbook | The skills those playbooks use |

Every playbook also follows `references/core-standards.md`, `references/certification-syllabus.md`, and `references/official-sources.md`.
