---
name: lifestyle-mode
description: Master skill with 10 domain playbooks that leverage reusable supporting skills and verification gates.
---

# lifestyle-mode

Version: 1.0.0

## Change log
- 1.0.0: Initial release.

Single master skill containing **10 playbooks** and delegating steps to **supporting skills**.

## How to Run
1. **Select the Playbook**: Match the request to one of the 10 playbooks in `playbooks/` (`01-hustle` through `10-plan`) and read `references/core-standards.md`.
2. **Execute & Delegate to Supporting Skills**: Follow the selected playbook's steps and apply the listed supporting skills (`simple-english`, `show-me-your-work`, `work-ledger`, `handoff-handback`, `deep-review`, and domain helper skills).
3. **Pass the Verification Gate**: Confirm the playbook's mandatory check before delivering the output, tagging unverified assumptions as `[GUESS]`.
4. **Audit on Request**: Provide the `show-me-your-work` decision table whenever asked to show work or audit reasoning.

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
