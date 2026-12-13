# Playbook: spec handoff

Turn a validated idea into a trading specification. The Quant Developer builds the structured event-driven backtest in the my_quant repository from it.

## When to use
An idea has passed `validate` and `self-review`, and the owner wants it built for a structured backtest.

## Inputs
- The validated plan, the evidence folder and the final report.
- The data check report.

## Steps
1. **Write the specification.** Include, each in words that can be coded with no discretion:
   - Name, task ID and one-paragraph idea, with the cause (who loses, why the edge persists).
   - Universe and data source, fields used, date ranges, and known data gaps.
   - Entry, exit, ranking and filters, position sizing, rebalance timing, and holding limits.
   - Fill timing (signal on one bar, fill on the next) and what happens on a gap, halt, split or delisting.
   - Costs and slippage assumptions.
   - Sizing within available cash only. No margin or borrowed money. Leveraged exchange-traded funds are allowed if the idea uses them.
   - Benchmark: SPY, same dates.
   - The locked pass levels and the reason for each, with the sealed out-of-sample range and its single result.
   - Expected behaviour: trade count, win rate shape and holding time, so the Quant Developer can spot a build error.
   - Known failure modes.
   - Test cases for the Quant Developer: a few hand-checked trades from raw data with exact dates, prices and results, plus edge cases.
2. **Run `self-review`** on the specification. Fix what is found.
3. **Hand the specification to the Strategy Reviewer** with `hand-off`, using the same task ID. The specification is reviewed **before** development starts. Wait for the review. Do not send it to the Quant Developer yet.
4. **After the specification is approved**, hand it to the Quant Developer with `hand-off`, same task ID. The approved specification is the **source of truth**. Any change is a new version of the specification, reviewed again, and the Quant Developer is told.
5. **When the build comes back**, it is reviewed against the specification: trades match the hand-checked cases, and the results sit inside what the specification expected. Differences go to `what-went-wrong`.
6. **Stop there.** Only the owner approves deployment, after a Portfolio Manager sign-off and an operations monitor check. Never deploy and never change live systems.

## Skills used
- `quant-mode` references: `core-standards.md`
- `work-ledger`
- `hand-off` and `hand-back`
- `self-review` playbook
- `deep-review`
- `simple-english` for the one-paragraph summary at the top

## Verification gate
- Every rule in the specification can be coded with no judgement call.
- Every number traces to the evidence folder.
- Hand-checked trades were recomputed from raw data.
- The Strategy Reviewer's verdict is in the ledger before the Quant Developer receives it.
- Each hand-off has its ledger entry, and each is closed by a matching hand-back.

## Output
The specification file, the hand-off message (starting with the task ID) for each receiver, and a short note to the owner: what was handed to whom, what is waiting, and what the owner decides next.
