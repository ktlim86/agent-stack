# Playbook: spec

Turn a validated idea into a trading specification: a plain document that says exactly what to build for the full backtest. The specification is engine-neutral. It names no repository and no backtest engine. The task says which engine to use.

## Before you start
Do not start this playbook until `init` has run for this workspace: `env.md` and `README.md` exist, and the root has `spec/`, `research/`, `src/`, `tests/` and `backtests/`. If any is missing, stop, say so in one line, and run `playbooks/init.md` first. Then read `env.md` and `README.md` and continue.

## When to use
An idea has passed `validate` and `self-review`, and the owner wants it built as a full backtest.

## Inputs
- The validated plan, the evidence folder and the final report.
- The data check report.

## Steps
1. **Write the specification.** Include, each in words that can be coded with no discretion:
   - Name, task ID and one-paragraph idea, with what we are capitalising on and why the edge persists.
   - Universe and data source, fields used, date ranges, and known data gaps.
   - Entry, exit, ranking and filters, position sizing, rebalance timing, and holding limits.
   - Fill timing (signal on one bar, fill on the next) and what happens on a gap, halt, split or delisting.
   - Costs and slippage assumptions.
   - Sizing within available cash only. No margin or borrowed money. Leveraged exchange-traded funds are allowed if the idea uses them.
   - Benchmark: SPY, same dates.
   - The locked pass levels and the reason for each, with the sealed out-of-sample range and its single result.
   - Expected behaviour: trade count, win rate shape and holding time, so a build error stands out.
   - Known failure modes.
   - Test cases: a few hand-checked trades from raw data with exact dates, prices and results, plus edge cases. The build must reproduce them.
2. **Run `self-review`** on the specification. Fix what is found.
3. **Give it to the owner for approval.** The specification is approved **before** any code is written. Once approved, it is the **source of truth**. Any change is a new version of the specification, approved again.
4. **Build through a coding agent.** After approval, the code is written by a Cursor agent through `delegate-coding-cursor`, in the backtest engine the task names, with the specification as the brief and its test cases as unit tests. Do not write the full backtest yourself in chat. The build follows `references/core-standards.md` (Code standard).
5. **Check the build against the specification.** Trades match the hand-checked cases, and the results sit inside what the specification expected. Differences go to `what-went-wrong`.
6. **Stop there.** Only the owner approves deployment. Never deploy and never change live systems.

## Skills used
- `quant-mode` references: `core-standards.md`
- `work-ledger`
- `self-review` playbook
- `deep-review`
- `delegate-coding-cursor` for the build
- `write-clean-codes` for the build
- `simple-english` for the one-paragraph summary at the top

## Verification gate
- Every rule in the specification can be coded with no judgement call.
- Every number traces to the evidence folder.
- Hand-checked trades were recomputed from raw data.
- The owner's approval is in the ledger before the build starts.
- The specification names no repository and no engine.
- Code met the Code standard (tests passed before the run).

## Output
The specification file and a short "ready for full backtest" note to the owner: what the idea is, what was checked, and what the owner decides next.