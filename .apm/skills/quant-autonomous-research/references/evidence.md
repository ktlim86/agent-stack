# Empirical Evidence & Validation Report (`evidence.md`)

- **Strategy:** `<Strategy Name>`
- **Assets Tested:** `<e.g., SPY, GLD>`
- **Branch:** `research/<YYYY-MM-DD>-<topic-slug>`
- **Final Outcome:** `Validated | Business Failure (Escalated at Iteration N)`

---

## 1. Cost, Slippage & Benchmark Assumptions
- **Benchmark:** `<e.g., Buy-and-Hold SPY or 50/50 SPY-GLD Equal Weight>`
- **Commission Model:** `<e.g., $0.005/share>`
- **Slippage Model:** `<e.g., 2 bps per trade>`
- **Execution Timing:** `<Signal generated at close t -> executed at t+1>`

---

## 2. Out-of-Sample Performance Comparison (Net of Costs)
| Iteration / Model | Period | Net CAGR | Annualized Vol | Net Sharpe | Sortino | Max Drawdown | Win Rate | Total Trades | Avg Turnover |
|---|---|---|---|---|---|---|---|---|---|
| Benchmark | `<OOS dates>` | `<X.X%>` | `<X.X%>` | `<X.XX>` | `<X.XX>` | `<-X.X%>` | `<X.X%>` | `N/A` | `N/A` |
| Iter 1 (Baseline) | `<OOS dates>` | `<X.X%>` | `<X.X%>` | `<X.XX>` | `<X.XX>` | `<-X.X%>` | `<X.X%>` | `<N>` | `<X.Xx>` |
| Iter N (Final) | `<OOS dates>` | `<X.X%>` | `<X.X%>` | `<X.XX>` | `<X.XX>` | `<-X.X%>` | `<X.X%>` | `<N>` | `<X.Xx>` |

---

## 3. Robustness, Survival & Bias Checks
- **Lookahead Perturbation Test:** `PASS | FAIL` (Perturbing future prices produced `0.0` change in historical signals)
- **Luck Test (Permutation & DSR):**
  - Signal/Block Permutation ($N \ge 1{,}000$): empirical $p$-value = `<0.0XX>` (`PASS` if $< 0.05$)
  - Deflated Sharpe Ratio (DSR): `<0.XX>` (`PASS` if $> 0.95$)
- **Walk-Forward Test:** `<N>` rolling/expanding OOS windows — Mean OOS Sharpe `<X.XX>`, % positive windows `<XX%>` (`PASS | FAIL`)
- **Monte Carlo Simulation (Bootstrap, $N \ge 1{,}000$):** 95th-pct Max DD = `<-X.X%>`, 99th-pct Max DD = `<-X.X%>`, Ruin Prob = `<X.X%>` (`PASS | FAIL`)
- **Cost Sensitivity (2x Slippage Stress Test):** `<Net Sharpe at 2x costs>`
- **Sub-Period Stability:** `<Performance across bull/bear/sideways regimes>`
- **Statistical Significance:** `<t-stat / p-value of excess returns vs. benchmark>`

---

## 4. Plain-English Takeaway
<Clear, non-jargon summary explaining whether the edge survives real-world trading costs, where the strategy works or struggles, and why.>
