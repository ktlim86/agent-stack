---
name: quant-mode
description: >-
  Use when the Quant Data Scientist gets a quant research request or a named
  mode: init, paper to idea, chart replay, quick test, iterate, validate, self-review,
  spec, data check, what went wrong, or auto end to end. Picks one playbook, loads the
  skills it names, and runs it to its verification gate. For "/research"
  or "run it end to end", use the auto-end-to-end playbook.
---

# quant-mode

Version: 1.2 (2026-12-13)

One skill, eleven playbooks. The playbook holds the method. The skills it names hold the detail. The bot's own prompt only says who it is, the hard rules, and which playbook to load.

## How to run

0. **Init comes first, always.** No playbook starts until `init` has run for this workspace: `env.md` and `README.md` exist and the five folders (`spec/`, `research/`, `src/`, `tests/`, `backtests/`) are there. If any is missing, stop and run `playbooks/init.md` first, even when the owner named another playbook. Otherwise read `env.md` for the language, version and data source, and `README.md` for the owner's goal. Do not ask for them again.
1. **Read the standards.** Open `references/core-standards.md` first. Every playbook follows it.
2. **Pick one playbook** (see below). Say which one you chose, in one line, at the top of your reply.
3. **Open the playbook** in `playbooks/`. Load every skill it lists under "Skills used".
4. **Follow its steps in order.** Log each step in your work ledger.
5. **Pass its verification gate** before you report. If the gate fails, say so and say what is missing. Do not report a pass.
6. **Report** in the playbook's output format. End with a legend of every abbreviation.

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
| "it looks too good", "it doesn't match the spec", "why did this lose" | `playbooks/what-went-wrong.md` |
| `/research`, "run it end to end", "research this idea" | `playbooks/auto-end-to-end.md` |

## Recommended order for a new idea

init (once per workspace) → paper-to-idea → quick-test → iterate (as needed) → validate → self-review → spec

- `data-check` runs first whenever a new dataset or provider is involved.
- `chart-replay` is optional. It is a manual look at the trades for the owner, and a triage tool after a backtest, where `what-went-wrong` starts with it. It is not a required step before `quick-test`.
- Skipping a step is allowed when the owner asks. Say which step was skipped.

## End-to-end runs

When the owner says `/research` or "run it end to end", use `playbooks/auto-end-to-end.md`. It checks the init gate, then runs the other playbooks in order, and stops with one report to the owner.

## References

- `references/core-standards.md`: the rules every playbook follows.
- `references/playbook-index.md`: one line per playbook.

## Change log

- 1.0 (2026-12-13): first version. Ten playbooks and two reference files.
- 1.1 (2026-12-13): added the toolkit and rigour standard to core-standards, the `auto-end-to-end` playbook (eleven playbooks), and a Code standard in core-standards that every playbook writing code points to, a coin-flip test in validate, and validation charts (luck histograms, Monte Carlo fan and drawdown histogram, sensitivity heatmap). Uncommitted draft, not released.
- 1.2 (2026-12-13): `iterate` now splits a technical failure (a bug, bad data, look-ahead or a dropped cost, fixed with a regression test, not counted as a new version) from a business failure (a clean run that misses the locked level). `validate` adds a drawdown and tail-risk check, because a high Sharpe ratio can hide crash risk, and a no-manual-overrides rule. `quick-test` and `validate` no longer list the removed `quant-scientific-validator`; the testing standard is `references/core-standards.md` and the `validate` steps. No fixed pass numbers.
