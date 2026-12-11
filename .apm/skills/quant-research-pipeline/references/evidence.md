# Empirical Evidence & Validation Report (`evidence.md`)

- **Strategy:** `<Strategy Name>`
- **Assets Tested:** `<e.g., SPY, GLD>`
- **Branch:** `research/<YYYY-MM-DD>-<topic-slug>`
- **Final Outcome:** `validated | killed | parked`

---

## 1. Cost, Slippage & Benchmark Assumptions
- **Benchmark:** `<e.g., Buy-and-Hold SPY or 50/50 SPY-GLD Equal Weight>`
- **Commission Model:** `<e.g., $0.005/share>`
- **Slippage Model:** `<e.g., 2 bps per trade>`
- **Execution Timing:** `<Signal generated at close t -> executed at t+1>`

---

## 2. Baseline backtests (in-sample and validation only; held-out stays sealed)
| Iteration / Model | Period | Net CAGR | Annualized Vol | Net Sharpe | Sortino | Max Drawdown | Win Rate | Total Trades | Avg Turnover |
|---|---|---|---|---|---|---|---|---|---|
| Benchmark | `<validation dates>` | `<X.X%>` | `<X.X%>` | `<X.XX>` | `<X.XX>` | `<-X.X%>` | `<X.X%>` | `N/A` | `N/A` |
| Baseline 1 | `<validation dates>` | `<X.X%>` | `<X.X%>` | `<X.XX>` | `<X.XX>` | `<-X.X%>` | `<X.X%>` | `<N>` | `<X.Xx>` |
| Baseline N | `<validation dates>` | `<X.X%>` | `<X.X%>` | `<X.XX>` | `<X.XX>` | `<-X.X%>` | `<X.X%>` | `<N>` | `<X.Xx>` |

---

## 3. Parameter tests (run only after a baseline PASS)
- **Lookahead Perturbation Test (from the code review):** `PASS | FAIL` (Perturbing future prices produced `0.0` change in historical signals)
- **Execution lag (one bar):** `<Net Sharpe>` (`PASS | FAIL`)
- **Parameter plateau (±10% to ±20%):** `<smooth region | isolated spike>` (`PASS | FAIL`)
- **Luck Test (Permutation & DSR):**
  - Signal/Block Permutation ($N \ge 1{,}000$): empirical $p$-value = `<0.0XX>` (`PASS` if $< 0.05$)
  - Deflated Sharpe Ratio (DSR): `<0.XX>` (`PASS` if $> 0.95$)
- **Walk-Forward Test:** `<N>` rolling/expanding OOS windows — Mean OOS Sharpe `<X.XX>`, % positive windows `<XX%>` (`PASS | FAIL`)
- **Monte Carlo Simulation (Bootstrap, $N \ge 1{,}000$):** 95th-pct Max DD = `<-X.X%>`, 99th-pct Max DD = `<-X.X%>`, Ruin Prob = `<X.X%>` (`PASS | FAIL`)
- **Cost Sensitivity (2x Slippage Stress Test):** `<Net Sharpe at 2x costs>`
- **Sub-Period Stability:** `<Performance across bull/bear/sideways regimes>`
- **Statistical Significance:** `<t-stat / p-value of excess returns vs. benchmark>`

---

## 4. Why this edge exists
Write this only after section 3 passes. It must match the locked hypothesis.

- **Pain that keeps the edge in place:** `<career risk, tracking error, crash reversal, structural limit, or other>`
- **Who loses if this is true:** `<the other side of the trade>`
- **What would prove this reason false:** `<observation>`
- **Agrees with the locked hypothesis:** `Yes | No`

## 5. Verdict
- **Held-out run (once, then frozen):** `<dates>` — Net Sharpe `<X.XX>`, Max DD `<-X.X%>` — `PASS | FAIL`
- **Data-science work check:** `PASS | FAIL`
- **Verdict:** `validated | killed | parked`
- **Reason:** `<one paragraph>`

## 6. Plain-English Takeaway
<What was tested, what passed or failed, why the edge does or does not exist, and the verdict.>
