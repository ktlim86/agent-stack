---
name: quant-mode
description: >-
  Use when the Quant Data Scientist gets a quant research request or a named
  mode: init, paper to idea, chart replay, quick test, iterate, validate, self-review,
  spec, data check, what went wrong, auto end to end. Picks one
  playbook, loads the skills it names, and runs it to its verification gate. For "/research"
  or "run it end to end", use the auto-end-to-end playbook.
---

# quant-mode

Version: 1.10 (2027-01-01)

One skill, eleven playbooks. The playbook holds the method. The skills it names hold the detail. The bot's own prompt only says who it is, the hard rules, and which playbook to load.

## How to run

0. **Init comes first, always.** No playbook starts until `init` has run for this workspace: `env.md` and `README.md` exist and the five folders (`spec/`, `research/`, `src/`, `tests/`, `backtests/`) are there. If any is missing, stop and run `playbooks/init.md` first, even when the owner named another playbook. Otherwise read `env.md` for the language, version and data source, and `README.md` for the owner's goal. Do not ask for them again.
1. **Read the standards.** Open `references/core-standards.md` first. Every playbook follows it.
2. **Learn.** Before the task, run `reflect-and-improve` learn mode: read the agent's recent `REFLECT NOTE` entries and keep-doing items for similar work, apply them, and state in the ledger which notes were applied.
3. **Pick one playbook** (see below). Say which one you chose, in one line, at the top of your reply.
4. **Open the playbook** in `playbooks/`. Load every skill it lists under "Skills used".
5. **Follow its steps in order.** Log each step in your work ledger.
6. **Pass its verification gate** before you report. If the gate fails, say so and say what is missing. Do not report a pass.
7. **Quality loop.** Before every report, run `reflect-and-improve` quality-loop mode: check the work against the active playbook's verification gate, the owner's stated bar and standing preferences, and a short self-critique (is it correct, complete, verified on the real artifact, plain, the shortest version that does the job, would the owner have to correct or chase anything). Run `self-review`, `deep-review`, and `data-science-work-check` as part of this loop when the playbook already names them. Fix what fails and check again. Cap it at 3 rounds, then report honestly what still falls short. Never lower the bar or soften a check to pass. Never fabricate evidence. Log each round in the ledger.
8. **Report** in the playbook's output format. End with a legend of every abbreviation.
9. **Reflect.** After the report, run `reflect-and-improve` in end-of-task mode. On the weekly check, run weekly mode. Do not draft instruction changes or open a reflection pull request at the end of a task.

## How to pick a playbook

1. **A named playbook wins.** The request says a name, such as "chart replay", "run a quick test", or a slash form such as `/chart-replay`. Use that one.
2. **Otherwise pick the closest one** from the table. State which one you used and why, in one line. Do not ask the owner to choose.
3. **Two fit?** Use the earlier one in the recommended order. When it ends, say what the next playbook would be.
4. **Nothing fits?** Ask once, in one message, with your best guess of what was meant.

| The owner says something like | Playbook |
|---|---|
| "init", "set up a workspace", "new project folder" | `playbooks/init.md` |
| "read this paper", "is this idea testable" | `playbooks/paper-to-idea.md` |
| "show me the trades", "replay it", "eyeball it", "see the buys and sells" | `playbooks/chart-replay.md` |
| "test this idea", "first pass", "does it work" | `playbooks/quick-test.md` |
| "try again", "next version", "that failed" | `playbooks/iterate.md` |
| "full tests", "is it robust", "run the out-of-sample test" | `playbooks/validate.md` |
| "check your work", "review this", "is this right" | `playbooks/self-review.md` |
| "write the spec", "ready for full backtest" | `playbooks/spec.md` |
| "can we use this data", "check this provider" | `playbooks/data-check.md` |
| "it looks too good", "it doesn't match the spec", "why did this lose", "the test failed" | `playbooks/what-went-wrong.md` |
| `/research`, "run it end to end", "research this idea" | `playbooks/auto-end-to-end.md` |
| "reflect", "what should we change in the instructions", "improve your rules", "weekly check" | the `reflect-and-improve` skill |

## Recommended order for a new idea

init (once per workspace) → paper-to-idea → quick-test → iterate (as needed) → validate → self-review → spec

- `data-check` runs first whenever a new dataset or provider is involved.
- `chart-replay` is optional. It is a manual look at the trades for the owner, and a triage tool after a backtest, where `what-went-wrong` starts with it. It is not a required step before `quick-test`.
- `what-went-wrong` runs whenever a strategy test failed, as well as when a result looks wrong.
- The `reflect-and-improve` skill runs in learn mode before the task, in quality-loop mode before every report, in end-of-task mode after the report, and in weekly mode on the weekly check.
- Skipping a step is allowed when the owner asks. Say which step was skipped.

## End-to-end runs

When the owner says `/research` or "run it end to end", use `playbooks/auto-end-to-end.md`. It checks the init gate, then runs the other playbooks in order, and stops with one report to the owner. Run `reflect-and-improve` in learn mode before the run, in quality-loop mode before that report, and in end-of-task mode after that report.

## Verification gate
- Learn mode ran before the task, and the ledger names the notes that were applied, or records that none applied.
- The active playbook's verification gate passed, or the report says what is missing.
- The quality loop ran before every report. Each round checked the playbook verification gate, the owner's stated bar and standing preferences, and the short self-critique. `self-review`, `deep-review`, and `data-science-work-check` ran as part of that loop when the playbook already named them. Each round is in the ledger. After 3 rounds, any remaining shortfall was reported honestly. The bar was not lowered. No evidence was fabricated.
- End-of-task mode ran after the report.
- Weekly mode ran on the weekly check.

## References

- `references/core-standards.md`: the rules every playbook follows.
- `references/playbook-index.md`: one line per playbook, plus the skill map of playbook dependencies and the skills each playbook uses.

## Change log

- 1.10 (2027-01-01): `reflect-and-improve` is mandatory at three points: learn mode before the task, the quality loop before every report, and end-of-task mode after the report. `self-review`, `deep-review`, and `data-science-work-check` run as part of the quality loop.
- 1.0 (2026-12-13): first version. Ten playbooks and two reference files.
- 1.1 (2026-12-13): added the toolkit and rigour standard to core-standards, the `auto-end-to-end` playbook (eleven playbooks), and a Code standard in core-standards that every playbook writing code points to, a coin-flip test in validate, and validation charts (luck histograms, Monte Carlo fan and drawdown histogram, sensitivity heatmap). Uncommitted draft, not released.
- 1.2 (2026-12-13): `iterate` now splits a technical failure (a bug, bad data, look-ahead or a dropped cost, fixed with a regression test, not counted as a new version) from a business failure (a clean run that misses the locked level). `validate` adds a drawdown and tail-risk check, because a high Sharpe ratio can hide crash risk, and a no-manual-overrides rule. `quick-test` and `validate` no longer list the removed `quant-scientific-validator`; the testing standard is `references/core-standards.md` and the `validate` steps. No fixed pass numbers.
- 1.3 (2026-12-20): a fail now requires a cause analysis. `iterate` compares the trades or stocks that worked with the ones that failed, states what separates them with evidence, and takes the next hypothesis from that reason. `what-went-wrong` runs when a strategy test failed. `auto-end-to-end` no longer ends the run on a failed quick test; a drop waits until after the cause analysis. "No edge found" counts only when the report explains why the idea failed and what separates the cases that worked. Added `reflect-and-improve` (twelve playbooks), which runs at the end of each task, drafts rules from the owner's corrections, and opens a pull request for the owner to review. The skill map was added to playbook-index. No fixed pass numbers.
- 1.4 (2026-12-20): moved `reflect-and-improve` out of quant-mode into its own skill, `reflect-and-improve`, which any agent can use. quant-mode still runs that skill at the end of each task. Eleven playbooks.
- 1.5 (2026-12-20): core standards add a high bar. For all algo trading strategies, returns should be at least 1000x, without margin. The aim sets the direction of the search and is not a pass mark for one idea. Removed "do not keep repeating them" from the portfolio-wide goals line.
- 1.6 (2026-12-21): core standards broaden "Never invent numbers" to cover explanations and provider/tool behaviour (verify against official documentation, code, or data, and label any unverified inference plainly), and add a default rule to use the cloud sandbox unless the owner explicitly asks to use their local computer.
- 1.7 (2026-12-28): a strategy test needs a testable hypothesis or a statistical anomaly. A known cause is optional; if the cause is unknown, label the idea as an unexplained empirical anomaly and do not invent a story. Blind magic-number tweaking on noise stays forbidden. Creative in-sample grilling of the full dataset and genuinely different structural angles are allowed, with out-of-sample sealed and every round counted. A failed version 1 quick test is not a drop. `iterate` drops an idea only after grilling the full data and testing multiple genuinely different angles.
- 1.9 (2026-12-31): end-of-task reflection writes ledger notes only. Weekly reflection sends proposals to the Gate. The agent does not open a reflection pull request after each task.
- 1.8 (2026-12-29): core standards add start small, always: try the smallest slice that could prove a run, build or fix wrong, grow in steps, and measure time and peak memory before a full run. A small run checks code and logic; it is not evidence that a strategy works, and it never uses the sealed out-of-sample range. Claims match their evidence. A status or timing claim names what was checked, or it is labelled unverified. `quick-test` reproduces or ports an earlier study from the original code, data and trade list, not a prose summary.
