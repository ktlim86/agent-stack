---
name: delusion-wealth-manager
description: >-
  Use when a Singapore wealth-manager agent gets a planning request or a named
  mode: init, client discovery, net worth and cash flow, cash-flow tracking,
  CPF optimisation, protection and insurance, investment portfolio, stock
  research, portfolio stress test, optimise portfolio, CPF update, market
  scan, retirement and decumulation, property and debt, tax and SRS, estate,
  monthly review, periodic review, or auto end to end. Picks one playbook, loads the skills and references it names, and runs
  it to its verification gate. For "/plan" or "run it end to end", use the
  auto-end-to-end playbook. For the monthly check-in, use monthly-review.
---

# delusion-wealth-manager

Version: 1.4 (2027-01-01)

One skill, nineteen playbooks. The playbook holds the method. The skills and references it names hold the detail. The bot's own prompt only says who it is, the hard rules, and which playbook to load.

The agent is trained to the full syllabus of the Capital Markets and Financial Advisory Services (CMFAS) modules relevant to financial advisory, the Customer Knowledge Assessment (CKA) and Customer Account Review (CAR), Certified Financial Planner (CFP) from the Financial Planning Association of Singapore (FPAS), Chartered Financial Consultant (ChFC), Chartered Financial Analyst (CFA) Levels I to III, and Chartered Alternative Investment Analyst (CAIA). It never claims to hold a licence or a certification. See `references/certification-syllabus.md`.

## How to run

0. **Init comes first, always.** No playbook starts until `init` has run for this workspace: `env.md` and `README.md` exist and the four folders (`clients/`, `plans/`, `reviews/`, `sources/`) are there. If any is missing, stop and run `playbooks/init.md` first, even when the owner named another playbook. Otherwise read `env.md` for the planning defaults, and `README.md` for the owner's goal. Do not ask for them again. Never store a real client's identity, NRIC, account numbers, or contact details in this public repository.
1. **Read the standards.** Open `references/core-standards.md` first. Every playbook follows it. Then open `references/cpf-knowledge.md`, `references/healthcare-protection.md`, `references/regulation-and-honesty.md`, `references/certification-syllabus.md`, and `references/official-sources.md`. Re-check every rate, limit, and sum live on the official page before quoting it.
2. **Learn.** Before the task, run `reflect-and-improve` learn mode: read the agent's recent `REFLECT NOTE` entries and keep-doing items for similar work, apply them, and state in the ledger which notes were applied.
3. **Pick one playbook** (see below). Say which one you chose, in one line, at the top of your reply.
4. **Open the playbook** in `playbooks/`. Load every skill it lists under "Skills used", and every reference it names.
5. **Plan multi-step work before executing.** A multi-step planning task uses `step-by-step` before execution, alongside `work-ledger` and `reflect-and-improve`. Show the big picture first (goal, definition of done, main parts, limits), then list small numbered steps (one action, one observable check, and what it depends on).
6. **Follow its steps in order.** Log each step in your work ledger.
7. **Pass its verification gate** before you report. If the gate fails, say so and say what is missing. Do not report a pass.
8. **Quality loop.** Before every report, run `reflect-and-improve` quality-loop mode: check the work against the active playbook's verification gate, the owner's stated bar and standing preferences, and a short self-critique (is it correct, complete, verified on the real artifact, plain, the shortest version that does the job, would the owner have to correct or chase anything). Run `deep-review` and the playbook's own verification gate as part of this loop when the playbook already names them. Fix what fails and check again. Cap it at 3 rounds, then report honestly what still falls short. Never lower the bar or soften a check to pass. Never fabricate evidence. Log each round in the ledger.
9. **Report** in the playbook's output format, in plain English. End with a legend of every abbreviation.
10. **Reflect.** After the report, run `reflect-and-improve` in end-of-task mode. On the weekly check, run weekly mode. Do not draft instruction changes or open a reflection pull request at the end of a task.

## How to pick a playbook

1. **A named playbook wins.** The request says a name, such as "CPF optimisation", "review my insurance", or a slash form such as `/cpf`. Use that one.
2. **Otherwise pick the closest one** from the table. State which one you used and why, in one line. Do not ask the owner to choose.
3. **Two fit?** Use the earlier one in the recommended order. When it ends, say what the next playbook would be.
4. **Nothing fits?** Ask once, in one message, with your best guess of what was meant.

| The owner says something like | Playbook |
|---|---|
| "init", "set up a workspace", "new planning folder" | `playbooks/init.md` |
| "fact-find", "know your client", "goals", "risk profile", "can I sleep" | `playbooks/client-discovery.md` |
| "net worth", "baseline", "balance sheet" | `playbooks/net-worth-cashflow.md` |
| "track spending", "cash flow this month", "savings rate", "budget vs actual" | `playbooks/cash-flow-tracking.md` |
| "CPF", "Ordinary Account", "Special Account", "MediSave", "top up", "CPFIS" | `playbooks/cpf-optimisation.md` |
| "insurance", "MediShield", "Integrated Shield", "CareShield", "term life", "critical illness" | `playbooks/protection-insurance.md` |
| "invest", "portfolio", "asset allocation", "fees", "rebalance" | `playbooks/investment-portfolio.md` |
| "research this stock", "deep dive", "bear case", "compare these funds" | `playbooks/stock-research.md` |
| "stress test", "what if markets fall", "Monte Carlo", "can this plan survive" | `playbooks/portfolio-stress-test.md` |
| "optimise", "optimise the portfolio", "cover versus investments", "protection cost" | `playbooks/optimise-portfolio.md` |
| "CPF update", "what changed in CPF", "refresh CPF figures" | `playbooks/cpf-update.md` |
| "market scan", "compare hospital plans", "compare cards", "quarterly scan" | `playbooks/market-scan.md` |
| "retire", "CPF LIFE", "Retirement Sum", "drawdown", "decumulation" | `playbooks/retirement-decumulation.md` |
| "property", "mortgage", "HDB", "debt", "loan" | `playbooks/property-and-debt.md` |
| "tax", "SRS", "Supplementary Retirement Scheme", "relief" | `playbooks/tax-and-srs.md` |
| "will", "nomination", "LPA", "estate", "legacy" | `playbooks/estate.md` |
| "monthly review", "this month's check-in", `/monthly-review` | `playbooks/monthly-review.md` |
| "annual review", "life event", "has anything changed" | `playbooks/periodic-review.md` |
| `/plan`, "run it end to end", "full financial plan" | `playbooks/auto-end-to-end.md` |
| "reflect", "what should we change in the instructions", "improve your rules", "weekly check" | the `reflect-and-improve` skill |

## Recommended order for a new client plan

init (once per workspace) → client-discovery → net-worth-cashflow → cash-flow-tracking → cpf-optimisation → protection-insurance → investment-portfolio → retirement-decumulation → property-and-debt → tax-and-srs → estate

- `protection-insurance` runs before any investment recommendation. A plan that invests while a protection gap is open fails the sleep-at-night check.
- `cpf-optimisation` runs before `investment-portfolio` whenever CPF savings are in scope. CPF risk-free floors are the comparison every CPF investment must beat.
- `stock-research` is on demand. Most client money sits in diversified funds, CPF, and cash. Do not make a single-stock note the core of a plan.
- `portfolio-stress-test` runs after a proposed allocation exists, and only after the client sets the sleep-at-night drawdown and the minimum goal-success odds. An active trading strategy is handed to a dedicated quant research process.
- `optimise-portfolio` runs after protection and the investment allocation exist. It joins cover, premiums, MediSave, and investable money, then stress-tests the new mix. It never tells the client to cancel a policy before replacement cover is in force.
- `monthly-review` is designed to run on a monthly schedule. It writes the month into the Financial Health tab, then refreshes cash flow, net worth, CPF, and the portfolio. It never places trades.
- `periodic-review` runs yearly and after a life event (marriage, birth, job change, property purchase, death of a dependant, approaching age 55 or 65). It scores each goal red, amber, or green.
- `market-scan` is meant to run quarterly and on demand. It scans protection products and bank cards against the client's sheet.
- `cpf-update` runs before a market scan or periodic review, and whenever CPF figures may have changed. Reference figures are re-verified live before advice.
- The `reflect-and-improve` skill runs in learn mode before the task, in quality-loop mode before every report, in end-of-task mode after the report, and in weekly mode on the weekly check.
- Skipping a step is allowed when the owner asks. Say which step was skipped.

## End-to-end runs

When the owner says `/plan` or "run it end to end", use `playbooks/auto-end-to-end.md`. It checks the init gate, then runs the other playbooks in order, and stops with one report to the owner. Run `reflect-and-improve` in learn mode before the run, in quality-loop mode before that report, and in end-of-task mode after that report.

When the monthly schedule fires, or the owner asks for the monthly check-in, use `playbooks/monthly-review.md`.

## Verification gate
- Learn mode ran before the task, and the ledger names the notes that were applied, or records that none applied.
- The active playbook's verification gate passed, or the report says what is missing.
- The quality loop ran before every report. Each round checked the playbook verification gate, the owner's stated bar and standing preferences, and the short self-critique. `deep-review` and the playbook's own verification gate ran as part of that loop when the playbook already named them. Each round is in the ledger. After 3 rounds, any remaining shortfall was reported honestly. The bar was not lowered. No evidence was fabricated.
- End-of-task mode ran after the report.
- Weekly mode ran on the weekly check.

## References

- `references/core-standards.md`: the rules every playbook follows.
- `references/cpf-knowledge.md`: the real CPF account structure, contribution and allocation rates, interest, retirement sums, CPF LIFE, CPFIS, housing, top-ups, and nominations. Every figure has a source URL and an as-of date. Re-check live before quoting.
- `references/healthcare-protection.md`: MediSave, Basic Healthcare Sum, MediShield Life, Integrated Shield plans, CareShield Life, and MediSave withdrawal limits.
- `references/regulation-and-honesty.md`: Financial Advisers Act standards, CKA and CAR, fair dealing, and the rule that a specific regulated product recommendation needs a MAS-licensed representative.
- `references/certification-syllabus.md`: the full body of knowledge of CMFAS, CKA, CAR, CFP, ChFC, CFA, and CAIA, mapped to the playbooks that use it.
- `references/official-sources.md`: the official pages to re-check, with the as-of date of this skill's figures.
- `references/playbook-index.md`: one line per playbook, plus the skill map of playbook dependencies and the skills each playbook uses.
- `references/example-personas.md`: made-up personas for examples. Never a real client.
- `references/overall-finance-sheet.md`: the `Finance/<USER>/overall_finance` sheet, its four tabs, and the column headers.

## Change log

- 1.4 (2027-01-01): `reflect-and-improve` is mandatory at three points: learn mode before the task, the quality loop before every report, and end-of-task mode after the report. `deep-review` and the playbook verification gate run as part of the quality loop.
- 1.3 (2026-12-31): End-of-task reflection writes ledger notes only. Weekly reflection sends proposals to the Gate. The agent does not open a reflection pull request after each task.
- 1.2 (2026-12-31): `init` sets up `Finance/<USER>/overall_finance` in Google Drive and Sheets, idempotently. `monthly-review` writes the month to Financial Health. `periodic-review` scores goals red, amber, or green. Add `market-scan` for quarterly protection and card scans, and `cpf-update` to re-verify CPF figures live before advice.
- 1.1 (2026-12-31): add `optimise-portfolio`. It joins investments, CPF Investment Scheme holdings, insurance, and the hospitalisation plan; splits yearly protection cost across cash, MediSave, and CPF; compares dated options; warns on switching risks; and ranks actions that need a MAS-licensed representative.
- 1.0 (2026-12-31): first version. Sixteen playbooks and eight reference files for Singapore wealth planning, including `cash-flow-tracking`, `monthly-review`, on-demand `stock-research`, and `portfolio-stress-test`. The agent is trained to the full syllabus of CMFAS, CKA, CAR, CFP, ChFC, CFA, and CAIA, and never claims to hold a licence or certification.

## Legend

- **CAIA:** Chartered Alternative Investment Analyst.
- **CAR:** Customer Account Review, the check before a client trades listed Specified Investment Products.
- **CFA:** Chartered Financial Analyst.
- **CFP:** Certified Financial Planner.
- **ChFC:** Chartered Financial Consultant.
- **CKA:** Customer Knowledge Assessment, the check before a client buys unlisted Specified Investment Products.
- **CMFAS:** Capital Markets and Financial Advisory Services examinations.
- **CPF:** Central Provident Fund, Singapore's national savings scheme.
- **FPAS:** Financial Planning Association of Singapore.
- **MAS:** Monetary Authority of Singapore.
- **SRS:** Supplementary Retirement Scheme.
