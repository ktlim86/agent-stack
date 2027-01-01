---
name: lifestyle-mode
description: Master skill with 10 domain playbooks that leverage reusable supporting skills and verification gates.
---

# lifestyle-mode

Version: 1.1 (2027-01-01)

## Change log
- 1.1 (2027-01-01): `reflect-and-improve` is mandatory at three points: learn mode before the task, the quality loop before every report, and end-of-task mode after the report. `deep-review` and the playbook verification gate run as part of the quality loop.
- 1.0.0: Initial release.

Single master skill containing **10 playbooks** and delegating steps to **supporting skills**.

## How to Run
1. **Learn.** Before the task, run `reflect-and-improve` learn mode: read the agent's recent `REFLECT NOTE` entries and keep-doing items for similar work, apply them, and state in the ledger which notes were applied.
2. **Select the Playbook**: Match the request to one of the 10 playbooks in `playbooks/` (`01-hustle` through `10-plan`) and read `references/core-standards.md`.
3. **Execute & Delegate to Supporting Skills**: Follow the selected playbook's steps and apply the listed supporting skills (`simple-english`, `show-me-your-work`, `work-ledger`, `handoff-handback`, `deep-review`, and domain helper skills).
4. **Pass the Verification Gate**: Confirm the playbook's mandatory check before delivering the output, tagging unverified assumptions as `[GUESS]`.
5. **Quality loop.** Before every report, run `reflect-and-improve` quality-loop mode: check the work against the active playbook's verification gate, the owner's stated bar and standing preferences, and a short self-critique (is it correct, complete, verified on the real artifact, plain, the shortest version that does the job, would the owner have to correct or chase anything). Run `deep-review` and the playbook's own verification gate as part of this loop when the playbook already names them. Fix what fails and check again. Cap it at 3 rounds, then report honestly what still falls short. Never lower the bar or soften a check to pass. Never fabricate evidence. Log each round in the ledger.
6. **Audit on Request**: Provide the `show-me-your-work` decision table whenever asked to show work or audit reasoning.
7. **Reflect.** After the report, run `reflect-and-improve` in end-of-task mode. On the weekly check, run weekly mode. Do not draft instruction changes or open a reflection pull request at the end of a task.

## Verification gate
- Learn mode ran before the task, and the ledger names the notes that were applied, or records that none applied.
- The active playbook's verification gate passed, or the report says what is missing.
- The quality loop ran before every report. Each round checked the playbook verification gate, the owner's stated bar and standing preferences, and the short self-critique. `deep-review` and the playbook's own verification gate ran as part of that loop when the playbook already named them. Each round is in the ledger. After 3 rounds, any remaining shortfall was reported honestly. The bar was not lowered. No evidence was fabricated.
- End-of-task mode ran after the report.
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
