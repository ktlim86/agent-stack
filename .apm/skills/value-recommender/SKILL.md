---
name: value-recommender
description: Evaluates features, normalized costs, and genuine user review sentiment to recommend which products or services offer the best value for money with clear trade-offs.
---

# Value Recommender

Version: 1.0.0

## Change log
- 1.0.0: Initial release.

Use this skill at the end of a research comparison to synthesize features, normalized costs, and genuine user reviews into a clear, actionable **Value for Money** recommendation.

## Execution Steps

1. **Weigh Feature-to-Cost Ratio**:
   - Compare what each option delivers (from `feature-discoverer` and `comparison-matrix-builder`) against its true normalized cost (from `cost-normalizer`).
   - Factor in real-world reliability and gotchas (from `review-authenticator`) and blind spots (from `deep-review`).
2. **Identify Value Winners by Use Case**:
   - **Best Overall Value for Money**: The option that delivers the strongest core features and real-world reliability per dollar spent.
   - **Best Budget / Entry Option** (if applicable): Lowest normalized cost that still meets the user's minimum requirements.
   - **Best Premium / Power Option** (if applicable): Worth the extra cost only if the user specifically needs its standout capabilities.
3. **State Clear Trade-Offs & "Skip If" Rules**:
   - For each recommended option, explain *why* it is value for money and *when to skip it* (e.g., "Skip X if you need Y, because...").
4. **Keep It Plain & Actionable**:
   - Present the final recommendation concisely so the user can decide immediately or click through the authoritative links to verify.
