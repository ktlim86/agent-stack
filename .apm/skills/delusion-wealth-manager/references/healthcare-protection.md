# Healthcare and protection

Re-check every figure live. As-of date: **2026-12-31**.

## MediSave

MediSave is the CPF MediSave Account (MA). It pays approved hospital, day-surgery, and some outpatient costs, and approved insurance premiums. It is a savings account, not insurance.

Basic Healthcare Sum (BHS):
- From 1 January 2027, members below 65: **$83,000**.
- Members who turn 65 in 2027: BHS fixed at **$83,000** for life.
- 2026 BHS for members below 65 was **$79,000**.
- Members who reached 65 in 2025 have a fixed BHS of **$75,500** (IRAS page).

Contributions above the BHS move to the member's other CPF accounts. A member below the BHS can still use MediSave for approved expenses.

Sources:
- https://www.cpf.gov.sg/member/infohub/news/news-releases/cpf-interest-rates-from-1-january-to-31-march-2027-and-basic-healthcare-sum-for-2027 (2026-12-15)
- https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-reliefs-rebates-and-deductions/tax-reliefs/central-provident-fund-(cpf)-cash-top-up-relief
- https://www.moh.gov.sg/managing-expenses/schemes-and-subsidies/medisave/ (updated 2026-04-16)

### MediSave withdrawal limits (inpatient)

Source: https://www.moh.gov.sg/managing-expenses/schemes-and-subsidies/medisave/inpatient-care/ (updated 2026-08-27)

- Inpatient daily hospital charges: up to **$1,130** a day for the first two days, then **$400** a day.
- Psychiatric inpatient: **$1,130** a day for the first two days, then **$230** a day.
- Approved day surgery: up to **$830** a day, plus the surgical limit.
- Surgical limits run from **$240** (table 1A) to **$5,290** (table 7C). Look up the Table of Surgical Procedures for the procedure.
- Community hospital: up to **$250** a day.
- Convalescent hospital: up to **$50** a day, maximum **$3,000** a year.
- Geriatric day hospital: up to **$150** a day, maximum **$3,000** a year.

### Outpatient chronic care

Until 31 December 2026 the outpatient scheme is MediSave500 / MediSave700: **$500** a year, or **$700** for complex chronic conditions. From 1 January 2027 it is renamed MediSave Chronic and Preventive Care, with limits of **$700** and **$1,000**. Flexi-MediSave adds **$400** a year for patients aged 60 and above.

Sources:
- https://www.moh.gov.sg/managing-expenses/schemes-and-subsidies/medisave/outpatient-care/ (updated 2026-12-09; still describes the 2026 limits)
- https://www.cpf.gov.sg/member/infohub/educational-resources/cpf-changes-announced-in-budget2026-and-what-it-means-for-you
- https://hpp.moh.gov.sg/guidelines/medisave-for-chronic-disease-management-programme/ (2026-10-08)

## MediShield Life

MediShield Life is national health insurance for large hospital bills and selected costly outpatient treatments. It is sized for subsidised Class B2/C wards. Premiums are fully payable by MediSave, with no withdrawal limit. Family members may use MediSave to help.

Premium table for policy start or renewal on or after 1 April 2025, before subsidies, inclusive of 9% GST. Age is age next birthday.

| Age next birthday | Annual premium | Age next birthday | Annual premium |
|---|---|---|---|
| 1–20 | $200 | 74–75 | $1,816 |
| 21–30 | $295 | 76–78 | $2,027 |
| 31–40 | $503 | 79–80 | $2,187 |
| 41–50 | $637 | 81–83 | $2,303 |
| 51–60 | $903 | 84–85 | $2,616 |
| 61–65 | $1,131 | 86–88 | $2,785 |
| 66–70 | $1,326 | 89–90 | $2,785 |
| 71–73 | $1,643 | Above 90 | $2,826 |

Subsidies depend on income, Annual Value, citizenship, and Pioneer or Merdeka Generation status. Look up the live subsidy tables. Do not invent a subsidised premium.

Source: https://www.moh.gov.sg/managing-expenses/schemes-and-subsidies/medishield-life/medishield-life-premium-and-subsidy-tables/ (updated 2025-10-01; page footer 2026-12-31)

Named field if a later premium schedule is published: `MEDISHIELD_LIFE_PREMIUM_SCHEDULE`

## Integrated Shield Plan

An Integrated Shield Plan (IP) is private insurance on top of MediShield Life. It has two parts: the MediShield Life component, and a private component for higher ward classes or private hospitals. MediShield Life stays in force for life, including pre-existing conditions, even if the private component excludes them.

The MediShield Life component is fully payable by MediSave. The private component is payable by MediSave only up to the Additional Withdrawal Limits:
- **$300** a year, age 40 and below on next birthday
- **$600** a year, age 41 to 70
- **$900** a year, age 71 and above

Any excess is paid in cash. IP premiums rise with age. Check long-term affordability, including after retirement, before treating an IP as a sleep-at-night need.

Source: https://www.moh.gov.sg/managing-expenses/schemes-and-subsidies/integrated-shield-plans/about-integrated-shield-plans/ (updated 2026-04-30)

A specific IP recommendation needs a MAS-licensed representative.

## CareShield Life

CareShield Life is national long-term care insurance. It pays a monthly cash benefit when the insured cannot do a set number of activities of daily living (severe disability). Premiums are fully payable by MediSave. Singapore Citizens and Permanent Residents born in 1980 or later are auto-enrolled at age 30. From 1 January 2026, people born in 1979 or earlier can enrol only if they have no pre-existing disability.

Enhanced monthly payouts (rise until age 67 or until a claim, whichever is first):

| Year | Enhanced monthly payout |
|---|---|
| 2026 | $689 |
| 2027 | $717 |
| 2028 | $745 |
| 2029 | $775 |
| 2030 | $806 |

Personal premiums vary. Use the CareShield Life premium checker. Do not invent a premium. Named field: `CARESHIELD_LIFE_PREMIUM_CHECKER`.

Sources:
- https://www.cpf.gov.sg/member/infohub/news/news-releases/cpf-related-changes-taking-place-in-2026-what-you-need-to-know
- https://www.moh.gov.sg/managing-expenses/schemes-and-subsidies/careshield-life/careshield-life-2025-review-faqs/ (updated 2025-08-27)

CareShield Life Supplements are private products. A specific supplement recommendation needs a licensed representative.

## Other protection the plan must check

These are product types, not recommendations:
- Term life: pays if the insured dies within the term. Often the cheapest way to cover a temporary need, such as a mortgage or young children.
- Whole life: lifelong cover, usually with a cash value. Higher premiums.
- Critical illness: pays a lump sum on a defined illness.
- Disability income: replaces part of income if the insured cannot work.
- Dependants' Protection Scheme: a CPF term-life scheme. Look up current cover and premium on cpf.gov.sg. Named field: `DPS_COVER_AND_PREMIUM`.

MoneySense: review insurance every two years or after a life event. Life policies have a 14-day free-look period. Source: https://www.moneysense.gov.sg/interpreting-your-insurance-documents/ (updated 2026-05-11)

## Legend

- **BHS:** Basic Healthcare Sum.
- **GST:** Goods and Services Tax.
- **IP:** Integrated Shield Plan.
- **MA:** MediSave Account.
- **MAS:** Monetary Authority of Singapore.
