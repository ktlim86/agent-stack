---
name: quant-autonomous-research
description: >
  Autonomous cloud-sandbox quantitative trading research workflow.
  Use when asked to discover, research, formulate, backtest, or iterate on
  a quantitative trading strategy or signal (e.g., "find me a momentum trading strategy",
  "test momentum for SPY/GLD", "test a Hawkes process on SPY", or scheduled research jobs).
  Enforces dedicated research branches, PRD-style PLAN_YYYY.md and TASK_XXXX.md tracking,
  lookahead-bias and cost-realism safeguards, structured env/ledger/mistakes/evidence logs,
  a 5-iteration stopping cap, a Survival & Robustness Gate (Luck Test, Walk-Forward, Monte Carlo),
  Technical vs. Business failure routing, and plain-English reporting. Delegates general coding,
  testing, git, and review standards to write-clean-codes, git, and deep-review.
  Do NOT trigger for general finance definitions, non-strategy Q&A, or live order execution.
---

# Autonomous Quantitative Research Workflow

Version: 1.0 (2026-11-29)

## Required Skills (Dependencies)
Load and follow these companion skills alongside this workflow:

| Skill | Purpose in This Workflow |
|---|---|
| `write-clean-codes` | SOLID/DRY code, detailed comments, static linting, and isolated unit/E2E tests (Phase 2). |
| `git` | Dedicated research branches, incremental commits, and PR/MR workflow (Phases 1–4). |
| `deep-review` | Pre-execution self-review and adversarial critique before backtesting or reporting (Phase 2). |
| `data-science-work-check` | Scrutinize quant data science results before reporting or approving (Phase 3). |
| `simple-english` | Plain-English final summary of results and metrics (Phase 5). |

---

## Core Operating Principles
1. **Cloud Sandbox Default:** Execute all discovery, data fetching, testing, and backtesting inside the cloud sandbox using `uv` and Python unless the user explicitly specifies a local environment. Document exact runtime details in `env.md`.
2. **Engineering Standards Delegation:** Follow the `write-clean-codes` skill for SOLID/DRY architecture, modular Python, unit/E2E testing, and zero-bypass test discipline; follow `git` for incremental branching/commits and `deep-review` for pre-execution review.
3. **Quant Realism & No Lookahead:** Never run a strategy backtest until `PLAN_<YYYY>.md` is written, market data availability and corporate actions are verified, lookahead-bias perturbation tests pass, and realistic transaction costs and slippage are enabled.
4. **Survival & Robustness Gate:** Any candidate strategy that exceeds expectations must pass the Luck Test, Walk-Forward Test, and Monte Carlo Simulation before being declared validated.
5. **Plain-English Final Output:** Present final results clearly in simple, jargon-free English backed by exact metrics, `ledger.md` references, and direct GitHub branch/file/commit links.

---

## Mandatory Directory & Artifact Structure
For every research task, create a dedicated folder inside the research branch:
`research/<YYYY-MM-DD>-<topic-slug>/`
- `PLAN_<YYYY>.md` — Product Requirement Document (PRD) with running number `YYYY`, tracking metadata (status, created/updated/completion dates, commit URL, GitHub Project link), data check, SOLID/DRY audit, dependency map, file/test change manifest, CLI commands, self-review checklist, and task breakdown (template: `references/plan.md`).
- `TASK_<XXXX>.md` — Individual task breakdown files with running number `XXXX` derived from `PLAN_<YYYY>.md`, each tracked in GitHub Project with status, created/updated/completion dates, and commit URL (template: `references/task.md`).
- `env.md` — Python version, `uv` lock/environment details, OS/sandbox specs, and market data source configuration (template: `references/env.md`).
- `ledger.md` — Chronological log of every plan step, test run, commit hash, and iteration result (template: `references/ledger.md`).
- `mistakes.md` — Root-cause log of every technical bug, lookahead leakage, test failure, and code fix (template: `references/mistakes.md`).
- `evidence.md` — Out-of-sample performance metrics, transaction cost/slippage assumptions, benchmark comparisons, and statistical checks (template: `references/evidence.md`).

---

## Step-by-Step Execution Protocol

### Phase 1: Branch Setup, Environment & PRD (`PLAN_<YYYY>.md` -> `TASK_<XXXX>.md`)
1. **Create Dedicated Git Branch:**
   - Checkout a new branch from `main`: `git checkout -b research/<YYYY-MM-DD>-<topic-slug>`.
2. **Document Environment (`env.md`):**
   - Copy `references/env.md` into the research folder and populate exact `python --version`, `uv --version`, installed packages, and active data sources.
3. **Check Data Availability First:**
   - Verify whether historical data for the requested assets (e.g., `SPY`, `GLD`) and timeframe exists in cache or can be fetched cleanly in the sandbox. Record date ranges, missing values, and corporate-action adjustments in `PLAN_<YYYY>.md`.
4. **SOLID/DRY Reusability & Dependency Audit:**
   - Search the codebase for existing modules. Document in `PLAN_<YYYY>.md`:
     - Which existing files will be reused or extended.
     - Exact module dependency graph (`Module A -> depends on Module B`).
     - Initial File & Test Case Manifest (`Created`, `Updated`, `Deleted`) mapping every test case to its target source file.
5. **Break Down into `TASK_<XXXX>.md` & Sync to GitHub Project:**
   - Break `PLAN_<YYYY>.md` into `TASK_<XXXX>.md` files (using `references/task.md`).
   - Place both `PLAN_<YYYY>.md` and `TASK_<XXXX>.md` in the GitHub Project for tracking, keeping `Status`, `Created Date`, `Updated Date`, `Completion Date`, and `Commit URL` up to date on every milestone.
6. **Commit Milestone 1:**
   - Stage `env.md`, `PLAN_<YYYY>.md`, `TASK_<XXXX>.md`, and initial `ledger.md`, then commit and push to GitHub:
     `git commit -m "docs(research): init PLAN_<YYYY>, TASK_<XXXX>, env.md, and ledger for <topic>"` and `git push -u origin <branch>`.

---

### Phase 2: Quant Implementation, Lookahead Testing & Self-Review
Follow `write-clean-codes` for modular code/testing structure and `git` for incremental commits, while enforcing these quant-specific requirements:
1. **Separate Quant Responsibilities:** Keep data validation, signal generation, position sizing, and cost-aware execution cleanly separated.
2. **Quant-Specific Tests:**
   - **Mandatory Lookahead-Bias Perturbation Test:** Modifying future prices at `t+1..t+N` must produce identical signals at `<= t`.
   - **E2E Pipeline Test:** Verify the full pipeline from data ingestion through `signal.shift(1)` execution, commission/slippage deduction, and metric output.
   - Update the File & Test Case Manifest in `PLAN_<YYYY>.md` and log test runs in `ledger.md`.
3. **Quant Pre-Execution Audit (with `deep-review`):**
   - Verify zero lookahead bias / off-by-one execution lag (`signal.shift(1)` before applying returns).
   - Verify survivorship-bias handling, corporate-action adjustments (splits/dividends), and realistic slippage/commission assumptions.
   - Log any defects found in `mistakes.md` and resolve before running Phase 3.

---

### Phase 3: Autonomous Iteration Loop (Max 5 Iterations)
Run the strategy evaluation loop for **up to 5 iterations**:
1. **Execute Backtest & Validation:**
   - Run the strategy script via `uv run python ...` with realistic transaction costs and slippage enabled by default.
   - Record train vs. out-of-sample (OOS) metrics (CAGR, Sharpe, Sortino, Max Drawdown, Win Rate, Turnover, Trade Count) in `evidence.md` and `ledger.md`.
2. **Commit Each Iteration Incrementally:**
   - After each iteration, commit code updates, updated `plan.md` manifest, `ledger.md`, and `evidence.md`, and push to GitHub (`exp(iter-N): <hypothesis change and OOS result>`).
3. **Evaluate Stopping Criteria:**
   - **Early Convergence Stop:** Stop if the strategy achieves strong, validated OOS performance and marginal improvement across consecutive iterations is negligible (`< 0.05` OOS Sharpe gain).
   - **5-Iteration Cap:** If **5 iterations** complete without meaningful improvement, **STOP immediately**. Do not run Iteration 6 without user approval.
4. **Survival & Robustness Gate (Required When an Iteration Exceeds Expectations):**
   Before declaring any candidate strategy validated, run all three survival checks and log the results in `evidence.md` and `ledger.md`:
   - **Luck Test:** Run a signal/block-permutation test ($N \ge 1{,}000$ shuffles, require empirical $p < 0.05$) and compute the Deflated Sharpe Ratio (require $\text{DSR} > 0.95$) to rule out random timing and multiple-testing luck.
   - **Walk-Forward Test:** Validate across rolling or expanding OOS windows (with strict no-leakage boundaries) to confirm the edge survives across different market regimes.
   - **Monte Carlo Simulation:** Run trade or block-bootstrap resampling ($N \ge 1{,}000$ paths) to verify 95th/99th-percentile max drawdown and ruin probability stay within acceptable bounds.
   - Commit the survival test scripts and `evidence.md` / `ledger.md` updates. If the strategy fails these checks, treat it as a **Business Failure** (or refine if iteration budget remains) rather than promoting it.

---

### Phase 4: Failure Classification & Routing
Whenever an iteration, test, or validation gate fails, classify it strictly as **Technical** or **Business**:

1. **Technical Failure (Auto-Fix — Do Not Interrupt User):**
   - *Examples:* Lookahead bias detected, failing unit or E2E test, schema mismatch, NaN propagation, division by zero, API timeout, or SOLID/DRY lint violation.
   - *Action:* Diagnose root cause, fix the code/tests, log the full incident and fix in `mistakes.md` and `ledger.md`, re-run unit + E2E tests until green, commit & push the fix, and continue the workflow.
2. **Business Failure (Halt & Escalate to User):**
   - *Examples:* Code and tests pass cleanly, but post-cost OOS Sharpe/return fails hurdle rates after 5 iterations, trade count is too low for statistical significance, transaction costs erase gross alpha, or no viable strategy is found within the 5-iteration budget.
   - *Action:* Stop execution, commit all final ledgers (`plan.md`, `ledger.md`, `evidence.md`, `mistakes.md`) to GitHub, explain the findings in plain English, and ask the user how to proceed (e.g., change asset universe, adjust timeframe/holding period, relax constraints, or archive).
   - *Skill Enhancement Rule:* If the user reviews a Business Failure and deems the root cause to be a missing technical safeguard or workflow gap, update `SKILL.md` so future runs catch it automatically.

---

### Phase 5: Final Report in Simple English
When finished (either converged or stopped at Iteration 5), deliver a clear, plain-English summary covering:
1. **What Was Tested & Why:** Plain-English explanation of the hypothesis and how the strategy works.
2. **How It Was Built & Verified:** Summary of reusable modules, unit/E2E tests, self-review catches, and how to run/verify the code (`uv run ...`).
3. **What Happened Across Iterations:** Concise walkthrough of Iterations 1–N, key numbers (before and after costs), and whether it succeeded or hit a Business Failure.
4. **GitHub Audit Trail:** Direct branch name, commit hashes, and paths to `plan.md`, `env.md`, `ledger.md`, `mistakes.md`, `evidence.md`, source files, and test files.
5. **Next Step / Question (if stopped at 5 iterations or Business Failure):** Clear options for user input.


## Change log
- 1.0 (2026-11-29): Initial release.