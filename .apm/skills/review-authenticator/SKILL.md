---
name: review-authenticator
description: Checks real user reviews from people who have actually used a product or service, and distinguishes genuine hands-on feedback from fake, astroturfed, or affiliate-biased reviews.
---

# Review Authenticator

Version: 1.0.0

## Change log
- 1.0.0: Initial release.

Use this skill during research to check what real users say about a product or service—and to filter out fake, paid, or low-signal reviews.

## When to Use
- After `feature-discoverer` has gathered official specs and pricing.
- Before `value-recommender` makes a final recommendation, so marketing claims are tested against real-world experience.

## Genuine vs. Fake Review Signals

### Signals of a Genuine Review
- Specific, concrete details about real usage (e.g., exact workflows, edge cases, battery life under specific tasks, customer support response times, hidden friction).
- Balanced perspective: mentions both what worked and what annoyed or failed them.
- Consistent context (e.g., long-term follow-ups, verified purchase/usage context, independent community discussions like Reddit, Hacker News, or specialized forums).

### Red Flags for Fake / Biased Reviews
- **Generic Praise / Buzzwords**: Vague superlatives ("life-changing", "best ever", "10/10") with zero concrete usage details.
- **Affiliate / Sponsored Bias**: Review sites or influencers with referral links, promo codes, or "sponsored" disclosures that omit obvious flaws.
- **Burst / Astroturf Patterns**: Clusters of nearly identical phrasing or timing across multiple accounts.
- **Mismatch with Reality**: Claims that contradict official specs or known limitations.

## Execution Steps

1. **Search for Real User Reviews**:
   - Look for independent, hands-on user discussions and reviews from people who have actually used the product or service.
2. **Filter & Authenticate**:
   - Separate genuine hands-on feedback from suspected fake, sponsored, or affiliate-driven reviews.
   - Note any red flags found (e.g., heavy affiliate marketing, astroturfing, or lack of independent reviews).
3. **Synthesize Genuine Sentiment**:
   - Summarize the top **real-world pros**, **real-world cons / gotchas**, and **overall genuine user consensus** for each option.
   - Include direct links to the most informative genuine reviews/discussions so the user can inspect them.
