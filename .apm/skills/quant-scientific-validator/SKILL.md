---
name: quant-scientific-validator
description: Apply the scientific method to validate, stress-test, and audit quantitative trading strategies without discretion or curve-fitting. Use when evaluating backtest results, designing validation pipelines, testing execution costs and slippage, running parameter sensitivity checks, or auditing strategy metrics before live deployment.
---

# Quant Scientific Validator

Version: 1.0 (2026-12-11)

Validate and stress-test quantitative trading strategies using strict scientific rigor, zero-discretion rules, and pessimistic execution assumptions before live capital deployment.

The quant research pipeline loads this skill for every idea. This skill states how strict a check is. The pipeline states when the check runs.

## When to Use

- Auditing backtest results for curve-fitting, lookahead bias, or unrealistic execution
- Designing a validation pipeline for a new systematic trading hypothesis
- Stress-testing strategies with slippage, commissions, and worst-case fills
- Checking parameter stability and matching statistical metrics to strategy archetypes

## Validation Workflow

### 1. State a Falsifiable Economic Hypothesis

- Define the exact structural reason the strategy should generate returns before inspecting backtest metrics (for example liquidity provision, structural mispricing, behavioral trend persistence, or a volatility risk premium).
- Codify every rule with **zero discretion**: exact entry and exit triggers, universe filters, position sizing, stop-loss mechanics, and execution timing. If a rule cannot be written in deterministic code, reject it.

### 2. Stress-Test Execution Friction and Slippage

- Include realistic commissions, borrow fees, and bid-ask slippage on every entry and exit.
- Run a **pessimistic stress test**: increase slippage assumptions by 50% to 100% and model stop-loss orders filling at worst-case prices. Discard strategies whose edge collapses under realistic friction.

### 3. Enforce Sample Size and Regime Diversity

- Require hundreds to thousands of independent trade samples. Reject conclusions drawn from small sample sizes (for example 20-50 trades). A cross-sectional book can reach that count with many names. A single ticker usually cannot.
- Verify performance across distinct market regimes: bull markets, bear markets, low-volatility periods, high-volatility spikes, and historical stress events.

### 4. Probe Timing and Parameter Sensitivity

- **Execution Lag Test:** Shift entry and exit signals forward or backward by one bar (or several seconds or minutes on intraday timeframes). If profitability vanishes with minor execution delays, the setup is too fragile for live trading.
- **Parameter Plateau Check:** Vary key lookback periods, thresholds, and stops by plus or minus 10% to 20%. Require a broad, smooth plateau of profitability rather than isolated performance spikes surrounded by losses.

### 5. Audit Metrics Against Strategy Archetype

- Judge performance against the natural return distribution of the strategy family rather than chasing maximum raw backtest return:
  - **Trend-Following / Breakout:** Expect lower win rates (20%-40%), frequent small losses, and occasional outsized winners creating upward steps in the equity curve.
  - **Mean Reversion:** Expect higher win rates (60%-70%), steady equity compounding, and rare, sharp tail-risk drawdowns.
- Flag any strategy whose metrics contradict its underlying mechanics (for example a trend-following backtest claiming an 85% or higher win rate) as likely overfitted.

### 6. Build a Portfolio of Uncorrelated Edges

- Treat every individual alpha as perishable. Avoid relying on a single strategy, market, or timeframe.
- Evaluate candidate strategies on their correlation to existing live systems and verify that the underlying instruments are publicly traded, sufficiently liquid, and amenable to clean data modeling.
- Deploy validated strategies with small initial sizing and scale gradually based on live out-of-sample tracking. The research pipeline does not place that live trade. The user does, after the verdict.

## Gotchas

- **Optimizing for peak backtest return:** Continuously adding parameters to maximize historical CAGR guarantees out-of-sample failure. Kill weak hypotheses quickly without attachment.
- **Relying solely on Sharpe ratio:** A high Sharpe ratio can mask severe left-tail crash risk (especially in mean-reversion or short-volatility systems). Always inspect max drawdown, tail losses, and recovery duration.
- **Discretionary overrides:** Allowing manual overrides during backtesting or live trading invalidates statistical validation. Execute model signals systematically.
- **Rescuing a failed baseline by parameter search:** Shopping lookbacks and thresholds after a miss is curve-fitting. The baseline has to pass on the locked rules before any plateau, walk-forward, or Monte Carlo run.

## Change log

- 1.0 (2026-12-11): First version. Testing standard for the quant research pipeline.
