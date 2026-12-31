# Playbook: stock research

On-demand research for one stock, a short comparison, or a fund the client already holds or is asking about. Most client money in this skill sits in diversified funds, Central Provident Fund (CPF) accounts, and cash. This playbook is not the core of a wealth plan. Use it when a single stock or a named fund needs a closer look.

The agent educates. It does not say buy or sell, does not promise a return, and does not place a trade. A recommendation to buy a specific regulated product needs a Monetary Authority of Singapore (MAS) licensed representative.

## When to use
- The owner names a ticker, asks for a deep dive, a peer comparison, a bear case, a head-to-head, or a decision checklist.
- `monthly-review` finds a single stock above the client's concentration threshold.
- The client brings an idea. Apply the "argue against the idea" guardrail in `references/core-standards.md` before any deep dive.

Do not start a full-plan run with this playbook.

## First step
Ask which broker or data source to use, and request read-only access. Do not assume a broker. If no live source is available, ask the client to paste or upload the figures. Never invent a price, filing number, or quote.

Complete the goal before the work: the ticker or fund, the horizon, and what the report must deliver. Ask only for a missing value that would change the result. Take risk tolerance, maximum acceptable loss, time horizon, and existing exposure from the discovery profile when that profile already exists. Do not ask for them again.

## Single-stock order
For a new ticker with no narrower ask, run these three in order.

### A1. Deep dive
Write a research note on [TICKER] covering:
1. Business model: how the company makes money, in plain English.
2. Moat: the top three competitors, and whether [TICKER] has a durable edge (patent, switching cost, network effect, or cost structure) that rivals cannot easily copy.
3. Catalysts: launches, earnings, regulatory events, or partnerships in the next 12 months. Separate confirmed events from speculation.
4. Asymmetry: whether the downside looks limited relative to the upside, and why or why not. This is a judgement with evidence, not a price target.

Optional sections, used when the question needs them:
- **Snapshot.** As of [DATE], for a [SHORT/MEDIUM/LONG] horizon: customers and countries, latest revenue, profit, margins, free cash flow and debt, recent price performance, three growth drivers, three major risks. Date and source next to every important number. End with five bullets a beginner can follow.
- **Financial health.** Latest [ANNUAL/QUARTERLY] results: revenue growth; gross, operating and net margins; earnings per share growth; free cash flow; cash and debt; return on equity; share-count change. Compare with the last [3/5] years and mark each trend improving, stable, or weakening. Flag one-time items. Do not invent missing numbers.
- **Earnings.** Latest results versus the same period last year, prior guidance, and expectations if a reliable source exists. Say what beat or missed, why revenue and margins moved, whether guidance rose or fell, and what could affect the next period. Cite the release, the filing, and the call transcript if one exists.
- **Fair-value range.** Methods that fit the company, such as price to earnings, enterprise value to operating earnings, price to sales, free-cash-flow yield, and discounted cash flow. Compare with [3 to 5 PEERS] and with the company's own history. Show conservative, base, and optimistic cases with stated assumptions. Give a range, not a guaranteed target. Say which assumption moves the range most.
- **Catalysts and risks timeline.** Next [6/12/24] months. For each item: time frame, probability (low, medium, or high), possible business impact, what to watch, and the evidence. Rank the five factors most likely to change the thesis.
- **Three scenarios.** Bull, base, and bear over [TIME HORIZON]: growth, margin, and valuation assumptions, catalysts, risks, conditions required, and a plausible value range. Assign probabilities and say they are judgements. List three measurable signals that show which scenario is unfolding.

### A2. Peer comparison
Build a relative valuation table for [TICKER] versus [PEER 1] and [PEER 2] from the chosen read-only source. Include price to sales on a trailing twelve-month and forward basis, price to free cash flow, enterprise value to operating earnings, gross margin, and year-on-year revenue growth.

One rough screen, never a verdict: price to sales on a trailing twelve-month basis, divided by revenue growth in percent. A lower figure means more growth per dollar of sales valuation. It ignores margins, debt, dilution, and cyclicality. Do not rank a stock on this screen alone.

### A3. Bear case
Act as a skeptical reviewer of [TICKER]. Give the three most serious red flags, ranked by severity, each with a source. If three real reasons cannot be found, the research is incomplete: say so.

Use the filings that match the listing market:
- **United States:** latest annual report on Form 10-K, quarterly report on Form 10-Q, insider transaction reports on Form 4, and whether sales were under a pre-arranged Rule 10b5-1 plan.
- **Singapore Exchange:** annual report, Singapore Exchange announcements on SGXNet, and director or substantial-shareholder dealing disclosures.
- **Other markets:** the local regulator's equivalent annual report, interim report, and insider-dealing disclosure. Name the documents used.

Check, where the filings allow: customer concentration (any single customer over 25% of revenue), gross and operating margin over the last four reported periods, unscheduled insider selling, a widening gap between statutory profit and adjusted profit, and guidance cuts in the last 12 months.

## Head-to-head
Compare [TICKER 1], [TICKER 2] and [TICKER 3] over [TIME HORIZON]. Score each from 1 to 10 on revenue growth, profitability, balance-sheet strength, cash-flow quality, valuation, competitive advantage, management execution, and risk. Show the evidence. Do not name a winner until the comparison is complete. State what new information could change the ranking. This is a comparison, not a buy list.

## Personal decision checklist
Use the discovery profile for portfolio size, risk tolerance, time horizon, maximum acceptable loss, and current exposure. Ask only for a profile field that is still missing.

Cover: reasons the stock might fit the plan; reasons it might not; unanswered questions; figures to review each reporting period; what would strengthen the thesis; what would break it; concentration versus the rest of the portfolio. Do not say buy or sell. Flag anything a licensed representative should verify.

## Fund and exchange-traded fund check
Use this when the holding is a fund, a unit trust, or an exchange-traded fund (ETF), which is the usual case for this client.

Record, with source and date, or mark `gap`:
- Expense ratio, the yearly fee taken from the fund.
- Tracking difference, the gap between the fund's return and its index, after fees.
- Fund size and whether the fund is large enough to stay listed or offered.
- Domicile, and the dividend withholding tax a Singapore-resident holder actually bears. Look up the current treaty or fund-domicile treatment. Do not invent a tax rate.
- CPF Investment Scheme eligibility, checked on the live CPF page. A fund that is not eligible cannot be bought with CPF savings.
- Currency exposure: what the fund holds, and what currency the client spends in.

Compare the fund with leaving the money in the relevant CPF account, using the live CPF interest rate as the hurdle.

## Chart appendix
Price charts are not a timing tool for a long-term plan. Do not use a chart to decide when to buy or sell. If the client asks what the recent price has done, describe the data date, the range, and the fall from the peak, in plain words, and say that this does not change the long-term allocation by itself.

## Output
Lead with a one-line verdict, then the sections. Save the report as a dated Markdown file in the workspace. Put a date and source next to every important figure. Separate facts from opinion. End with the licensed-representative flag and a legend.

## Rules
- Never invent numbers, quotes, or citations. Say plainly when data is unavailable.
- Never tell the client to buy or sell. Never claim a guaranteed return. Never place a trade.
- Do not store a real client's holdings in this public repository.

## Skills used
- `work-ledger`, `simple-english`, `deep-review`
- `references/core-standards.md`, `references/regulation-and-honesty.md`, `references/cpf-knowledge.md`, `references/certification-syllabus.md`

## Verification gate
- The data source was asked for, and access stayed read-only.
- A new single stock ran the deep dive, then the peer comparison, then the bear case.
- The peer screen is labelled as one rough screen, not a verdict.
- The bear case uses the filings for that listing market and cites sources, or says the research is incomplete.
- A fund check records fees, tracking, size, domicile and withholding, CPF Investment Scheme eligibility, and currency, or marks each `gap`.
- The decision checklist used the discovery profile where it existed.
- No buy or sell instruction, no guaranteed return, and no trade.
