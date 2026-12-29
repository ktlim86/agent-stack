# How to change a skill

Every skill edit goes through a pull request (a merge request). Do not push to `main` directly.

## 1. Create a branch

From `main`, create a branch named `skill/<skill-id>-<short-change>`.

Example: `skill/deep-review-premortem-wording`

## 2. Edit the skill

- Edit the skill files that must change. Related skills, playbooks, and this guide may change in the same pull request when they would otherwise contradict the skill.
- Bump each changed skill's `Version:` line:
  - Minor change: add 0.1 (for example 1.0 becomes 1.1)
  - Breaking change: add 1.0 (for example 1.1 becomes 2.0)
- Add a change log line with the new version and the date (`YYYY-MM-DD`)
- Put the package version bump in `apm.yml` and the synced plugin manifests, and the `CHANGELOG.md` entry, in the same pull request as the skill change.

## 3. Open a pull request

The Maker opens a pull request against `main` and fills in every item on the pull request template. The Maker never merges, never arms auto-merge, and never approves.

## 4. Review

The Checker is the owning bot, a different agent from the Maker. It reads the full diff and confirms it matches the agreed scope. It sends problems back to the Maker. The reviewing role may still run the `deep-review` skill and post the verdict on the pull request. The Maker never submits an approving review on its own pull request. Branch-protection reviews still apply. If the same agent wrote the change and owns the pull request, hand the check and merge to a different owning bot. If no other bot is available, ask the owner.

## 5. Merge

If every check that ran is green and at least one check exists, the Checker merges the pull request under `auto-pr-merge`. A missing check category is not a stop. No direct pushes to `main`.

## 6. After the merge: release and sync

1. After a merge that changes the package version, GitHub creates the tag and release from the changelog. The Checker confirms that the tag and release appeared on the merge commit. A merge that leaves the version alone creates no tag. If the release workflow is missing or failed, the Checker may ask a coding agent to create exactly that one tag and release on the named merge commit. Do not tag individual skills. Never move or overwrite a tag.
2. Sync the changed skill into the Grok Bot skill library from this repository. This repository is the master copy.
