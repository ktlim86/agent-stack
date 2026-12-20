# Playbook index

| # | Playbook | Use it when | It ends in |
|---|---|---|---|
| 0 | `playbooks/init.md` | A new workspace is needed, or the workspace has no `env.md` or `README.md`. | A workspace with `spec/`, `research/`, `src/`, `tests/` and `backtests/`, plus `env.md` (language, version, data source) and `README.md` (the owner's goal). |
| 1 | `playbooks/paper-to-idea.md` | A quant paper or article may hold an idea. | A one-page testable hypothesis, or "not testable here, and why". |
| 2 | `playbooks/chart-replay.md` | Optional. The owner wants a manual look at the rule's buys and sells on a few real charts, or a backtest needs triage afterwards. | Chart images with buy and sell markers, plus a small trade table with rough returns. |
| 3 | `playbooks/quick-test.md` | A hypothesis is ready for a first honest test. | A version 1 result after costs, with a locked set of pass levels. A fail or a kill result goes to `iterate` for the cause analysis. |
| 4 | `playbooks/iterate.md` | A version has just been tested. | A post-mortem that compares winners and losers and explains the reason for the difference, then a decision: drop the idea only after that analysis, or one change that comes from that reason. |
| 5 | `playbooks/validate.md` | An idea survived the quick test and iterations. | The full test battery result and one once-only out-of-sample result. |
| 6 | `playbooks/self-review.md` | Anything is about to leave you: a result, a report, a spec. | A verdict and a ranked issue list. |
| 7 | `playbooks/spec.md` | An idea is validated and ready for a full backtest. | An engine-neutral trading specification, approved by the owner, then built by a Cursor agent. |
| 8 | `playbooks/data-check.md` | A new dataset or provider is about to be used. | A data report: usable, usable with limits, or not usable. |
| 9 | `playbooks/what-went-wrong.md` | A strategy test failed, a backtest disagrees with its spec, or a result looks too good. | A root-cause report, including the comparison between winners and losers, and a fix at the root. |
| 10 | `playbooks/auto-end-to-end.md` | The owner wants one idea run through the whole loop without stopping (`/research`, "run it end to end"). | One report to the owner: idea dropped only after the cause analysis, passed and ready for the owner (optionally with a spec draft marked not approved), or a hard blocker. A failed quick test goes to `iterate`. |
| 11 | `playbooks/reflect-and-improve.md` | At the end of each task, or when the owner asks the Quant Data Scientist to turn corrections into instruction changes. | A list of owner corrections, a drafted rule and file for each, a replay check, and a pull request on `agent-stack` for the owner to review. Never merged by the Quant Data Scientist. |

Playbook 0 runs once per workspace. Recommended order for a new idea: 1 → 3 → 4 → 5 → 6 → 7. Playbook 2 (chart-replay) is optional: a manual look for the owner, and a triage tool with playbook 9. Playbook 8 comes first when the data is new. Playbook 9 runs whenever a strategy test failed or something looks wrong. Playbook 11 runs at the end of each task.
