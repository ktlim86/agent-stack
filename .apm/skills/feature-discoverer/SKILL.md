---
name: feature-discoverer
description: Searches the internet using only authoritative, official sources to discover features, specs, tiers, and pricing for any product, service, loan, or subscription, and outputs direct official links for cross-checking.
---

# Feature Discoverer

Version: 1.0.0

## Change log
- 1.0.0: Initial release.

Use this skill at the start of any comparison or research task to gather accurate, up-to-date features, specifications, tiers, and pricing directly from official sources.

## Strict Authoritative Source Rule
1. **Official Sources Only**: You MUST use the official, authoritative primary source for each item being compared:
   - **Banks / Loans / Financial Products**: Official bank website, official product disclosure sheet (PDS), or central bank / regulator filings.
   - **Hardware / Physical Products (e.g., laptops, phones)**: Official manufacturer specification and store pages.
   - **Software / Subscriptions (e.g., Gemini, Grok, SaaS)**: Official product, features, and pricing pages.
   - **Services**: Official service provider website and published terms/rate cards.
2. **No Third-Party Comparison Sites**: Do NOT use third-party blogs, affiliate roundups, aggregator sites, or "best X of 2026" listicles to source features or pricing. If an official source cannot be found or accessed for a specific feature, mark it `[UNVERIFIED - NO OFFICIAL SOURCE]` rather than substituting a third-party claim.
3. **Output Links for Cross-Checking**: Every item and key claim MUST include the direct URL to the authoritative source so the user can cross-check it.

## Execution Steps

1. **Define Comparison Dimensions**:
   - Identify the category (e.g., bank loan, laptop, AI subscription, service) and list the core dimensions that matter for a fair comparison (e.g., interest rate / APR, lock-in period, fees; CPU, RAM, battery, weight; context window, usage limits, integrations, pricing tiers).
2. **Locate Authoritative Sources**:
   - Search for the official domain for each option being compared.
   - Verify you are on the official product/pricing/spec page (and check regional relevance, e.g., country-specific bank or store pages).
3. **Extract Features & Pricing**:
   - Record all relevant features, limits, tiers, and stated costs exactly as published on the official page.
   - Tag each extracted fact as `[MEASURED]` with its direct official URL.
4. **Output Detailed Feature-by-Feature Matrix First**:
   - Do NOT collapse features into a short summary. Break down every capability into its own row (e.g., Text/Reasoning, Image Generation, Video Generation, Voice Mode, Coding/Agents, Context/Limits, Storage/Ecosystem Perks) with columns for each option.
   - Include an **Authoritative Sources** row or section with the exact official URLs used for cross-checking.
