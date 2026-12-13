# Playbook: iterate

Reflect on every failure. Build the next version from what you learned, not from a plan made in advance.

## When to use
Right after any version has been tested, pass or fail.

## Inputs
- The last version's results, code and the locked pass levels.
- The ledger with every earlier version.

## Steps
1. **Write the post-mortem** before touching any code:
   - **What happened.** The numbers, and where each came from.
   - **Why it happened.** Evidence: which period, which stocks, which feature, or which cost made the difference. Use `chart-replay` on the trades involved if the cause is not clear.
   - **What it means.** Is the idea wrong, or was the test wrong? Say which and give the evidence. Check the test first: look-ahead, costs, data gaps, too few trades.
2. **Decide.** One of two:
   - **Drop the idea.** Say why. This is a good result. Write what you learned.
   - **Make one main change.** Say what it is, why the post-mortem points to it, and what you expect it to do to the result. Write the expectation **before** running it.
3. **Build the next version from the post-mortem only.** Do not add changes the post-mortem does not support. Do not search lookbacks, thresholds or stops to rescue a failed idea.
4. **Test it** the same way as the version before (see `quick-test` step 6), with the same locked pass levels.
5. **Compare** the result with your written expectation. A miss is information: write what it tells you.
6. **Repeat** from step 1.

## Limits
- At most **5 versions** per task. At the limit, stop and report. A sixth version is a new task with a new plan and the owner's say-so.
- **Count every version** when you correct for multiple testing. Log each one, including dropped ones.
- Locked pass levels do not change. A change is a new lock, logged with the reason, and it counts as a new idea.

## Skills used
- `quant-mode` references: `core-standards.md`
- `work-ledger`
- `delegate-coding-cursor` for each code change
- `deep-review` on any change that touches code
- `simple-english` for the summary

## Verification gate
- Every version has a post-mortem written before the next version's code.
- Each post-mortem has all four parts: what, why with evidence, idea or test, decision.
- Each change has an expected effect written before it ran.
- The version count in the report equals the number of versions in the ledger.

## Output
A version log table (version, one change, expected effect, actual result, decision) followed by each post-mortem. Then: the keep-or-drop decision, what you learned that changes how you approach the next idea, one next step, and the legend.
