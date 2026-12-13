---
name: momentum-strategy-architect
description: Design and audit cross-sectional momentum and value-momentum factor trading strategies using institutional quantitative principles. Use when building, reviewing, or refining momentum trading rules, relative strength rankings, portfolio concentration, rebalance cadence, or value-momentum combinations.
---

# Momentum Strategy Architect

Version: 1.1 (2026-12-13)

Design and audit systematic momentum and value-momentum trading strategies grounded in empirical finance principles (such as Wesley Gray's quantitative momentum framework).

The `quant-mode` skill loads this skill only when the idea is cross-sectional momentum or value combined with momentum. It does not apply to other families.

## When to Use

- Designing a new cross-sectional momentum or relative strength strategy
- Auditing an existing momentum strategy for structural flaws, overfitting, or capacity trade-offs
- Combining value and momentum factors in a single portfolio (blending vs. integrating)
- Evaluating drawdown behavior and recovery expectations for factor portfolios

## Core Principles and Workflow

### 1. Define Cross-Sectional Relative Strength Clearly

- Rank assets across a defined universe based on cumulative past return (for example 12-1 month return, skipping the most recent month to avoid short-term reversal noise).
- Evaluate strength **relatively**, not absolutely. A stock down 10% in a bear market where peers are down 50% still exhibits top relative strength.
- Apply quality or path filters where appropriate (for example smooth, steady gains over jumpy lottery-like spikes) and sector-neutralize inputs if avoiding persistent sector tilts.

### 2. Verify the Economic Pain (Risk Premia)

- Before trusting a backtest, articulate *why* the edge persists and what discomfort prevents large institutions from arbitraging it away (for example career risk, painful multi-year tracking error, or sharp crash reversals).
- If you cannot identify the underlying risk or behavioral friction ("no pain, no gain"), treat the backtest edge as suspect. In `quant-mode` this check is locked as a claim in the hypothesis, then answered again after parameter tests. A missing answer kills the idea.

### 3. Calibrate Concentration and Turnover to Capital Size

- Recognise the inverse relationship between portfolio capacity and expected factor return: more concentrated portfolios (for example top 30-50 names vs. top 500) and faster rebalancing (monthly vs. annually) capture stronger momentum premiums.
- Match concentration to actual capital constraints. Smaller accounts can exploit higher concentration and turnover that multi-billion-dollar funds cannot execute without market impact, provided volatility is managed.

### 4. Enforce Simplicity Over Complex Optimization

- Favor simple, structurally sound rules over multi-filter, curve-fitted models.
- Never force contradictory philosophies (such as mean reversion and trend-following) into a single hybrid entry signal. Keep distinct edges in separate strategy sleeves.
- Reject complex macro regime-switching rules unless supported by strong out-of-sample structural evidence.

### 5. Pair Momentum with Value for Diversification

- Combine value (for example EBIT/EV, Free Cash Flow Yield) and momentum (12-1 month return) to smooth equity curves through negative factor correlation.
- Choose the integration method intentionally:
  - **Portfolio-Level Blending (Mix):** Run separate value and momentum sleeves (for example 50/50) with independent rebalance schedules (monthly for momentum, quarterly or semi-annually for value) to preserve pure tail exposure.
  - **Signal-Level Integration (Integrate):** Standardize both factors cross-sectionally (Z-scores or percentile ranks) and average them to reduce turnover and filter out value traps.

### 6. Set Realistic Drawdown and Recovery Expectations

- Do not attempt to engineer away all market beta drawdowns. Over-filtering destroys momentum alpha.
- Evaluate momentum strategies on **recovery speed** after market crashes rather than expecting immunity from broad equity sell-offs.

## Gotchas

- **Including the most recent month:** Using raw 12-month returns without skipping month `t-1` exposes the strategy to short-term bid-ask bounce and 1-month mean-reversion drag.
- **Over-filtering drawdowns:** Adding stop-losses or macro filters to avoid every historical crash typically curves-fits to past crises and erodes long-term compounding.
- **Mixing value and momentum into one complex trigger:** Blending entries into complicated conditional rules sacrifices the clean diversification benefit of holding both factors.

## Change log

- 1.0 (2026-12-11): First version. Family skill for the quant research pipeline.
- 1.1 (2026-12-13): Point the two mentions of the removed quant research pipeline at `quant-mode`.
