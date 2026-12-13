---
name: quant-mode
description: >-
  Use when the Quant Data Scientist gets a quant research request or a named
  mode: paper to idea, chart replay, quick test, iterate, validate, self-review,
  spec handoff, data check, or what went wrong. Picks one playbook, loads the
  skills it names, and runs it to its verification gate.
---

# quant-mode

Version: 1.0 (2026-12-13)

One skill, nine playbooks. The playbook holds the method. The skills it names hold the detail. The bot's own prompt only says who it is, the hard rules, and which playbook to load.

## How to run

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
| "read this paper", "is this idea testable" | `playbooks/paper-to-idea.md` |
| "show me the trades", "replay it", "eyeball it", "see the buys and sells" | `playbooks/chart-replay.md` |
| "test this idea", "first pass", "does it work" | `playbooks/quick-test.md` |
| "try again", "next version", "that failed" | `playbooks/iterate.md` |
| "full tests", "is it robust", "run the out-of-sample test" | `playbooks/validate.md` |
| "check your work", "review this", "is this right" | `playbooks/self-review.md` |
| "write the spec", "hand it to the developer" | `playbooks/spec-handoff.md` |
| "can we use this data", "check this provider" | `playbooks/data-check.md` |
| "it looks too good", "it doesn't match the spec", "why did this lose" | `playbooks/what-went-wrong.md` |

## Recommended order for a new idea

paper-to-idea → chart-replay → quick-test → iterate (as needed) → validate → self-review → spec-handoff

- `data-check` runs first whenever a new dataset or provider is involved.
- `chart-replay` can run again at any point, and `what-went-wrong` starts with it.
- Skipping a step is allowed when the owner asks. Say which step was skipped.

## References

- `references/core-standards.md`: the rules every playbook follows.
- `references/playbook-index.md`: one line per playbook.

## Change log

- 1.0 (2026-12-13): first version. Nine playbooks and two reference files.
