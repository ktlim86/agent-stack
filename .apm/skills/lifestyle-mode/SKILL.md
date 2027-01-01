---
name: lifestyle-mode
description: Master skill with 10 domain playbooks that leverage reusable supporting skills and verification gates.
---

# lifestyle-mode

Version: 1.1 (2027-01-01)

## Change log
- 1.1 (2027-01-01): After every task, run `reflect-and-improve`. At the start of a task, apply the relevant lessons.
- 1.0.0: Initial release.

Single master skill containing **10 playbooks** and delegating steps to **supporting skills**.

## How to Run
1. **Apply lessons.** At the start of a task, apply the relevant lessons from `reflect-and-improve`: read the recent `REFLECT NOTE` lessons relevant to this task, apply them, and note in the ledger which ones were applied.
2. **Select the Playbook**: Match the request to one of the 10 playbooks in `playbooks/` (`01-hustle` through `10-plan`) and read `references/core-standards.md`.
3. **Execute & Delegate to Supporting Skills**: Follow the selected playbook's steps and apply the listed supporting skills (`simple-english`, `show-me-your-work`, `work-ledger`, `handoff-handback`, `deep-review`, and domain helper skills).
4. **Pass the Verification Gate**: Confirm the playbook's mandatory check before delivering the output, tagging unverified assumptions as `[GUESS]`.
5. **Audit on Request**: Provide the `show-me-your-work` decision table whenever asked to show work or audit reasoning.
6. **Reflect.** After every task, run `reflect-and-improve`. On the weekly check, run weekly mode. Do not draft instruction changes or open a reflection pull request at the end of a task.

## Verification gate
- At the start of the task, the relevant `REFLECT NOTE` lessons were applied, and the ledger names which ones were applied, or records that none applied.
- The active playbook's verification gate passed, or the report says what is missing.
- After the task, `reflect-and-improve` ran.
- Weekly mode ran on the weekly check.

## Playbooks Included
- `playbooks/01-hustle.md`
- `playbooks/02-ideation.md`
- `playbooks/03-finance-check.md`
- `playbooks/04-health-check.md`
- `playbooks/05-study.md`
- `playbooks/06-what-went-wrong.md`
- `playbooks/07-travelling.md`
- `playbooks/08-social-media.md`
- `playbooks/09-research.md`
- `playbooks/10-plan.md`
