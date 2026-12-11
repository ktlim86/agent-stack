---
name: auto-pr-merge
description: >
  Merge one open pull request after its gates pass. Use when the user says to
  auto-merge a named pull request, or when the repository instructions say
  green pull requests may merge themselves. Never merge a red, draft, or
  conflicting pull request, and never skip required checks or reviews.
---

# Auto pull request merge

Version: 1.0 (2026-12-11)

This skill is the explicit instruction to merge. The `git` skill still refuses to merge when nobody asked. Loading this skill, or a standing line in the repository instructions, is that ask. It applies to one named pull request, or to every open pull request only when the instructions say so in writing.

## Standing permission

A standing line looks like this, in the repository instructions or the user message:

`Auto-merge a pull request into the default branch when the gates in auto-pr-merge pass.`

Without that line, merge only the pull request the user names in this conversation. "Open the pull request" and "the checks passed" are not permission.

## One repository setting

GitHub can finish the merge later, after the required checks turn green. That path needs **Allow auto-merge** turned on (Settings → General → Pull Requests).

Read it before you choose a command:

```bash
gh api repos/<owner>/<repo> --jq .allow_auto_merge
```

- `true`: a pull request whose checks are still running may be set to auto-merge.
- `false`: do not set auto-merge. If the checks are already green, a normal merge is still allowed. If they are still running, stop and tell the user the setting is off. Do not merge early to get around it.

## Gates

Every gate has to pass. If one fails, do not merge, and name the failing gate.

- The pull request is open and is not a draft.
- It targets the repository's default branch.
- It has no merge conflicts.
- It is not labelled `do-not-merge`.
- Nobody has requested changes. An approving review is required when branch protection requires one.
- The required checks are green, or they are still running and auto-merge is allowed so GitHub will wait.
- You can see the check names and conclusions. A missing check list is a failed gate.
- The merge method is the one the repository already uses. If it has no stated method, use squash.

Do not pass `--admin`. Do not skip checks. Do not force the merge. Do not push commits onto the default branch. Merge one pull request, then stop. The next one is a separate run.

## Steps

1. Read the pull request: number, base branch, draft state, mergeable state, review decision, and labels.
2. Read the checks. Wait until each required check has a conclusion, unless you are only arming auto-merge because checks are still running.
3. Apply the gates above.
4. Merge.

Checks already green:

```bash
gh pr merge <number> --squash
```

Checks still running, and `allow_auto_merge` is true:

```bash
gh pr merge <number> --squash --auto
```

Replace `--squash` when the repository's stated method is merge or rebase.

5. Report the pull request URL, the merge commit, the method, and the checks that were green. If you armed auto-merge, say that GitHub will merge it when the required checks pass, and watch that pull request until it merges or a check fails.
6. Delete the head branch only when the user asked, or when the repository already deletes head branches on merge.

## When a check fails after auto-merge is armed

Leave the pull request open. Do not merge it by hand. Report the failed check and stop. Fixing the branch is a separate task on that same branch.

## Change log

- 1.0 (2026-12-11): First version. Merge one pull request when its gates pass, or arm GitHub auto-merge when checks are still running and the repository allows it.
