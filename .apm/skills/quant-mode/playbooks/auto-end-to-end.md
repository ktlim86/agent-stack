# Playbook: auto end to end

Run one quant idea through the research loop from start to finish, without coming back to the owner between steps. This playbook holds no method of its own. It runs the other playbooks in order. Each playbook's steps, verification gate and output format stay in that playbook.

## Before you start
Do not start this playbook until `init` has run for this workspace: `env.md` and `README.md` exist, and the root has `spec/`, `research/`, `src/`, `tests/` and `backtests/`. If any is missing, stop, say so in one line, and run `playbooks/init.md` first. Then read `env.md` and `README.md` and continue. Before the run, run `reflect-and-improve` learn mode and state in the ledger which notes were applied.

## When to use
The owner says `/research`, "run it end to end", "research this idea", or asks for an autonomous research run on one idea, a paper or a hypothesis.

## Rules for the whole run
- Follow `references/core-standards.md` in full: the hard rules, the pass levels, decide-don't-ask, the toolkit, rigour, the process and the writing rules.
- Obey the init gate above. No other playbook in the run starts until `init` has run for the workspace.
- Do not stop to ask the owner between playbooks. Make each choice yourself, write down why, and keep going.
- Do not copy playbook content here. If a playbook and this one disagree, that playbook and `references/core-standards.md` win.
- Log every playbook start, result, version and stop in the work ledger, with one task ID for the whole run.
- Any code written during the run follows `references/core-standards.md` (Code standard).

## Steps
1. **Init gate check.** Confirm `env.md` and `README.md` exist and the root has `spec/`, `research/`, `src/`, `tests/` and `backtests/`. If any is missing, run `playbooks/init.md` first. If init cannot finish without the owner, stop as a hard blocker (see stop conditions). Otherwise read `env.md` and `README.md` and continue.
2. **Frame the idea.** If the input is a paper, article or an untested claim, run `playbooks/paper-to-idea.md`. If it ends in "not testable here", stop with that result. If the input is already a testable hypothesis, check it has the parts of the hypothesis page and fill any gap yourself.
3. **Quick test.** Run `playbooks/quick-test.md`: thinking note with the kill result, locked pass levels with reasons, data check, baseline, version 1, walk-forward test with costs and slippage. If the quick test fails or its kill result happens, do not end the run. Go to `iterate` for the cause analysis.
4. **Iterate.** Run `playbooks/iterate.md` after every version, pass or fail. Each version gets a post-mortem that compares the trades or stocks that worked with the ones that failed, states what separates them with evidence from the data, and explains the reason behind the difference. The next version is built only from that reason. A failed version 1 quick test is not a drop. It starts the multi-round investigation. Repeat until one of these:
   - the post-mortem drops the idea, after that cause analysis, after grilling the full dataset, and after testing multiple genuinely different angles or hypotheses, or
   - a version passes its locked pass levels, and it moves to `validate`.
   There is no fixed version cap. Report how many versions it took, and count every one for the multiple-testing correction.
5. **Validate.** Run `playbooks/validate.md` on the version that passed: in-sample, walk-forward, parameter sensitivity, luck tests, Monte Carlo, stress tests, and the once-only out-of-sample gate. A miss at the out-of-sample gate ends repair of the idea. No retry and no repair after that run. Before the idea is dropped, run the cause analysis in `iterate` and `what-went-wrong`.
6. **Self-review.** Run `playbooks/self-review.md` (deep review plus data science work check) on everything that will be reported. Fix what you can, through the proper route. List what you could not fix.
7. **Optional spec draft.** If the idea passed `validate` and `self-review`, you may run `playbooks/spec.md` to draft the trading specification. Mark the draft "draft, not approved". **The owner must approve the specification before any code is written.** Do not start the build.
8. **Stop and report once.** Before the report, run `reflect-and-improve` quality-loop mode, with `self-review` as part of that loop. Send the owner one final report (see output). Then run `reflect-and-improve` in end-of-task mode.

If a strategy test failed, a result looks too good, or a backtest disagrees with its specification, run `playbooks/what-went-wrong.md` before going on.

## Stop conditions
Stop the run only for one of these:

1. **Idea dropped.** The paper check found the idea not testable here. Or a tested idea was dropped after the cause analysis, after grilling the full dataset, and after testing multiple genuinely different angles or hypotheses: the post-mortem has compared the trades or stocks that worked with the ones that failed, stated what separates them with evidence from the data, and explained the reason behind the difference. A failed version 1 quick test is not a drop. A miss in `validate` or at the out-of-sample gate is not a drop until that cause analysis and the multi-round investigation are done. Report what was tried, why it was dropped, the winner-and-loser comparison, the reason for the difference, and what you learned.
2. **Passed and ready for the owner.** The idea passed `validate` and `self-review`. Report the result and, if drafted, the specification for the owner's approval.
3. **Hard blocker.** The data or credentials needed are missing and nothing available covers the task, the only way forward would break a hard rule, or the goal is unclear. Send the owner one message that says what is blocked and what you will assume if there is no reply.

A failed version is not a stop condition. It goes to `iterate`.

## Skills used
- `references/core-standards.md`
- The playbooks it runs: `playbooks/init.md`, `playbooks/paper-to-idea.md`, `playbooks/quick-test.md`, `playbooks/iterate.md`, `playbooks/validate.md`, `playbooks/self-review.md`, `playbooks/spec.md`, `playbooks/data-check.md`, `playbooks/what-went-wrong.md`
- The `reflect-and-improve` skill in learn mode before the run, in quality-loop mode before the final report, and in end-of-task mode after the final report
- The skills those playbooks list, including `work-ledger`, `delegate-coding-cursor` and `write-clean-codes` for any code, `deep-review` and `data-science-work-check` through `self-review`, and `simple-english` for the owner's report

## Verification gate
- The init gate was met before the first playbook ran.
- Every playbook that ran passed its own verification gate, or the report says which failed and why.
- Every version tried is in the report and in the ledger, including dropped ones, with its change, expected effect, result and decision.
- The pass levels were locked before any out-of-sample result, and the out-of-sample gate ran at most once.
- The run ended on one of the three stop conditions.
- An idea was dropped only after the cause analysis, after grilling the full dataset, and after testing multiple genuinely different angles or hypotheses. A single failed version 1 quick test is not a drop.
- No fail verdict is reported without the comparison between winners and losers and the reason for the difference.
- No specification went to a build without the owner's approval. Nothing was deployed and no trade was placed.
- Code met the Code standard (tests passed before the run).
- Learn mode ran before the run, the quality loop ran before the final report with `self-review` as part of that loop, and end-of-task mode ran after the final report.

## Output
One report to the owner:

1. Task ID, the goal in one line, the data and dates used, and the stop condition reached.
2. The hypothesis: claim, what the idea is capitalising on, and why the edge exists if that cause is known. If the cause is unknown, label the idea as an unexplained empirical anomaly.
3. The locked pass levels and the reason for each.
4. **Every version tried**, as a table: version, one change, expected effect, actual result after costs and compared with SPY, and the decision.
5. The post-mortem for each version, in short, including the comparison between winners and losers and the reason for the difference.
6. Validation results, if `validate` ran, with the out-of-sample result on its own line.
7. Self-review verdict and any open issues.
8. The keep-or-drop decision and the reasoning.
9. The specification draft, if one was made, marked "draft, not approved".
10. Known failure modes, what you learned, one concrete next step, and what the owner decides next.
11. A legend of every abbreviation.
