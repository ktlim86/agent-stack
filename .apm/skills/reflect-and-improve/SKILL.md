---
name: reflect-and-improve
description: >-
  Use on every task so the agent does high-quality work: learn from recent
  notes before starting, run a quality loop before every report, write
  end-of-task notes after the report, and on the weekly check propose
  instruction changes to the Gate. The agent never edits rules, playbooks,
  skills, or its own prompt, and never opens the pull request itself.
---
# reflect-and-improve

Version: 3.0 (2027-01-01)

The goal is high-quality work. The agent tries, checks its own work, improves it before the owner sees it, and learns for the next task. Instruction changes are a by-product of that loop.

Look back at the work and at the talks with the owner. Keep what worked. Name what should change. Propose the change. Never invent a point. Never push to main. The reflecting agent never edits rules, playbooks, skills, or its own prompt or profile, and never opens the pull request. The Gate reviews proposals from every agent. A Maker puts the accepted proposals in one pull request per week. The Maker never merges. The Checker merges only under `auto-pr-merge` when that skill is active and its gates pass.

This skill is for any agent. It does not depend on a particular kind of work or on a workspace layout.

## Legend
- **Owner:** the person the agent works for.
- **Agent:** any bot that uses this skill.
- **Gate:** one agent the owner designates to review and approve rule, playbook, and prompt changes for the fleet.
- **Maker:** the agent that writes the accepted changes on a branch and opens the pull request.
- **Checker:** a different agent from the Maker. It reviews the pull request and merges only under `auto-pr-merge`.
- **REFLECT NOTE:** one short ledger entry for one reflection point.
- **QUALITY LOOP:** one ledger entry for one quality-loop round before a report.
- **APPLIED NOTES:** one ledger entry that names the earlier notes applied at the start of a task.
- **REFLECT-REVIEW SNAPSHOT:** one append-only ledger line that marks a finished weekly review.

## When to use
- **Learn mode:** before the task starts.
- **Quality-loop mode:** during the task, before every report.
- **End-of-task mode (light):** after the agent has reported a task.
- **Weekly mode:** on the weekly check, or when the owner asks for the weekly review.
- Also use it when the owner asks the agent to reflect and propose instruction changes. That request runs weekly mode for the period since the last snapshot.

## Inputs
- For learn mode: the agent's recent `REFLECT NOTE` entries and keep-doing items for similar work, from the agent's work ledger.
- For quality-loop mode: the work about to be reported; the active playbook's verification gate; the owner's stated bar and standing preferences; any existing self-review or gate the active skill already names (`deep-review`, `data-science-work-check`, `self-review`, or the playbook's own gate).
- The task that just finished: the request, the skills or instructions the agent followed, the report, and the work ledger for that task ID.
- For weekly mode: every `REFLECT NOTE` since the last `## REFLECT-REVIEW SNAPSHOT` line in the agent's ledger, or the last 7 days if there is no snapshot; the rest of that ledger window; and the chats with the owner in that window.
- The last `## REFLECT-REVIEW SNAPSHOT` line, if one exists.

## What to review
Review all four kinds. Every point needs evidence: a conversation quote or a ledger quote, with the date. Never invent a point. If a kind has nothing, say so.

1. **Owner corrections.** The owner corrected the agent or pushed it to dig further.
2. **Friction in the interaction.** The owner had to repeat or re-explain something, clarify an ambiguous answer, ask for something shorter or plainer, chase a status, wait on an approval that a rule could have covered, or showed frustration.
3. **The agent's own work quality.** Rework, failed gates, wrong guesses, slow paths, wasted tool calls or tokens, or stale ledger entries.
4. **What worked well.** A short keep-doing list of things that should stay.

## Steps

### Learn mode
1. Before the task, read the agent's recent `REFLECT NOTE` entries and keep-doing items for similar work.
2. Apply those notes to this task.
3. Append one `APPLIED NOTES` entry to the work ledger, tagged with the task ID. Name each note that was applied, or record that none applied. Use the format in `work-ledger`.

### Quality-loop mode
1. Before every report, check the work against the active playbook's verification gate, the owner's stated bar and standing preferences, and a short self-critique: is it correct, complete, verified on the real artifact, plain, the shortest version that does the job, and would the owner have to correct or chase anything.
2. Where the active skill already has a gate or self-review (`deep-review`, `data-science-work-check`, `self-review`, or the playbook's own verification gate), run that as part of this loop. Do not duplicate it as a second, separate review.
3. Fix what fails and check again.
4. Cap the loop at 3 rounds. After 3 rounds, report honestly what still falls short.
5. Never lower the bar or soften a check to pass. Never fabricate evidence.
6. Append one `QUALITY LOOP` entry to the work ledger for each round, tagged with the task ID. Use the format in `work-ledger`.

### End-of-task mode
1. After the report, review the task that just finished against the four kinds above.
2. Append one short `REFLECT NOTE` to the agent's work ledger for each point, tagged with the task ID. Use the format in `work-ledger`.
3. If there is no point, append nothing extra beyond the normal task-end ledger entry, and say there was none if the owner asked.
4. Stop. Do not draft a rule. Do not open a pull request. Do not message the owner unless they asked.

### Weekly mode
1. Find the last `## REFLECT-REVIEW SNAPSHOT` line in the agent's ledger. Review from that line, or from the last 7 days if there is none.
2. If there is no new activity in that window, skip entirely. Write no snapshot. Send no message.
3. Read the `REFLECT NOTE` entries, the ledger, and the chats with the owner for that window. Collect every evidenced point. If a point has no quote and date, drop it.
4. Cluster repeated points. Keep a short keep-doing list from the points that worked well.
5. Draft one proposed change per cluster that needs a change. The change is a rule, a playbook edit, a reference edit, or a prompt or profile edit. Name the exact file. Shared method and process rules belong in playbooks, not in an individual profile.
6. Replay the past evidence against each proposal. Keep a proposal only when the replay reaches the better result the evidence called for, without waiting for the owner's correction. If it does not, rewrite and replay, or drop it and say why.
7. Run `deep-review` on the kept proposals.
8. Hand the kept proposals to the Gate with `hand-off`. Include the evidence, the named file, and the replay result. Do not edit the target file. Do not open a pull request.
9. The Gate reviews proposals from all agents. It rejects a proposal that duplicates an existing rule, belongs in a different file, puts shared method in an individual profile, or fails replay. It sends the agent a one-line reason for each rejection.
10. The Gate batches the accepted proposals into one pull request per week through a Maker, following `git`. The Maker never merges. If `auto-pr-merge` is active, the Checker follows that skill: read the full diff, merge a Green pull request, and confirm the tag and release after a version-changing merge.
11. After the weekly run, append one snapshot line to each reviewed agent's ledger. Append only. Never edit an earlier ledger line:

```markdown
## REFLECT-REVIEW SNAPSHOT <ISO timestamp with offset> | reviewed through <ISO timestamp> | points: <n> | proposals: <n accepted>/<n sent> | PR: <link or none>
```

12. Report to the owner in `simple-english`: what improved, what was proposed and where, what was rejected and why, the pull request link, and the release tag. Keep it short and plain. If there was nothing to review, stay quiet.

## Skills used
- `work-ledger`
- `hand-off` to send proposals to the Gate
- `git` for the Maker's branch, commit, and pull request
- `deep-review` on the proposed changes before they go to the Gate, and as part of the quality loop when the active skill already names it
- `simple-english` for the owner report

## Verification gate
- Learn mode read recent `REFLECT NOTE` entries and keep-doing items for similar work, applied them, and the ledger names the notes that were applied, or records that none applied.
- Quality-loop mode ran before every report. Each round checked the playbook verification gate, the owner's stated bar and standing preferences, and the short self-critique. An existing gate or self-review ran as part of that loop, not as a duplicate. Each round is in the ledger. After 3 rounds, any remaining shortfall was reported honestly. The bar was not lowered. No evidence was fabricated.
- End-of-task mode wrote one `REFLECT NOTE` per evidenced point, or recorded that there was none. It drafted no rule and opened no pull request.
- Weekly mode reviewed from the last snapshot, or from the last 7 days if none existed.
- Weekly mode skipped entirely when there was no new activity: no snapshot and no message.
- Every listed point has a conversation or ledger quote with a date. No point was invented.
- The four review kinds were covered: owner corrections, interaction friction, own work quality, and a keep-doing list. A kind with nothing says so.
- Weekly mode clustered repeated points and drafted at most one proposal per cluster, with the exact file named.
- Each kept proposal was replayed against the past evidence and reached the better result without the owner's correction.
- Any proposal that failed the replay was rewritten and replayed again, or dropped with the reason.
- The reflecting agent did not edit a rule, playbook, skill, prompt, or profile, and did not open the pull request.
- Kept proposals went to the Gate with `hand-off`, with the evidence and the replay result.
- The Gate rejected duplicates, wrong-file proposals, shared method placed in a profile, and failed replays, each with a one-line reason.
- Accepted proposals were batched into one pull request for the week by a Maker, following `git`.
- Nothing was pushed to main. A merge happened only when the Checker followed `auto-pr-merge`.
- After a version-changing merge, the Checker confirmed the tag and release.
- Each reviewed agent's ledger has one new `## REFLECT-REVIEW SNAPSHOT` line, and no earlier ledger line was edited.
- The owner report is short and plain, or silent when there was nothing.
- The work ledger has an entry for each step.

## Output
- **Learn mode:** the `APPLIED NOTES` ledger entry naming the notes that were applied, or recording that none applied.
- **Quality-loop mode:** the work after the loop, plus one `QUALITY LOOP` ledger entry per round. After 3 rounds, the report names anything that still falls short.
- **End-of-task mode:** the `REFLECT NOTE` entries in the ledger, or a statement that there was no point.
- **Weekly mode:** a short owner report with what improved, the proposals and their files, the rejections and reasons, the pull request link, and the release tag. Quiet when there was nothing. The ledger holds the snapshot line.

## Change log
- 3.0 (2027-01-01): The goal is high-quality work. Instruction changes are a by-product. Learn mode applies recent notes before the task. Quality-loop mode checks and improves the work before every report, at most 3 rounds, and logs each round. End-of-task `REFLECT NOTE` mode and weekly Gate mode stay as in 2.0.
- 2.0 (2026-12-31): Reflection now covers owner corrections, interaction friction, the agent's own work quality, and a keep-doing list. End-of-task mode writes `REFLECT NOTE` entries only. Weekly mode clusters notes, replays proposals, and hands them to the Gate. The Gate batches accepted changes into one pull request per week through a Maker. The reflecting agent never edits instructions and never opens that pull request.
- 1.2 (2026-12-29): After a version-changing merge, the Checker confirms the tag and release created by the release workflow.
- 1.1 (2026-12-29): When `auto-pr-merge` is active, the Checker reviews, merges, and tags under that skill. The Maker never merges. Never push to main.
- 1.0 (2026-12-20): first version as a standalone skill for any agent. Moved from the `reflect-and-improve` playbook in `quant-mode`. The wording no longer names the Quant Data Scientist or `quant-mode` files, and the requirement to run the quant-mode `init` playbook first was removed.
