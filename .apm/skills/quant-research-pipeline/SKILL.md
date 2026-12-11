---
name: quant-research-pipeline
description: >
  Use for every quant trading idea, from the first hypothesis through code,
  review, backtest, parameter tests, and a verdict. This is the single pipeline
  that replaces quant-idea-pipeline and quant-autonomous-research. Load
  quant-scientific-validator for the testing standard. Load
  momentum-strategy-architect when the idea is cross-sectional momentum or
  value combined with momentum.
---

# Quant research pipeline

Version: 1.0 (2026-12-11)

One pipeline for a quant idea. It covers both a human-gated idea and an autonomous research run. `quant-idea-pipeline` and `quant-autonomous-research` now point here. Do not run those old stage lists.

## The loop

1. **Research and hypothesis.** Lock the idea before any result exists.
2. **Code the hypothesis.** Every rule is deterministic code.
3. **Review and verify the code.** Tests pass. No backtest yet.
4. **Baseline backtest.** One run of the locked rules.
5. **If the baseline fails:** say why, change one thing, review that change, and run the baseline again. Repeat until it passes or the attempt cap is spent. Do not start parameter tests.
6. **If the baseline passes:** parameter tests. Walk-forward, Monte Carlo, and a parameter plateau, plus the other checks in `quant-scientific-validator`.
7. **Why this edge exists.** Name the pain that stops the edge from being traded away. This answer has to match the locked hypothesis.
8. **Verdict.** Validated, killed, or parked. A sealed out-of-sample run happens once here. The user decides before any live capital.

```text
hypothesis -> code -> review
                 -> baseline backtest
                      | fail: why it failed -> one change -> review -> baseline
                      | pass: parameter tests -> why the edge exists -> verdict
```

## Rules

- Pass levels, costs, the date split, and the maximum number of baseline attempts are written in the plan before any backtest. They are not changed to fit a result.
- A failed baseline is not rescued by searching lookbacks, thresholds, or stops. That search is the parameter stage, and it starts only after a baseline passes.
- One repair changes one thing, and the ledger says what changed and why.
- Five baseline attempts is the cap. Attempt 6 needs the user. Count failures.
- The held-out date range is sealed at the hypothesis. Nothing reads it until the verdict, and then only once. A failure there kills the idea. There is no repair on the held-out run.
- The same agent may code and review. The review is still a separate logged step using `deep-review` and `quant-scientific-validator`. A failed review blocks the next backtest.
- Technical failures (lookahead, a red test, NaN, a schema mismatch) are fixed and logged without stopping to ask the user. The baseline does not count as a pass until those tests are green.
- A business failure is a clean run that misses the locked pass level, has too few trades, or dies when costs are included. It enters the repair loop. After five such baselines, stop and ask the user.
- The GitHub issue is the record of gates. The research folder is the record of files, commands, and numbers. If it is in neither place, it did not happen.
- Code stays on a research branch. Never push to `main`. Do not place live orders.
- Run in the cloud sandbox with `uv` and Python unless the user names a local environment.
- When the idea is cross-sectional momentum, or value combined with momentum, load `momentum-strategy-architect` and apply it in the hypothesis, the code review, and the "why" stage. Other families do not inherit those rules.

## Companion skills

| Skill | When |
|---|---|
| `quant-scientific-validator` | Every idea. The testing standard for stages 3, 4, 6, and 8. |
| `momentum-strategy-architect` | Only a cross-sectional momentum or value-momentum idea. |
| `write-clean-codes` | Stage 2, and any later code change. |
| `git` | The research branch, commits, and the pull request. |
| `deep-review` | Stage 3, and again after each repair that changes code. |
| `data-science-work-check` | Stage 8, before the verdict is reported. |
| `simple-english` | The verdict summary. |

## Research folder

Create `research/<YYYY-MM-DD>-<topic-slug>/` on a branch `research/<YYYY-MM-DD>-<topic-slug>` cut from `main`.

- `PLAN_<YYYY>.md` from `references/plan.md`. The locked hypothesis lives here.
- `TASK_<XXXX>.md` from `references/task.md`. One task per stage, synced to the GitHub issue.
- `env.md` from `references/env.md`.
- `ledger.md` from `references/ledger.md`. Append only.
- `mistakes.md` from `references/mistakes.md`. Every bug and every failed baseline.
- `evidence.md` from `references/evidence.md`. Numbers, parameter tests, the "why", and the verdict.

Open one GitHub issue titled `[Strategy] TRADING_XXXX: <name>`, labelled `strategy` and the current stage: `stage-hypothesis`, `stage-code`, `stage-review`, `stage-backtest`, `stage-parameters`, `stage-why`, `stage-verdict`. Each stage gets a comment with what was done, evidence links, and a PASS or FAIL. End states are `done` (the user accepted a validated idea), `killed` (closed with the reason), or `archive` (parked).

## Stage 1. Research and hypothesis

Check the data before the idea is locked. Connection, coverage, prices against a second source, delisted names, point-in-time fundamentals, gaps, and a repeated pull that matches. Known gaps go in the plan. No later stage starts while the data check fails.

Lock all of this in `PLAN_<YYYY>.md`:

- The family: momentum, value-momentum, or other.
- For momentum or value-momentum: universe, ranking window, concentration, rebalance cadence, and whether value and momentum are separate sleeves or averaged ranks. Use `momentum-strategy-architect`.
- A falsifiable reason the edge should exist, who is on the losing side, and what result would disprove it.
- Every rule in words that can be coded with no discretion: entry, exit, universe, size, cost, and when the trade is filled.
- Date split: in-sample, validation, and a held-out range that stays sealed.
- Benchmark, commissions, slippage, and the pessimistic slippage multiple (1.5x to 2x).
- The pass level for the baseline and for each parameter test.
- The sample-size floor. Reject a conclusion from a handful of trades. A cross-section can meet the floor with many names. One liquid ticker usually cannot.
- The attempt cap: 5 baselines.

Commit the plan, the tasks, `env.md`, and `ledger.md`.

## Stage 2. Code the hypothesis

Follow `write-clean-codes`. Keep data checks, signals, position size, and costs in separate modules. The code implements the locked plan and does not add a rule the plan does not contain. If a rule cannot be written as code, go back to stage 1 and rewrite the plan. That is a new lock, not a silent edit after results.

## Stage 3. Review and verify the code

Run this before any backtest, and again after any repair that changes code.

- `deep-review` of the code against the locked plan.
- Unit tests for signals, size, costs, returns, and dates, including empty data, one row, missing values, and a split.
- Lookahead test: changing prices after date `t` does not change the signal on date `t`. Fills use the next bar (`signal.shift(1)`), not the signal bar.
- An end-to-end test from data through costs to a metric.
- Corporate actions and survivorship are handled, or the gap is written in the plan.

Log the review in `ledger.md` and any defect in `mistakes.md`. PASS is required. FAIL returns to stage 2. Do not run the baseline on a FAIL.

## Stage 4. Baseline backtest

Run the locked parameters once on the in-sample and validation ranges. Include the planned commissions and slippage. Do not read the held-out range. Record the code version, data snapshot, seed, and the metrics in `evidence.md` and `ledger.md`.

PASS only when the locked baseline levels are met and the sample-size floor is met. Then go to stage 5. Do not tune.

FAIL writes why it failed. Use one of these causes:

- Technical: a bug, bad data, lookahead, or a cost the code dropped. Fix it, re-run stage 3, and repeat this baseline. This repair does not spend a business attempt.
- Business: the rules ran cleanly and missed the locked level. Change one thing that is not a parameter search. A legal change is a bug-free rule that does not match the written hypothesis, a missing cost, or a universe mistake named in the plan. An illegal change is shopping lookbacks, thresholds, or stops. Log the cause and the single change, re-run stage 3 if code changed, and run one new baseline.

Five failed business baselines end the loop. Stop, commit the folder, and ask the user. The verdict is killed unless the user starts a new idea, which gets a new plan and a new attempt count.

## Stage 5. Parameter testing

Run this stage only after a baseline PASS. Follow `quant-scientific-validator`. Locked pass levels still apply. Record every check in `evidence.md`.

- Walk-forward: fit on one window, test on the next unseen window, roll forward. Report each window and the combination. No leakage across the window boundary.
- Monte Carlo: reshuffle trade order and bootstrap returns, at least 1,000 paths. Report a typical bad drawdown and a worst drawdown against the locked bounds.
- Parameter plateau: move each main lookback, threshold, and stop by about 10% to 20%. A pass is a broad region of profits. A single spike surrounded by losses is a FAIL.
- Execution lag: shift the fill by one bar. If the edge vanishes, FAIL.
- Pessimistic friction: raise slippage by 50% to 100% and fill stops at the worse price. If the edge vanishes, FAIL.
- Luck: permutation or shuffle of the signal, at least 1,000 times, and a deflated Sharpe that accounts for the number of baselines tried. Report the share of random runs that did as well or better.
- Regime split: bull, bear, quiet, and stressed markets, including the crisis windows named in the plan.
- Archetype check: a trend or breakout idea should show a lower win rate and a few large winners. A mean-reversion idea should show a higher win rate and rare sharp losses. Metrics that contradict the family are a FAIL.

A FAIL at this stage is not a license to pick the best spike and call it the strategy. If one robustness fix was pre-stated in the plan and the attempt cap has room, apply that one fix, review it, and re-run the baseline and this stage. Otherwise the verdict is killed.

## Stage 6. Why this edge exists

Write this only after stage 5 passes. Answer, in the evidence file:

- What discomfort or structural limit stops a large trader from removing the edge?
- Who is on the losing side of each trade?
- What observation would show the reason is false?

The answer has to agree with the hypothesis locked in stage 1. A new story fitted to the winner is a FAIL. If you cannot name the pain, the verdict is killed even when the numbers passed. For a momentum or value-momentum idea, use `momentum-strategy-architect`: judge drawdowns by how fast the book recovers, and do not add crash filters that were not in the locked plan.

## Stage 7. Verdict

1. Run the sealed held-out range once, on the frozen code and the frozen parameters. Then stop. No edit after this run. A miss kills the idea.
2. Run `data-science-work-check` on the code, the commands, and `evidence.md`.
3. Write the verdict: `validated`, `killed`, or `parked`, with the pass or fail of each stage.
4. Write the `simple-english` summary: what was tested, how it was checked, what the baselines did, what the parameter tests did, why the edge does or does not exist, and the verdict.
5. Commit the folder and link the pull request to the issue.

The user accepts a validated idea before it is labelled `done`. This pipeline does not send live orders. A killed idea stays closed with the reason. It is not deleted.

## Change log

- 1.0 (2026-12-11): First version. Merges quant-idea-pipeline and quant-autonomous-research into one loop: hypothesis, code, review, baseline backtest, repair, parameter tests, why the edge exists, verdict.
