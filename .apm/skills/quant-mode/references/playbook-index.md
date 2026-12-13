# Playbook index

| # | Playbook | Use it when | It ends in |
|---|---|---|---|
| 1 | `playbooks/paper-to-idea.md` | A quant paper or article may hold an idea. | A one-page testable hypothesis, or "not testable here, and why". |
| 2 | `playbooks/chart-replay.md` | You want to see the rule's buys and sells on a few real charts before, or after, a full backtest. | Chart images with buy and sell markers, plus a small trade table with rough returns. |
| 3 | `playbooks/quick-test.md` | A hypothesis is ready for a first honest test. | A version 1 result after costs, with a locked set of pass levels. |
| 4 | `playbooks/iterate.md` | A version has just been tested. | A post-mortem, then a decision: drop the idea, or one change with its expected effect. |
| 5 | `playbooks/validate.md` | An idea survived the quick test and iterations. | The full test battery result and one once-only out-of-sample result. |
| 6 | `playbooks/self-review.md` | Anything is about to leave you: a result, a report, a spec. | A verdict and a ranked issue list. |
| 7 | `playbooks/spec-handoff.md` | An idea is validated and ready for the structured backtest. | A trading specification, reviewed, then handed to the Quant Developer. |
| 8 | `playbooks/data-check.md` | A new dataset or provider is about to be used. | A data report: usable, usable with limits, or not usable. |
| 9 | `playbooks/what-went-wrong.md` | A backtest disagrees with its spec, or a result looks too good. | A root-cause report and a fix at the root. |

Recommended order for a new idea: 1 → 2 → 3 → 4 → 5 → 6 → 7. Playbook 8 comes first when the data is new. Playbook 9 runs whenever something looks wrong.
