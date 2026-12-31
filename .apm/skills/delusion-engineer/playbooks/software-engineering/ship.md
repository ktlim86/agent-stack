# Playbook: ship

Prepare a verified change for review and release. If the pull request is Green, the Checker merges it. Do not deploy to production without the owner's explicit approval.

## Before you start
Do not start this playbook until `verify` has passed on the artifact being shipped. If verification is missing or failed, run `playbooks/software-engineering/verify.md` or `playbooks/software-engineering/debug.md` first. Read `references/core-standards.md` and `references/ready-to-merge.md`. Work on a feature branch. Never push to `main`.

## When to use
The owner says "ship it", "open the pull request", "ready for release", or `verify` (and `optimize`, when it ran) has passed and the change needs a reviewable release.

## Inputs
- The verify report, and the optimize report if optimize ran.
- The feature branch and the pull request, if one already exists.
- Staging or preview access, if the project has it.

## Steps
1. **Release readiness checklist.** Confirm the specification slice is done, checks passed, secrets are absent from the diff, the pull request does not include any path under `.gittrees/`, and known limits are written down. After a worktree branch is merged, remove that worktree with `git worktree remove` and `git worktree prune`.
2. **Staging or preview verification.** Deploy or open the preview only in a non-production environment the project already uses. Re-run the end-to-end path there. Record the command and the real result. If the project has no staging or preview, say so.
3. **Observability.** Confirm logging, metrics and alerts that the specification requires. If they are missing, list them. Do not invent a dashboard number.
4. **Rollback plan.** Write the exact steps to undo the change. Test the rollback in staging or preview when that environment exists. Record the result.
5. **Pull request hygiene.** Follow `git`: feature branch, commit, push that branch, open or update the pull request against `main`. Fill the repository's pull request template, including what changed, why, exact verification commands and test counts, and user-facing or configuration impact. Confirm the production diff is at or under 800 changed production lines, excluding tests, lockfiles including `uv.lock`, generated files, and docs. Run the Maker pre-flight checklist in `references/ready-to-merge.md`. The Maker opens the pull request and never merges. If the pull request is Green, the Checker follows `auto-pr-merge` 1.7: read the full diff and merge straight away. A missing CI category is not a stop. If Continuous Integration is not green, the Checker sends the real cause back to the Maker, waits for Green, and merges. After a version-changing merge, the Checker confirms the tag and release created by the release workflow. Only Red escalates to the human owner. This playbook does not treat "ship" as a production deploy.
6. **Owner approval gate.** Stop. Production deploy waits for the owner's explicit approval. Never deploy to production from this playbook without that approval.

## Skills used
- `delusion-engineer` references: `core-standards.md` and `ready-to-merge.md`
- `work-ledger`
- `step-by-step`
- `git`
- `auto-pr-merge` 1.7, to review, merge, and tag a Green pull request after its gates pass
- `deep-review`
- `github-actions`, when the continuous integration (CI) workflow is in scope
- `cloud-security`, when cloud or deploy is in scope

## Verification gate
- `verify` passed on the artifact being shipped.
- Staging or preview was checked, or the report says that environment does not exist.
- Observability required by the specification is present, or gaps are listed.
- A rollback plan exists and was tested where a non-production environment exists.
- The pull request targets `main` from a feature branch. Nothing was pushed to `main`.
- Production was not deployed without the owner's explicit approval.
- `deep-review` ran on the release packet.

## Output
A ship report: the pull request link, checklist results, staging or preview results, observability status, rollback plan and test result, what the owner must approve, and a statement that production was not deployed.

## Legend

- **CI:** continuous integration, automated checks that run when code changes.
