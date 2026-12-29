# Playbook: iterate

Reflect on every failure. Build the next version from what you learned, not from a plan made in advance.

## Before you start
Do not start this playbook until `init` has run for this workspace: `env.md` and `README.md` exist, and the root has `spec/`, `research/`, `src/`, `tests/` and `backtests/`. If any is missing, stop, say so in one line, and run `playbooks/init.md` first. Then read `env.md` and `README.md` and continue.

## When to use
Right after any version has been tested, pass or fail.

## Technical failure or business failure
Before writing the post-mortem, decide which kind of failure this is:
- **Technical failure.** A bug, bad data, look-ahead, or a cost the code dropped. Fix it with a regression test that fails before the fix and passes after, re-run the code review, and repeat the same version. This repair does not spend a business attempt, so it is not a new version and does not add to the version count. The version does not count as a pass until its tests are green.
- **Business failure.** The rules ran cleanly and missed the locked level, had too few trades, or died when costs were included. Go on to the post-mortem and the steps below. Log the cause and the one change.

## Inputs
- The last version's results, code and the locked pass levels.
- The ledger with every earlier version.

## Steps
1. **Write the post-mortem** before touching any code:
   - **What happened.** The numbers, and where each came from.
   - **Winners and losers.** Compare the trades or stocks that worked with the ones that failed. State what separates them, with evidence from the data, and explain the reason behind the difference. Use `chart-replay` on both groups if the cause is not clear.
   - **Grill the full dataset.** Do not stop at three or four surface fields. Check fundamentals, regimes, liquidity tiers, trade anatomy, and failure modes.
   - **Why it happened.** Evidence: which period, which stocks, which feature, or which cost made the difference. The reason must come from the winner-and-loser comparison.
   - **What it means.** Is the idea wrong, or was the test wrong? Say which and give the evidence. Check the test first: look-ahead, costs, data gaps, too few trades.
   - **When version 1 fails and you are stuck, you may look outside.** Outside references, practitioner methods, or tools from other fields are optional. Use them only when the data does not already point to the next angle. Keep any such source aligned with the current hypothesis or anomaly. Do not use it to drift into an unrelated strategy.
2. **Decide.** One of two:
   - **Drop the idea.** Failing version 1 is not enough. Drop only after the post-mortem has compared the trades or stocks that worked with the ones that failed, stated what separates them with evidence from the data, and explained the reason behind the difference, and only after you have grilled the full available dataset and tested multiple genuinely different hypotheses or structural angles (for example quality or fundamental filters, entry, exit or stop mechanics, and alternate horizons or signals). Say why, using that reason. Write what you learned.
   - **Make one main change.** The next hypothesis must come from the reason behind the winner-and-loser difference. Say what the change is, why that reason points to it, and what you expect it to do to the result. Write the expectation **before** running it.
3. **Build the next version from the post-mortem only.** Do not add changes the post-mortem does not support. When the change needs a method, pick it from the toolkit in `references/core-standards.md` (Toolkit), and say why it fits. Do not blindly tweak magic thresholds on noise to rescue a broken rule. Do test genuinely different structural hypotheses, exit or stop mechanics, or full-dataset features driven by the post-mortem. If you are stuck, you may also use outside references, practitioner methods, or tools from other fields, but only when they stay aligned with the current hypothesis or anomaly. Do not use them to drift into an unrelated strategy. Keep the out-of-sample range sealed. Count every round for multiple testing. Code changes follow `references/core-standards.md` (Code standard).
4. **Test it** the same way as the version before (see `quick-test` step 6), with the same locked pass levels. Follow **Start small, always** in `references/core-standards.md`.
5. **Compare** the result with your written expectation. A miss is information: write what it tells you.
6. **Repeat** from step 1.

## Limits
- **No fixed version cap.** Keep going until the post-mortem says to drop the idea, or a version passes its locked pass levels and moves to `validate`. Failing version 1 is not a drop. An idea may be dropped only after the winner-and-loser comparison and the reason for the difference, and only after grilling the full dataset and testing multiple genuinely different angles or hypotheses aligned with the current idea. Before concluding an area is not doable, grill fundamentals, regimes, liquidity tiers, trade anatomy and failure modes, and test more than one structural angle aligned with the current hypothesis or anomaly. When stuck, you may search outside references, practitioner methods, or tools from other fields, but only if they stay aligned with that hypothesis or anomaly. Do not drift into an unrelated strategy. Report how many versions it took: a long run of versions is itself a warning that luck, not the idea, may be doing the work.
- **Count every version** when you correct for multiple testing. Log each one, including dropped ones. A technical fix that repeats the same version is not a new version (see Technical failure or business failure).
- Locked pass levels do not change. A change is a new lock, logged with the reason, and it counts as a new idea.

## Skills used
- `quant-mode` references: `core-standards.md`
- `work-ledger`
- `delegate-coding-cursor` for each code change
- `write-clean-codes` for all code
- `deep-review` on any change that touches code
- `simple-english` for the summary

## Verification gate
- Every version has a post-mortem written before the next version's code.
- Each post-mortem has these parts: what, winners and losers, full-dataset grill, why with evidence, idea or test, decision.
- Each post-mortem compares the trades or stocks that worked with the ones that failed, states what separates them with evidence from the data, and explains the reason behind the difference.
- Each post-mortem grills the full available dataset, not only three or four surface fields.
- No fail verdict is reported without the comparison between winners and losers and the reason for the difference.
- An idea is not dropped, and is not called a fail, until that comparison and reason are in the post-mortem.
- An idea is not dropped after a single failed version 1.
- Before a drop, the record shows that the full available dataset was grilled, that winners and losers were compared with evidence, and that multiple genuinely different hypotheses or structural angles aligned with the idea were tested.
- The next hypothesis comes from the reason behind the difference.
- Each change has an expected effect written before it ran.
- The version count in the report equals the number of versions in the ledger, not counting technical fixes that repeated the same version.
- Every technical failure was fixed with a regression test and logged as a technical fix, not as a new version.
- The small step passed before the full run.
- Code met the Code standard (tests passed before the run).

## Output
A version log table (version, one change, expected effect, actual result, decision) followed by each post-mortem, including the winner-and-loser comparison and the reason for the difference. Then: the keep-or-drop decision, what you learned that changes how you approach the next idea, one next step, and the legend.
