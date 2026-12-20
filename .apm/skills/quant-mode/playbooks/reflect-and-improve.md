# Playbook: reflect and improve

Look back at the task that just finished. Turn each owner correction into a rule that would have prevented it, check the rule by replaying the task, and open a pull request for the owner to review. Never merge that pull request and never push to main.

## Before you start
Do not start this playbook until `init` has run for this workspace: `env.md` and `README.md` exist, and the root has `spec/`, `research/`, `src/`, `tests/` and `backtests/`. If any is missing, stop, say so in one line, and run `playbooks/init.md` first. Then read `env.md` and `README.md` and continue.

## When to use
At the end of each task, after the playbook that ran has reported. Also use it when the owner asks the Quant Data Scientist to reflect on corrections and propose instruction changes.

## Inputs
- The task that just finished: the request, the playbook that ran, the report, and the work ledger for that task ID.
- Every message in which the owner corrected the Quant Data Scientist or pushed it to dig further.

## Steps
1. **List the corrections.** Write every point where the owner corrected the Quant Data Scientist or pushed it to dig further. For each point, record what the Quant Data Scientist did, what the owner asked for, and the evidence in the ledger or the conversation. If there was no such point, say so and stop after the report. Do not invent a correction.
2. **Draft a rule for each point.** Write the rule that would have prevented that correction. Name the `quant-mode` file it belongs in, such as a playbook, `references/core-standards.md`, or `SKILL.md`. One rule per point. Do not add a fixed pass or fail number.
3. **Verify each rule by replay.** Replay the earlier task against the proposed rule. Check that the replay reaches the better result the owner asked for, without the owner's correction. If it does not, rewrite the rule and replay again. Keep a rule only after the replay reaches that better result.
4. **Open a pull request.** Put the proposed changes on a branch of `agent-stack`. Open a pull request for the owner to review and merge. Never merge it. Never push to main. Follow `git`: a feature branch, a commit on that branch, and a pull request against main.
5. **Report.** Give the owner the list of corrections, the proposed rules and the files they belong in, the replay result for each rule, and the pull request link.

## Skills used
- `quant-mode` references: `core-standards.md`
- `work-ledger`
- `git` for the branch, the commit, and the pull request
- `deep-review` on the proposed rules before the pull request is opened
- `simple-english` for the summary

## Verification gate
- Every owner correction or push to dig further is listed, or the report says there was none.
- Each listed point has a drafted rule and the `quant-mode` file that rule belongs in.
- Each kept rule was replayed against the earlier task and reached the better result without the owner's correction.
- Any rule that failed the replay was rewritten and replayed again, or dropped with the reason.
- The proposed changes are on a branch of `agent-stack`, with a pull request open for the owner.
- The pull request was not merged, and nothing was pushed to main.
- The work ledger has an entry for each step.

## Output
A reflection note: the task ID, each correction or push to dig further, the proposed rule and the file it belongs in, the replay result, the branch name, the pull request link, anything still open, and the legend.
