# Playbook: quick test

The first honest test of an idea. Fast, but not careless. Version 1 is allowed to fail.

## Before you start
Do not start this playbook until `init` has run for this workspace: `env.md` and `README.md` exist, and the root has `spec/`, `research/`, `src/`, `tests/` and `backtests/`. If any is missing, stop, say so in one line, and run `playbooks/init.md` first. Then read `env.md` and `README.md` and continue.

## When to use
A hypothesis exists (from `paper-to-idea` or the owner). It follows `paper-to-idea` directly. A fail or a kill result goes to `iterate` for the cause analysis.

## Inputs
- The hypothesis page: a testable hypothesis or statistical anomaly, and the rule in words. The cause or mechanism is optional. State it if it is known. If it is not known, label the idea as an unexplained empirical anomaly. Do not invent a cause.
- The dataset and dates named in the task. If none, choose the best available and say why.
- A passing data check for that dataset (`data-check`). If there is none, run it first.
- If you are reproducing or porting an earlier study, give the coding agent the original code, data and trade list, not a prose summary. Match the original step by step before changing anything.

## Steps
1. **Frame.** Write a short thinking note: the testable hypothesis or statistical anomaly, the cause behind it if you can verify one (otherwise label it as an unexplained empirical anomaly), what you expect if it is true, what you expect if it is false, and the **kill result** (the one outcome that would end the idea). Write all of it **before** you look at any result. Version 1 is allowed to fail.
2. **Lock the pass levels.** Set pass levels for this idea, with a one-line reason for each. Write them in the plan file and the ledger. Seal the final out-of-sample date range now: nothing reads it until `validate`. A locked level changes only through a new, logged lock.
3. **Check the data.** Every value was known on its date (no look-ahead bias). Delisted stocks are included (no survivorship bias). Splits and dividends are handled. Missing or bad data is recorded, not hidden.
4. **Build a baseline.** Something simple that the idea must beat, such as buy-and-hold SPY or a plain momentum rule. Run it on the same dates and the same costs.
5. **Build version 1.** The simplest model that tests the hypothesis. Choose the method from the toolkit in `references/core-standards.md` (Toolkit), and say why it fits. Do **not** plan later versions in advance. Code goes through `delegate-coding-cursor` with unit tests and follows `references/core-standards.md` (Code standard).
6. **Test it honestly.** Follow **Start small, always** in `references/core-standards.md`. Use walk-forward testing (train on the past, test on the next unseen period) with purged and embargoed cross-validation (gaps between training and test data so information cannot leak). Include realistic costs and slippage (the gap between the expected and the actual fill price). Be conservative.
7. **Judge against the locked levels only.** Pass, fail or kill. Do not add new levels after seeing the result. A failed or killed version 1 is never a finished drop verdict. It is the starting point for multi-round investigation in `iterate`. Hand it to `iterate` so the post-mortem can compare the trades or stocks that worked with the ones that failed.
8. **Hand to `iterate`** with the numbers, whether it passed or failed.

## Skills used
- `quant-mode` references: `core-standards.md`
- `work-ledger`
- `delegate-coding-cursor`
- `write-clean-codes` for all code
- `quant-mode` `references/core-standards.md` (the testing standard for this playbook) and the steps in `playbooks/validate.md`
- `momentum-strategy-architect`, only for cross-sectional momentum or value-momentum ideas
- `deep-review` on the code before the first run
- `simple-english` for the summary

## Verification gate
- The thinking note and kill result are dated before the first result.
- The pass levels are in writing with reasons, dated before the first out-of-sample result.
- Baseline and version 1 used identical data, dates and costs.
- Costs and slippage are stated.
- Unit tests pass. The lookahead check passes: changing prices after day t does not change the signal on day t.
- The sample is large enough to say something, and you say how you judged that. A handful of trades is not a conclusion.
- No fail verdict is reported without the comparison between winners and losers and the reason for the difference.
- A failed version 1 is not reported as a finished drop verdict. It is handed to `iterate`.
- The small step passed before the full run.
- If this run reproduced or ported an earlier study, the coding agent got the original code, data and trade list, and the original was matched step by step before any change.
- Code met the Code standard (tests passed before the run).

## Output
A report with: task ID, goal and thinking note, data and dates, locked pass levels and reasons, baseline result, version 1 result after costs and compared with SPY, pass or fail against each locked level, known failure modes, one next step, and the legend. A fail or a kill is handed to `iterate`. A failed version 1 is never a finished drop verdict. It is the starting point for multi-round investigation in `iterate`. It is not reported as a finished fail verdict until the winner-and-loser comparison and the reason for the difference are written.
