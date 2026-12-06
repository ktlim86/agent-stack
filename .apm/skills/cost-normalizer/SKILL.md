---
name: cost-normalizer
description: Extracts all pricing, fees, tiers, and hidden costs from authoritative sources, normalizes them into a comparable basis, and outputs a clear cost breakdown.
---

# Cost Normalizer

Version: 1.0.0

## Change log
- 1.0.0: Initial release.

Use this skill to make costs comparable across options that price themselves differently (e.g., monthly vs. annual, flat fee vs. percentage, upfront vs. total cost of ownership).

## Execution Steps

1. **Extract All Cost Components**:
   - From the authoritative sources gathered by `feature-discoverer`, list every cost component:
     - **Loans / Finance**: Interest rate / APR, processing/origination fees, early settlement penalties, compounding frequency.
     - **Products / Hardware**: Base price, required accessories/adapters, warranty/care plans, shipping/taxes if applicable.
     - **Subscriptions / Services**: Monthly vs. annual billing, per-seat/usage overages, setup fees, cancellation terms.
2. **Normalize to a Common Basis**:
   - Convert all options to the same comparison unit (e.g., **Effective Monthly Cost**, **Annual Total**, **Total Cost of Ownership over N years**, or **Total Interest + Fees**).
   - State your normalization assumptions explicitly (e.g., "Assumes 12-month commitment" or "Assumes \$10,000 loan over 3 years").
3. **Flag Hidden Costs & Traps**:
   - Highlight introductory promo rates that jump later, auto-renewal traps, usage caps that force tier upgrades, or non-refundable fees.
4. **Output Cost Breakdown Table**:
   - Present a clear, side-by-side cost table showing base price, extra/hidden fees, and the **Normalized Cost** for each option.
