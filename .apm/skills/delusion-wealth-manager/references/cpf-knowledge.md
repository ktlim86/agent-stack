# CPF knowledge

This file states the real Central Provident Fund (CPF) structure. Figures here are a starting map. They are re-verified live on the official page before advice. Rates, limits, and sums change yearly or quarterly, including the 1 January changes and Budget announcements. If a live check fails, leave the figure as a named field to look up. Never invent a figure. Run `playbooks/cpf-update.md` when a review or market scan needs current figures.

As-of date for the figures below: **2026-12-31**, unless a row says otherwise.

## The real account structure

CPF is not "investment / MediSave / MediShield". Those three words mix an account, a savings bucket, and an insurance scheme.

| Name | What it is | Who has it |
|---|---|---|
| Ordinary Account (OA) | CPF savings mainly for housing, insurance, investment, and education | Members with CPF savings |
| Special Account (SA) | CPF savings for retirement, earning the long-term interest rate | Members **below age 55**. Closed at 55 |
| MediSave Account (MA) | CPF savings for approved healthcare costs and approved insurance premiums | Members with CPF savings |
| Retirement Account (RA) | CPF savings set aside for retirement payouts | Created on the 55th birthday |
| MediShield Life | National health **insurance**, not a CPF account. Premiums are payable from MediSave | Singapore Citizens and Permanent Residents |
| CPF Investment Scheme (CPFIS) | A scheme that lets eligible members invest OA and SA savings. It is not a separate account | Members who meet CPFIS rules |

Source: https://www.cpf.gov.sg/member/cpf-overview (fetched 2026-12-31). The page states that members accumulate savings in OA, MA, and SA, and that at age 55 an RA is created and the SA is closed.

### Special Account closure at 55

From January 2025 the SA of members aged 55 and above was closed. On the 55th birthday the RA is created. SA savings, then OA savings, move to the RA up to the Full Retirement Sum (FRS). Remaining SA savings move to the OA. RA savings earn the same long-term rate as the SA.

Sources:
- https://www.cpf.gov.sg/member/retirement-income/milestones/reaching-age-55 (fetched 2026-12-31)
- https://www.cpf.gov.sg/member/infohub/news/news-releases/closure-of-special-account-for-cpf-members-aged-55-and-above-and-other-cpf-enhancements (2025-01-19)

After 55, contributions that would have gone to the SA go to the RA, up to the FRS. If the FRS is already set aside, those contributions go to the OA.

## Contribution rates

For Singapore Citizens and third-year Permanent Residents, monthly wages above $750:

| Age | From 1 January 2027: employer | Employee | Total |
|---|---|---|---|
| 55 and below | 17% | 20% | 37% |
| Above 55 to 60 | 16.5% | 19% | 35.5% |
| Above 60 to 65 | 13% | 13% | 26% |
| Above 65 to 70 | 9% | 7.5% | 16.5% |
| Above 70 | 7.5% | 5% | 12.5% |

Source: https://www.cpf.gov.sg/member/cpf-overview (fetched 2026-12-31). The 2026 rates, still shown on the employer page updated 2026-05-21, were 34% for above 55 to 60 and 25% for above 60 to 65: https://www.cpf.gov.sg/employer/employer-obligations/how-much-cpf-contributions-to-pay

Ordinary Wage ceiling from 1 January 2026: **$8,000**. Annual wage ceiling: **$102,000**. Source: https://www.cpf.gov.sg/member/infohub/news/news-releases/cpf-related-changes-taking-place-in-2026-what-you-need-to-know

First- and second-year Permanent Resident graduated rates, platform-worker rates, and wage bands at or below $750: look up the current PDF. Do not quote them from memory.
- 2026 contribution tables: https://www.cpf.gov.sg/content/dam/web/employer/employer-obligations/documents/CPFcontributionratesfrom1Jan2026.pdf
- Named field: `CPF_CONTRIBUTION_TABLE_CURRENT_YEAR`

## Allocation rates

Private sector / non-pensionable employees, from 1 January 2027. Ratios of the contribution.

| Age | OA | SA or RA | MediSave |
|---|---|---|---|
| 35 and below | 0.6217 | SA 0.1621 | 0.2162 |
| Above 35 to 45 | 0.5677 | SA 0.1891 | 0.2432 |
| Above 45 to 50 | 0.5136 | SA 0.2162 | 0.2702 |
| Above 50 to 55 | 0.4055 | SA 0.3108 | 0.2837 |
| Above 55 to 60 | 0.3382 | RA 0.3661 | 0.2957 |
| Above 60 to 65 | 0.1347 | RA 0.4615 | 0.4038 |
| Above 65 to 70 | 0.0607 | RA 0.3030 | 0.6363 |
| Above 70 | 0.08 | RA 0.08 | 0.84 |

Allocation is computed first for MediSave, then for SA or RA, and the remainder goes to OA. For members 55 and above, the RA share is capped at the FRS; any excess goes to the OA.

Source: https://www.cpf.gov.sg/content/dam/web/employer/employer-obligations/documents/jan2027cpfallocationrates.pdf (fetched 2026-12-31)

## Interest rates and extra interest

Reviewed quarterly. Floor rates, as published for 1 January 2027 to 31 March 2027:

| Account | Rate |
|---|---|
| OA | 2.5% a year (legislated minimum) |
| SA, MA, RA | 4% a year floor. The 4% floor on SA, MA, and RA is extended until 31 December 2027 |

Extra interest:
- Below 55: extra 1% on the first $60,000 of combined balances, capped at $20,000 from the OA.
- 55 and above: extra 2% on the first $30,000 of combined balances, and extra 1% on the next $30,000, still capped at $20,000 from the OA.
- Extra interest earned on OA balances is paid into the SA or RA.

HDB concessionary loan rate for the same quarter: 2.6% a year (OA rate plus 0.1%).

Sources:
- https://www.cpf.gov.sg/member/growing-your-savings/earning-higher-returns/earning-attractive-interest (fetched 2026-12-31)
- https://www.cpf.gov.sg/member/infohub/news/news-releases/cpf-interest-rates-from-1-january-to-31-march-2027-and-basic-healthcare-sum-for-2027 (2026-12-15)

Named field if the quarter has changed: `CPF_INTEREST_CURRENT_QUARTER`

## Retirement sums

BRS and FRS are fixed by the year the member turns 55. ERS is the yearly top-up ceiling for members 55 and above.

| Turns 55 in | BRS | FRS |
|---|---|---|
| 2025 | $106,500 | $213,000 |
| 2026 | $110,200 | $220,400 |
| 2027 | $114,100 | $228,200 |

| Year | ERS |
|---|---|
| 2025 | $426,000 |
| 2026 | $440,800 |
| 2027 | $456,400 |

Estimated CPF LIFE Standard Plan monthly payouts from age 65, for members who turn 55 in 2027 and set aside the sum at 55 (estimates, not guarantees; male / female):
- BRS $114,100: $980 / $920
- FRS $228,200: $1,840 / $1,710
- ERS $456,400: $3,550 / $3,310

Source: https://www.cpf.gov.sg/member/infohub/educational-resources/what-is-the-cpf-retirement-sum (updated 2026-12-31)

A property in Singapore with a lease lasting to age 95 or older can make up to half the FRS. Members born in 1958 or after with at least $60,000 in the RA when payouts start are automatically included in CPF LIFE.

## CPF LIFE

CPF Lifelong Income For The Elderly (CPF LIFE) is a national longevity insurance annuity. It pays monthly for life. It is insurance, not an investment product.

Three plans:
- **Standard Plan:** payouts stay level.
- **Escalating Plan:** payouts start lower and rise 2% a year.
- **Basic Plan:** most RA savings stay in the RA and are paid out first; about 10% to 20% of RA savings form the CPF LIFE premium. Payouts fall when balances drop.

Payouts can start any time from age 65 to 70. Each year of deferral raises the payout by up to 7%. If no plan is chosen by 70 and the RA has at least $60,000, the member is placed on the Standard Plan.

Sources:
- https://www.cpf.gov.sg/member/retirement-income/monthly-payouts/cpf-life (fetched 2026-12-31)
- https://www.cpf.gov.sg/member/infohub/educational-resources/your-complete-guide-to-retirement-planning-in-singapore (2026-09-04)
- Brochure: https://www.cpf.gov.sg/content/dam/web/member/retirement/documents/OnlineBrochureEnglish.pdf

Use the official Monthly Payout Estimator for a client's own figure. Do not invent a payout.

## CPF Investment Scheme

CPFIS lets eligible members invest OA and SA savings. All investments can lose money. CPF Board does not endorse any product.

Eligibility: at least 18, not an undischarged bankrupt, more than $20,000 in OA and/or more than $40,000 in SA, and the CPFIS Self-Awareness Questionnaire completed (for new investors from 1 October 2018).

- **CPFIS-OA:** invest OA savings only after setting aside **$20,000**. Stock limit 35% and gold limit 10% of investible savings.
- **CPFIS-SA:** invest SA savings only after setting aside **$40,000**.

The first $20,000 in OA and first $40,000 in SA stay in the account so they can earn CPF interest, including extra interest.

Source: https://www.cpf.gov.sg/member/growing-your-savings/earning-higher-returns/investing-your-cpf-savings (fetched 2026-12-31)

A new CPF life-cycle investment scheme is announced for the first half of 2028. It is not yet a live product. Named field: `CPF_LIFECYCLE_SCHEME_2028`. Source: https://www.cpf.gov.sg/member/infohub/educational-resources/cpf-changes-announced-in-budget2026-and-what-it-means-for-you (2026-03-09)

Any CPFIS proposal must show the hurdle: the OA or SA interest the money gives up, plus fees, spread, and FX.

## Housing and accrued interest

OA savings can pay for a home and a housing loan. On sale or transfer, the member refunds the CPF principal used plus accrued interest (the interest those savings would have earned in the OA). If the property was pledged for the retirement sum, the pledged amount is also refunded. Below 55, the refund goes to the OA. At 55 and above, it first tops up the RA to the required retirement sum, and the rest stays in the OA.

If the property is sold at market value and proceeds cannot cover the refund, the member does not top up the shortfall in cash.

Source: https://www.cpf.gov.sg/member/home-ownership/using-your-cpf-to-buy-a-home/cpf-refund-when-selling-or-transferring-property (fetched 2026-12-31)

Housing usage limits (Valuation Limit, Withdrawal Limit) change. Named field: `CPF_HOUSING_USAGE_LIMITS`. Look them up on cpf.gov.sg before quoting.

## Top-ups, matching schemes, and tax relief

- Cash top-ups under the Retirement Sum Topping-Up Scheme (RSTU) can go to the SA (below 55) or RA (55 and above), and to MediSave, within the current caps.
- Tax relief for eligible cash top-ups: up to **$8,000** for self and **$8,000** for family members, **$16,000** in total, subject to the **$80,000** personal relief cap. Transfers from one's own CPF account do not get this relief. Top-ups that attract a Matched Retirement Savings Scheme (MRSS) grant do not get the relief from Year of Assessment 2026. Top-ups that attract a Matched MediSave Scheme (MMSS) grant do not get the relief from Year of Assessment 2027.
- MRSS: dollar-for-dollar matching, up to **$2,000** a year and **$20,000** lifetime, for eligible members.
- MMSS: matching up to **$1,000** a year for eligible members aged 55 to 70, from 2026 for five years.

Sources:
- https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-reliefs-rebates-and-deductions/tax-reliefs/central-provident-fund-(cpf)-cash-top-up-relief (fetched 2026-12-31)
- https://www.cpf.gov.sg/member/infohub/news/news-releases/cpf-related-changes-taking-place-in-2026-what-you-need-to-know
- https://www.cpf.gov.sg/member/cpf-overview

RSTU tax-relief caps for SA/RA top-ups are tied to the FRS, not the ERS. A member may still top up the RA up to the ERS; the slice above the FRS does not get this relief. Re-check the IRAS page.

## Nominations

CPF savings cannot be covered by a will. A CPF nomination says who receives the savings, and in what shares. Without a nomination, the Public Trustee distributes them under intestacy law or the Muslim inheritance certificate, and charges a fee. Marriage revokes an earlier nomination. Review the nomination after marriage, birth, or death.

Sources:
- https://www.cpf.gov.sg/member/plan-with-cpf/legacy-planning (fetched 2026-12-31)
- https://www.cpf.gov.sg/member/cpf-overview

Named field for the Public Trustee fee scale: `PUBLIC_TRUSTEE_CPF_FEE`. Look it up before quoting.

## Legend

- **BRS:** Basic Retirement Sum.
- **CPF:** Central Provident Fund.
- **CPFIS:** CPF Investment Scheme.
- **ERS:** Enhanced Retirement Sum.
- **FRS:** Full Retirement Sum.
- **MA:** MediSave Account.
- **MMSS:** Matched MediSave Scheme.
- **MRSS:** Matched Retirement Savings Scheme.
- **OA:** Ordinary Account.
- **RA:** Retirement Account.
- **RSTU:** Retirement Sum Topping-Up Scheme.
- **SA:** Special Account.
