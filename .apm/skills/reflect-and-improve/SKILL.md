---
name: reflect-and-improve
description: >-
  Use for any agent at the end of a task, after the task has been reported, or
  when the owner asks the agent to reflect on corrections and propose changes
  to its instructions. Turns each owner correction into a rule, checks the rule
  by replaying the task, and proposes the change in a pull request for the owner
  to review.
---
# reflect-and-improve

Version: 1.2 (2026-12-29)

Look back at the task that just finished. Turn each owner correction into a rule that would have prevented it, check the rule by replaying the task, and open a pull request. Never push to main. The Maker never merges. The Checker merges only under `auto-pr-merge` when that skill is active and its gates pass.

This skill is for any agent. It does not depend on a particular kind of work or on a workspace layout.

## When to use
At the end of each task, after the agent has reported the result. Also use it when the owner asks the agent to reflect on corrections and propose instruction changes.

## Inputs
- The task that just finished: the request, the skills or instructions the agent followed, the report, and the work ledger for that task ID.
- Every message in which the owner corrected the agent or pushed it to dig further.

## Steps
1. **Replay the conversation step by step.** Go through the conversation of the task that just finished, one step at a time, in the order it happened. At each step, check whether the owner corrected the agent or pushed it to dig further. If the owner did, document that correction: record which step it happened at, what the agent did, what the owner asked for, and the evidence in the conversation or the ledger. If no step had such a correction, say so and stop after the report. Do not invent a correction.
2. **Draft a rule for each point.** Write the rule that would have prevented that correction. Name the skill or instruction file it belongs in, such as a skill's `SKILL.md`, one of its playbooks, or one of its reference files. One rule per point. Do not add a fixed pass or fail number.
3. **Verify each rule by replay.** Replay the earlier task against the proposed rule. Check that the replay reaches the better result the owner asked for, without the owner's correction. If it does not, rewrite the rule and replay again. Keep a rule only after the replay reaches that better result.
4. **Open a pull request.** Put the proposed changes on a branch of `agent-stack`. Open a pull request. Never push to main. Follow `git`. The Maker stops at the open pull request. If `auto-pr-merge` is active, the Checker follows that skill: read the full diff, merge a Green pull request, and confirm the tag and release after a version-changing merge.
5. **Report.** Give the owner the list of corrections, the proposed rules and the files they belong in, the replay result for each rule, and the pull request link.

## Skills used
- `work-ledger`
- `git` for the branch, the commit, and the pull request
- `deep-review` on the proposed rules before the pull request is opened
- `simple-english` for the summary

## Verification gate
- Every owner correction or push to dig further is listed, or the report says there was none.
- Each listed point has a drafted rule and the skill or instruction file that rule belongs in.
- Each kept rule was replayed against the earlier task and reached the better result without the owner's correction.
- Any rule that failed the replay was rewritten and replayed again, or dropped with the reason.
- The proposed changes are on a branch of `agent-stack`, with a pull request open.
- Nothing was pushed to main. A merge happened only when the Checker followed `auto-pr-merge`.
- The work ledger has an entry for each step.

## Output
A reflection note: the task ID, each correction or push to dig further, the proposed rule and the file it belongs in, the replay result, the branch name, the pull request link, anything still open, and the legend.

## Change log
- 1.2 (2026-12-29): After a version-changing merge, the Checker confirms the tag and release created by the release workflow.
- 1.1 (2026-12-29): When `auto-pr-merge` is active, the Checker reviews, merges, and tags under that skill. The Maker never merges. Never push to main.
- 1.0 (2026-12-20): first version as a standalone skill for any agent. Moved from the `reflect-and-improve` playbook in `quant-mode`. The wording no longer names the Quant Data Scientist or `quant-mode` files, and the requirement to run the quant-mode `init` playbook first was removed.
