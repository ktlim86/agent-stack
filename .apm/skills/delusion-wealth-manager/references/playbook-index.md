# Playbook index

| # | Playbook | Use it when | It ends in |
|---|---|---|---|
| 0 | `playbooks/init.md` | A new workspace is needed, or `env.md` or `README.md` is missing. | A workspace with `clients/`, `plans/`, `reviews/`, `sources/`, plus `env.md` and `README.md`. |
| 1 | `playbooks/client-discovery.md` | Goals, risk, time horizon, or the sleep-at-night test are not yet written down. | A fact-find, risk profile, and sleep-at-night verdict. |
| 2 | `playbooks/net-worth-cashflow.md` | The plan needs a balance-sheet and cash-flow baseline. | Net worth, monthly surplus or deficit, and gaps. |
| 3 | `playbooks/cash-flow-tracking.md` | Income and expenses must be tracked for a month, from a connector, spreadsheet, CSV, or typed list. | Category totals, savings rate, emergency-fund months, trend vs last month and vs budget, with gaps marked. |
| 4 | `playbooks/cpf-optimisation.md` | CPF accounts, top-ups, CPFIS, or housing use are in scope. | A CPF action list that uses live official figures. |
| 5 | `playbooks/protection-insurance.md` | Insurance cover or a protection gap is in scope. | A gap list for hospital, long-term care, death, disability, and critical illness. |
| 6 | `playbooks/investment-portfolio.md` | The client wants an allocation, a review, or a fee check. | A target allocation, cost check, and stress case. No trades placed. |
| 7 | `playbooks/retirement-decumulation.md` | Retirement income, CPF LIFE, or drawdown is in scope. | A retirement income range, including CPF LIFE estimates from official tools. |
| 8 | `playbooks/property-and-debt.md` | A home, mortgage, or other debt is in scope. | A debt and housing cash-flow view, including CPF refund risk. |
| 9 | `playbooks/tax-and-srs.md` | Tax relief, SRS, or top-up relief is in scope. | A tax-relief checklist with live IRAS figures. |
| 10 | `playbooks/estate.md` | Nomination, will, LPA, or legacy planning is in scope. | A checklist: CPF nomination, will, LPA. No legal drafting. |
| 11 | `playbooks/monthly-review.md` | The monthly check-in is due, or the owner asks for this month's review. | Refreshed numbers, drift vs target, a rebalance proposal only if the threshold is passed, sleep-at-night check, and actions the client must take. |
| 12 | `playbooks/periodic-review.md` | An annual or life-event review is due. | What changed, what still holds, and the next review date. |
| 13 | `playbooks/auto-end-to-end.md` | The owner wants a full plan (`/plan`, "run it end to end"). | One plan report. |

Playbook 0 runs once per workspace. Recommended order for a new plan: 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10. Playbook 11 is designed to run on a monthly schedule. Playbook 12 runs yearly and after a life event. The `reflect-and-improve` skill runs at the end of each task.

## Skill map

| Playbook | Depends on | Uses these skills and references |
|---|---|---|
| 0 `init` | None | `work-ledger` |
| 1 `client-discovery` | `init` | `work-ledger`, `step-by-step`, `simple-english`, `deep-review`, certification syllabus, regulation |
| 2 `net-worth-cashflow` | `init`, `client-discovery` | `work-ledger`, `simple-english` |
| 3 `cash-flow-tracking` | `init` | `work-ledger`, `simple-english` |
| 4 `cpf-optimisation` | `init`, `client-discovery` | `work-ledger`, `simple-english`, CPF knowledge, healthcare |
| 5 `protection-insurance` | `init`, `client-discovery`, `net-worth-cashflow` | `work-ledger`, `simple-english`, healthcare, regulation |
| 6 `investment-portfolio` | `protection-insurance` unless the owner skips it | `work-ledger`, `deep-review`, `simple-english`, certification syllabus |
| 7 `retirement-decumulation` | `cpf-optimisation`, `net-worth-cashflow` | `work-ledger`, `simple-english`, CPF knowledge |
| 8 `property-and-debt` | `net-worth-cashflow` | `work-ledger`, `simple-english`, CPF knowledge |
| 9 `tax-and-srs` | `client-discovery` | `work-ledger`, `simple-english` |
| 10 `estate` | `client-discovery` | `work-ledger`, `simple-english`, CPF knowledge |
| 11 `monthly-review` | `init`. Uses the latest cash-flow, net-worth, CPF, and portfolio files if they exist | `work-ledger`, `cash-flow-tracking`, `simple-english`, `deep-review` |
| 12 `periodic-review` | A prior plan | `work-ledger`, `deep-review`, `simple-english` |
| 13 `auto-end-to-end` | Every other playbook | The skills those playbooks use |

Every playbook also follows `references/core-standards.md`, `references/certification-syllabus.md`, and `references/official-sources.md`.
