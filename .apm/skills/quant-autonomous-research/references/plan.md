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
- **Objective:** <What are we trying to discover or validate?>
- **Target Assets:** `<e.g., SPY, GLD>`
- **Core Hypothesis:** <Plain-English description of the market inefficiency, signal logic, entry/exit rules, and holding period>
- **Cost & Execution Assumptions:**
  - Execution lag: Next bar open/close (`t+1` execution from `t` signal — zero lookahead)
  - Commission: `<e.g., $0.005/share or 1 bps>`
  - Slippage: `<e.g., 2 bps per side>`
- **Stopping Rule:** Maximum 5 iterations; stop early if OOS Sharpe improvement `< 0.05` across 2 consecutive iterations.

---

## 2. Data Availability & Sandbox Check
- **Data Source:** `<e.g., yfinance / cached parquet / EODHD>`
- **Symbols & Timeframe:** `<e.g., SPY, GLD | Daily OHLCV>`
- **Date Range & Split:**
  - In-Sample (Train): `<YYYY-MM-DD to YYYY-MM-DD>`
  - Out-of-Sample (Validation/Test): `<YYYY-MM-DD to YYYY-MM-DD>`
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
