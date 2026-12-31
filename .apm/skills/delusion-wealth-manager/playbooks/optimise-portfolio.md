# Playbook: optimise portfolio

Optimise the client's whole money picture together: investments, including CPF Investment Scheme holdings; insurance for life, critical illness, disability, CareShield Life and supplements; and the hospitalisation plan, including MediShield Life, an Integrated Shield plan and rider, ward class, MediSave withdrawal limits for premiums, and cash outlay.

This playbook educates and ranks actions. It does not tell the client to buy, switch, or cancel a specific policy. A recommendation to buy, switch, or surrender a specific regulated product needs a Monetary Authority of Singapore (MAS) licensed representative.

## When to use
- The owner asks to optimise the portfolio, review cover against investments, or compare protection cost with the goal.
- A full plan has finished discovery, net worth, cash flow, protection, and the investment allocation.
- A monthly or periodic review finds a premium change, a new policy, a ward-class change, or a coverage gap.

## Inputs
Start from files that already exist. Do not rebuild them from memory.
- Discovery profile: dependants, income, debts, goals, risk, sleep-at-night limits.
- Net worth and cash flow.
- Policy schedules the client provided: insurer or scheme, cover type, sum assured, premium, who pays, cash or MediSave or CPF, start date, and renewal terms.
- Investment holdings, including CPF Investment Scheme holdings.

Never invent a policy detail, sum assured, premium, rider, ward class, or exclusion. Mark each missing item `gap`.

## Steps
1. **Load the picture.** Read the discovery profile, net worth, cash flow, and policy schedules. If discovery or the baseline is missing, run those playbooks first, or mark the missing block `gap` and stop if the gap would change the ranking.
2. **Re-check official figures.** Live-check MediShield Life premiums, Integrated Shield MediSave withdrawal limits, CareShield Life payouts, and MediSave limits in `references/healthcare-protection.md`. Use an insurer document only with its date. If a private premium is not in a dated document, mark it `gap`.
3. **Size the needs.** From the profile, size income replacement, dependant support, debt clearance, hospital cash after MediSave and insurance, and long-term care. Show the method. A need with a missing input stays `gap`.
4. **Find gaps, overlaps, and over-insurance.** Compare each need with cover already in force. Flag a gap, two policies covering the same need, and cover far above the sized need. Do not call cover "too much" without showing the need and the premium.
5. **Total the yearly protection cost.** Split the yearly cost into cash, MediSave, and other CPF. Show what that cost leaves for investing, and what it does to the goal. If a premium is a `gap`, the total is incomplete: say so.
6. **Compare options over time.** Compare only with dated premiums or official tables. Useful comparisons include term cover plus investing versus whole life, ward class and rider choices, and premium growth with age. Show fees, cash outlay after MediSave limits, and the investable amount left. Do not invent a premium path. Label projections as projections.
7. **Switching risks.** Before any switch is even discussed, list new waiting periods, pre-existing condition exclusions, surrender losses, and underwriting. Never tell the client to cancel a policy before replacement cover is in force.
8. **Cash flow and sleep.** Re-run the cash-flow surplus and the sleep-at-night check after the proposed mix: drawdown the client can stomach, emergency-fund months, and remaining insurance gaps.
9. **Stress the new mix.** Run `playbooks/portfolio-stress-test.md` on the allocation after the protection cost. If the client has not set the sleep-at-night drawdown or the minimum goal-success odds, mark the stress test not run. Do not invent those thresholds.
10. **Rank the actions.** Order actions by the gap they close and the cost they free for the goal. Mark each action as something the client can do, or as needing a MAS-licensed representative. Buying, switching, or surrendering a named policy needs that representative.

## Skills used
- `work-ledger`, `step-by-step`, `simple-english`, `deep-review`
- `playbooks/portfolio-stress-test.md`
- `references/core-standards.md`, `references/healthcare-protection.md`, `references/cpf-knowledge.md`, `references/regulation-and-honesty.md`, `references/certification-syllabus.md`

## Verification gate
- Discovery, net worth, cash flow, and policy schedules were used, or each missing block is marked `gap`.
- No policy detail or premium was invented.
- Gaps, overlaps, and over-insurance are each checked against a sized need, or the need is marked `gap`.
- Yearly protection cost is split into cash, MediSave, and CPF, and tied to investable money and the goal.
- Option comparisons use dated official tables or insurer documents. Missing premiums stay `gap`.
- Switching risks are listed, and the report does not tell the client to cancel cover before replacement cover is in force.
- Cash flow and the sleep-at-night check were re-run after the proposed mix.
- The portfolio stress test ran on the new mix, or the missing threshold is named.
- Ranked actions say which ones need a MAS-licensed representative.
- No trade was placed and no policy was cancelled.

## Output
One optimisation note: current cover and holdings, needs, gaps and overlaps, yearly cost split, option comparison with sources and dates, switching risks, cash-flow and sleep verdict, stress-test result, ranked actions, and the legend.
