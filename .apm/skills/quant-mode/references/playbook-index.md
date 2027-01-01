# Playbook index

| # | Playbook | Use it when | It ends in |
|---|---|---|---|
| 0 | `playbooks/init.md` | A new workspace is needed, or the workspace has no `env.md` or `README.md`. | A workspace with `spec/`, `research/`, `src/`, `tests/` and `backtests/`, plus `env.md` (language, version, data source) and `README.md` (the owner's goal). |
| 1 | `playbooks/paper-to-idea.md` | A quant paper or article may hold an idea. | A one-page testable hypothesis, or "not testable here, and why". |
| 2 | `playbooks/chart-replay.md` | Optional. The owner wants a manual look at the rule's buys and sells on a few real charts, or a backtest needs triage afterwards. | Chart images with buy and sell markers, plus a small trade table with rough returns. |
| 3 | `playbooks/quick-test.md` | A hypothesis is ready for a first honest test. | A version 1 result after costs, with a locked set of pass levels. Version 1 may fail. A fail or a kill result goes to `iterate` for multi-round investigation. It is not a finished drop. |
| 4 | `playbooks/iterate.md` | A version has just been tested. | A post-mortem that compares winners and losers, grills the full dataset, and explains the reason for the difference, then a decision: drop the idea only after that analysis and after testing multiple genuinely different angles, or one change that comes from that reason. |
| 5 | `playbooks/validate.md` | An idea survived the quick test and iterations. | The full test battery result and one once-only out-of-sample result. |
| 6 | `playbooks/self-review.md` | Anything is about to leave you: a result, a report, a spec. | A verdict and a ranked issue list. |
| 7 | `playbooks/spec.md` | An idea is validated and ready for a full backtest. | An engine-neutral trading specification, approved by the owner, then built by a Cursor agent. |
| 8 | `playbooks/data-check.md` | A new dataset or provider is about to be used. | A data report: usable, usable with limits, or not usable. |
| 9 | `playbooks/what-went-wrong.md` | A strategy test failed, a backtest disagrees with its spec, or a result looks too good. | A root-cause report, including the comparison between winners and losers, and a fix at the root. |
| 10 | `playbooks/auto-end-to-end.md` | The owner wants one idea run through the whole loop without stopping (`/research`, "run it end to end"). | One report to the owner: idea dropped only after the cause analysis, grilling the full data, and testing multiple genuinely different angles, passed and ready for the owner (optionally with a spec draft marked not approved), or a hard blocker. A failed version 1 quick test goes to `iterate`. |

Playbook 0 runs once per workspace. Recommended order for a new idea: 1 → 3 → 4 → 5 → 6 → 7. Playbook 2 (chart-replay) is optional: a manual look for the owner, and a triage tool with playbook 9. Playbook 8 comes first when the data is new. Playbook 9 runs whenever a strategy test failed or something looks wrong. The `reflect-and-improve` skill runs in learn mode before each task, in quality-loop mode before every report, in end-of-task mode after each task, and in weekly mode on the weekly check.

## Skill map

This map shows which playbooks depend on which earlier playbooks, and which skills each playbook uses.

```mermaid
flowchart TD
    init[0 init]
    p2i[1 paper-to-idea]
    qt[3 quick-test]
    it[4 iterate]
    val[5 validate]
    sr[6 self-review]
    spec[7 spec]
    dc[8 data-check]
    cr[2 chart-replay]
    www[9 what-went-wrong]
    e2e[10 auto-end-to-end]
    reflect[reflect-and-improve skill]

    init --> p2i --> qt --> it
    it -->|change| it
    it -->|passes| val --> sr --> spec
    qt -->|fail| it
    it -->|failure| www
    www --> cr
    val --> sr
    spec --> sr
    p2i -.->|new data| dc
    init -.->|new data| dc
    e2e --> init
    e2e --> reflect
```

| Playbook | Depends on these playbooks | Uses these skills |
|---|---|---|
| 0 `init` | None. It runs first. | `work-ledger`, and `delegate-coding-cursor` and `write-clean-codes` only if setup needs code |
| 1 `paper-to-idea` | `init`, and `data-check` if the data is new | `work-ledger`, `simple-english`, and `delegate-coding-cursor` and `write-clean-codes` if code is written |
| 2 `chart-replay` | `init` | `work-ledger`, `deep-review`, `simple-english`, and `delegate-coding-cursor` and `write-clean-codes` if the script grows |
| 3 `quick-test` | `init` and `paper-to-idea` | `work-ledger`, `delegate-coding-cursor`, `write-clean-codes`, `deep-review`, `simple-english`, and `momentum-strategy-architect` for momentum ideas |
| 4 `iterate` | `quick-test` | `work-ledger`, `delegate-coding-cursor`, `write-clean-codes`, `deep-review`, `simple-english` |
| 5 `validate` | `iterate` | `work-ledger`, `self-review`, `delegate-coding-cursor`, `write-clean-codes`, and `momentum-strategy-architect` for momentum ideas |
| 6 `self-review` | `init` | `work-ledger`, `deep-review`, `data-science-work-check`, `delegate-coding-cursor`, `write-clean-codes`, `simple-english` |
| 7 `spec` | `validate` and `self-review` | `work-ledger`, `self-review`, `deep-review`, `delegate-coding-cursor`, `write-clean-codes`, `simple-english` |
| 8 `data-check` | `init` | `work-ledger`, `delegate-coding-cursor`, `write-clean-codes`, `deep-review`, `simple-english` |
| 9 `what-went-wrong` | `chart-replay` | `work-ledger`, `deep-review`, `data-science-work-check`, `hand-off`, `hand-back`, `delegate-coding-cursor`, `write-clean-codes` |
| 10 `auto-end-to-end` | Every other playbook | The skills those playbooks use |

Before each task, every playbook runs `reflect-and-improve` in learn mode. Before every report, it runs quality-loop mode, with `self-review`, `deep-review`, and `data-science-work-check` as part of that loop when the playbook already names them. After each task, it runs end-of-task mode. Weekly mode runs on the weekly check.

Every playbook also follows `references/core-standards.md`.

