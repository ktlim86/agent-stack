# Research Plan (PRD): PLAN_<YYYY> — <Strategy / Idea Name>

## Tracking Metadata
- **Plan ID:** `PLAN_<YYYY>`
- **GitHub Project / Issue URL:** `<https://github.com/users/<owner>/projects/<num> | Issue #...>`
- **Branch:** `research/<YYYY-MM-DD>-<topic-slug>`
- **Trigger:** `<Manual Prompt | Scheduled Job>`
- **Status:** `Draft | In Progress | Self-Reviewed | Completed | Escalated`
- **Created Date:** `<YYYY-MM-DD>`
- **Updated Date:** `<YYYY-MM-DD>`
- **Completion Date:** `<YYYY-MM-DD | N/A>`
- **Commit URL:** `<https://github.com/<owner>/<repo>/commit/<sha>>`

---

## 1. Problem Statement & Trading Hypothesis
Lock this section before any backtest. Do not edit it to fit a result.

- **Objective:** <What are we trying to discover or validate?>
- **Family:** `<momentum | value-momentum | other>`
- **Target Assets / Universe:** `<e.g., SPY, GLD, or a named stock universe>`
- **Core Hypothesis:** <Why the edge should exist, who is on the losing side, and what result would disprove it>
- **Rules with no discretion:** <Entry, exit, size, and fill timing, each specific enough to code>
- **Momentum choices (only if family is momentum or value-momentum):** <Ranking window, skip-month, concentration, rebalance, mix vs integrate>
- **Pass levels (locked):**
  - Baseline: `<metric and hurdle>`
  - Walk-forward: `<hurdle>`
  - Monte Carlo: `<drawdown and ruin bounds>`
  - Parameter plateau: `<region, not a single spike>`
- **Sample-size floor:** `<minimum independent trades>`
- **Cost & Execution Assumptions:**
  - Execution lag: Next bar (`t+1` fill from a `t` signal — zero lookahead)
  - Commission: `<e.g., $0.005/share or 1 bps>`
  - Slippage: `<e.g., 2 bps per side>`
  - Pessimistic slippage: `<1.5x to 2x the base slippage>`
- **Date split:**
  - In-sample: `<YYYY-MM-DD to YYYY-MM-DD>`
  - Validation: `<YYYY-MM-DD to YYYY-MM-DD>`
  - Held-out (sealed until the verdict): `<YYYY-MM-DD to YYYY-MM-DD>`
- **Attempt cap:** 5 failed business baselines. A 6th baseline needs the user. Parameter search is not a legal repair.

---

## 1b. Stage status

| Stage | Status | PASS / FAIL | Commit |
|---|---|---|---|
| 1 Hypothesis | `Todo` | | |
| 2 Code | `Todo` | | |
| 3 Review | `Todo` | | |
| 4 Baseline backtest | `Todo` | | |
| 5 Parameter tests | `Blocked until baseline PASS` | | |
| 6 Why the edge exists | `Blocked until parameter PASS` | | |
| 7 Verdict | `Todo` | | |

## 2. Data Availability & Sandbox Check
- **Data Source:** `<e.g., yfinance / cached parquet / EODHD>`
- **Symbols & Timeframe:** `<e.g., SPY, GLD | Daily OHLCV>`
- **Date Range & Split:** Use the locked split in section 1. Do not open the held-out range here.
- **Data Quality Checks:**
  - [ ] All requested tickers resolved with non-empty history
  - [ ] Corporate actions (splits/dividends) adjusted properly
  - [ ] Missing bars / NaNs / zero-volume anomalies checked and handled

---

## 3. Reusability & SOLID/DRY Audit
- **Existing Code Reused:**
  - `<path/to/existing_module.py>` — `<what function/class is reused and why>`
- **New Abstractions Justified:**
  - `<path/to/new_module.py>` — `<single responsibility; why existing code cannot cover it without violating SRP>`
- **DRY Verification:** Confirmed no duplicate data loaders, indicator formulas, or performance metric calculations exist.

---

## 4. Module Dependency Map
- `<data_module.py>` *(no internal strategy dependencies)*
- `<feature_or_signal_module.py>` -> **depends on** `<data_module.py>`
- `<strategy_module.py>` -> **depends on** `<feature_or_signal_module.py>`
- `<backtest_runner.py>` -> **depends on** `<strategy_module.py>`, `<cost_model.py>`

---

## 5. Code & Test Case Change Manifest
| File Path | Action (`Created` / `Updated` / `Deleted`) | Depends On | Mapped Test Case(s) | Status |
|---|---|---|---|---|
| `src/.../signal.py` | Created | `data.py` | `test_signal_no_lookahead`, `test_signal_edge_cases` | Pending |
| `src/.../strategy.py` | Created | `signal.py` | `test_position_sizing_bounds` | Pending |
| `tests/unit/test_signal.py` | Created | `signal.py` | Unit suite for `signal.py` | Pending |
| `tests/e2e/test_strategy_e2e.py` | Created | `strategy.py`, `backtest.py` | End-to-end pipeline verification | Pending |

---

## 6. How to Run & How to Check
- **Install / Sync Sandbox Environment:**
  ```bash
  uv sync
  ```
- **Run Unit Tests:**
  ```bash
  uv run pytest tests/unit -v
  ```
- **Run E2E Tests:**
  ```bash
  uv run pytest tests/e2e -v
  ```
- **Run Strategy Backtest:**
  ```bash
  uv run python -m <package.module> --symbols <SPY GLD>
  ```
- **Verification Checklist:**
  - [ ] All unit tests pass (including lookahead-bias perturbation test)
  - [ ] All E2E tests pass with transaction costs enabled
  - [ ] All files committed incrementally to `research/<YYYY-MM-DD>-<topic-slug>`
  - [ ] `env.md`, `ledger.md`, `evidence.md`, and `mistakes.md` updated

---

## 7. Pre-Execution Self-Review Gate
- [ ] **Lookahead Audit:** Verified every feature/signal uses `.shift(1)` or strictly historical windows (`<= t`) before computing `t+1` returns.
- [ ] **Edge-Case Audit:** Checked NaN handling, divide-by-zero guards, empty slices, and single-asset vs. multi-asset alignment.
- [ ] **SOLID/DRY Audit:** Functions are small, single-purpose, type-annotated, and reusable across future strategies.
- [ ] **Bugs Caught During Self-Review:** `<List any bugs caught and fixed before running analysis, or "None">`

---

## 8. Task Breakdown (`TASK_XXXX.md`)
Each task below is tracked in `TASK_<XXXX>.md` and synced to the GitHub Project.

| Task ID | Title | Status | Created Date | Updated Date | Completion Date | Commit URL | GitHub Project Item |
|---|---|---|---|---|---|---|---|
| `TASK_0001` | `<e.g., Data ingestion & quality checks>` | `Todo` | `<YYYY-MM-DD>` | `<YYYY-MM-DD>` | `N/A` | `<commit-url>` | `<issue-or-project-url>` |
| `TASK_0002` | `<e.g., Signal implementation & unit tests>` | `Todo` | `<YYYY-MM-DD>` | `<YYYY-MM-DD>` | `N/A` | `<commit-url>` | `<issue-or-project-url>` |
