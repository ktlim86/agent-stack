---
name: auto-pr-merge
description: >
  Merge one open pull request after its gates pass. Having this skill active
  is standing permission for the Checker to auto-merge Green pull requests by
  default, and to tag a version release after that merge. Never merge a Red or
  draft pull request, never merge while a conflict remains, and never skip
  required checks or reviews.
---

# Auto pull request merge

Version: 1.8 (2026-12-31)

This skill is the explicit instruction for the Checker to merge and, after a version-changing merge, to tag. The `git` skill still refuses to merge when nobody asked. Having `auto-pr-merge` active is that ask for the Checker. No extra per-repository standing line and no extra per-pull-request user reply is needed.

This file is the Auto Pull Request Merge Playbook. Copy the starter templates from `references/` into a consuming repository. Keep the model identifier configurable so the same playbook works in Grok Bot, Cursor, Claude Code, OpenCode, and GitHub Copilot.

Spell the full term first. Continuous Integration (CI) means automated checks that run when code changes. A Pull Request (PR) is the review request that asks to bring a branch into the default branch. Maker-Checker means the agent that wrote the change cannot approve or merge that same change. A Common Vulnerabilities and Exposures (CVE) identifier names a published security flaw. A GitHub Security Advisory (GHSA) identifier names the same kind of published flaw on GitHub.

## Roles

- **Maker:** the coding agent. It writes the code, opens the pull request, and fixes what the Checker finds. It never merges, never arms auto-merge, and never approves.
- **Checker:** the owning bot that delegated the work. It is a different agent from the Maker. It reads the full diff against the agreed scope, confirms CI is green, sends problems back to the Maker, and is the only one that merges. After a version-changing merge, the Checker confirms that the tag and release appeared on the merge commit.
- If the same agent wrote the code and owns the pull request, there is no Maker-Checker split. Hand the check and merge to a different owning bot instead of merging its own work. If no other bot is available, ask the owner.
- If the release workflow is missing or failed, the Checker may ask a coding agent to create exactly that one tag and release on the exact merge commit it names. That is a mechanical fallback. It includes no merge and no code change.

GitHub may show the same account as author and merger for both agents. A matching GitHub login alone is not proof that Maker and Checker are the same agent.

## Default Green auto-merge

Having `auto-pr-merge` active is standing permission for the Checker to auto-merge Green pull requests by default.

Check the pull request CI/CD status. If every check that ran is green and at least one check exists, the Checker merges it. Touching a workflow, `CODEOWNERS`, config, security, guardrail, migration, or trading file is not by itself a reason to stop or ask the owner.

Never pause to ask the human owner to merge a Green pull request. The Checker merges straight away, or arms `--auto` if checks are still running and `allow_auto_merge` is true. Prefer merging directly after confirming checks are green over background watch-and-merge scripts. The Maker never arms auto-merge. Only Red escalates to the human owner.

Grok Bot Auto-review is a separate app-level safety check. It reviews each command or connector call. It never reads this playbook, chat, or memory. It honours only the owner's saved Allow and Ask-first rules in the app's Settings. Having this skill active does not by itself stop Auto-review from raising an approval card on a merge. When to use a rule versus this playbook is in `references/rule-vs-playbook.md`. The canonical Allow rule text is in `references/auto-review-rule.md`.

A repository or user can still opt out per pull request with the `do-not-merge` label, draft status, or an explicit opt-out line in repository instructions. An explicit user instruction in this conversation not to merge also stops the merge.

## One repository setting

GitHub can finish the merge later, after the required checks turn green. That path needs **Allow auto-merge** turned on (Settings → General → Pull Requests).

Read it before you choose a command:

```bash
gh api repos/<owner>/<repo> --jq .allow_auto_merge
```

- `true`: a pull request whose checks are still running may be set to auto-merge by the Checker.
- `false`: do not set auto-merge. If the checks are already green, a normal merge is still allowed. If they are still running, stop and tell the user the setting is off. Do not merge early to get around it.

## Gates

Every gate has to pass. If one fails, do not merge, and name the failing gate. Version 1.6 keeps the safety gates. A missing CI category is no longer a failed gate.

- The pull request is open and is not a draft.
- It targets the repository's default branch.
- If it has a merge conflict, the Checker sends it back to the Maker to resolve on the feature branch. Do not merge while a conflict remains. Escalate only when the conflict cannot be resolved.
- It is not labelled `do-not-merge`.
- Nobody has requested changes. An approving review is required when branch protection requires one.
- Before merging, the Checker reads the full diff and confirms it matches the agreed scope. It sends problems back to the Maker. The Maker never submits an approving review on its own pull request, and branch-protection reviews still apply.
- Every check that runs on the pull request is green, and at least one check exists. A check that is still running may wait under `--auto` when auto-merge is allowed. Only the Checker arms `--auto`.
- Skipped or neutral checks do not fail the gate, but at least one check must have succeeded; a check that is still running is pending, not Red.
- You can see the check names and conclusions. A missing check list is a failed gate.
- The merge method is the one the repository already uses. If it has no stated method, use squash.
- A missing CI category is not a stop and does not make the lane Red. The Checker instead does what that missing check would have covered where it can (for example, runs the tests or scans the diff for secrets), and names the missing category in its report. The expected categories are lint and types, tests, and security. Map the repository's actual check names to these categories. A naming difference is not a missing category. A repository with zero checks is still a stop. A check that exists and is failing, missing its result, or required by branch protection is never bypassed.
- A leaked secret is a stop. Do not merge. Flag the owner.
- Maker-Checker separation holds. The Maker cannot approve or merge its own pull request. An approval from the Maker does not count. Obtain a review from a different identity when branch protection requires one. A matching GitHub login alone is not proof that Maker and Checker are the same agent.
- The pull request stays within the repository's pull request size cap. The default cap is **800 changed production lines**, excluding tests, lockfiles including `uv.lock`, generated files, and docs. Read the cap from the `max_prod_changed_lines` key in `.github/auto-merge.yml` when that file exists. When that file is missing, use the default cap of 800. A value of `0` disables the cap only when the owner set that value on purpose. An unrecognized cap key, or a non-integer or negative cap, fails closed. If the production-line count is over the cap, the lane is Yellow: the Checker sends it back to the Maker to split or otherwise resolve, then the Checker merges once the pull request is Green. Do not escalate that Yellow result to the human owner.
- Live-trading execution and production deploy still need the owner's explicit approval. Merging the pull request is not that approval.

Do not pass `--admin`. Do not skip checks. Do not force the merge. Do not push commits onto the default branch. The Checker merges one pull request, then stops. The next one is a separate run.

## 7 Good Pull Request criteria

All seven criteria must pass, together with the mechanical gates above. A miss on any one criterion blocks auto-merge. The Checker sends a miss back to the Maker.

1. **Single, clear scope.** One story, fix, or task. No unrelated drive-by refactors.
2. **Traceability to intent.** The pull request links to its issue, story card, or specification, and it delivers that exact scope.
3. **Complete pull request description.** Say what changed, why, the exact verification commands and test counts, and any user-facing or configuration impact.
4. **Right-sized production diff.** Default cap of **800 changed production lines** per pull request, excluding tests, lockfiles including `uv.lock`, generated files, and docs. The cap is the `max_prod_changed_lines` key in `.github/auto-merge.yml`. Set `0` only when the owner needs to disable it on purpose.
5. **Real test coverage.** Mirrored unit tests live under `tests/`, never colocated in `src/`. A bug fix adds a regression test. No skipped tests, weakened assertions, or unwaived linter or type suppressions.
6. **Safe and reversible.** Configuration and database changes are additive and idempotent, meaning a retry does not double-apply the change. No destructive data operations. The change is cleanly undoable with `git revert`.
7. **Docs and version hygiene.** Update `README.md`, config examples, and version or changelog entries when user-facing behavior or schemas change.

## Traffic-light merge lanes

A GitHub Actions triage workflow reads `.github/auto-merge.yml` when that file exists and labels the pull request. Copy `references/auto-merge.yml` and `references/pr-triage.yml` into the consuming repository. A missing `.github/auto-merge.yml` does not make the lane Red.

### Green (`merge:green` — merge straight away)

The Checker merges straight away. Do not run a Large Language Model (LLM) Checker review loop on a Green pull request. All of these must be true:

- Every CI check that finished is success, skipped, or neutral, at least one check succeeded, and none are still running.
- Deterministic Layer 1 checks pass.
- The production diff is at most 800 lines, unless the configured cap is `0`.
- Waivers are valid.

A change to a workflow, `CODEOWNERS`, config, security, guardrail, migration, or trading file can still be Green. A missing CI category can still be Green.

### Yellow (`merge:yellow` — auto-check and resolve within the agent)

Do not merge a Yellow pull request until the Yellow check is done. The Checker sends the Yellow work back to the Maker. Do not escalate Yellow to the human owner. Any one of these is enough:

- More than 800 production lines: split the pull request.
- A new external dependency, or a dependency manifest change such as `package.json`, `pyproject.toml`, or `requirements*.txt`: verify and justify the dependency.
- A public interface change, or an additive database schema change: run the internal check and fix.

A dependency manifest, public interface, or additive schema file can stay in the diff, so Layer 1 may still report Yellow after the check. Once the Yellow check is done and CI is green, the Checker merges. An over-cap Yellow still needs a split or another size fix before merge. Do not wait for a lasting Yellow file change to disappear from the diff.

### Red (`merge:red` — stop and ask the owner)

Stop. Inspect why at `medium` reasoning. Do not merge while the lane is Red. Red is the only lane that escalates to the human owner. Any one of these is enough:

- Genuine doubt the Checker cannot resolve.
- A security waiver that still needs human owner approval.
- A safeguard stop: draft, an unresolved conflict after the Maker tried to fix it, `do-not-merge`, an explicit instruction not to merge, a leaked secret, a required review that is still missing, production deploy, live trading, or `--admin`.
- A CI check that exists and is failing or missing its result, and the Maker cannot fix the real cause.
- The repository has zero CI checks.
- A deterministic Layer 1 gate failed, and the Maker cannot fix it.
- The same agent wrote the code and owns the pull request, and no other owning bot is available to check and merge.

When a pull request is Red or failed, invoke the LLM Checker only then, at `medium` reasoning, to diagnose the root cause and guide the fix. Never bypass a Red Continuous Integration check. If CI is not green, the Checker sends the failure back to the Maker, waits for CI to go green, and then merges. Fixes must address the real cause. Do not disable or weaken the check.

If the problem cannot be resolved, or there is genuine doubt, flag the owner. Include the pull request link, the exact question, and the recommendation. After the owner gives guidance and CI is green, the Checker merges.

## Two-layer Maker-Checker and tiered reasoning

### Layer 1 — Deterministic Checker

This is a $0 script in GitHub Actions. It checks:

- the 800-line production diff cap
- that at least one CI check exists, and that every check that ran is green
- `.security/waivers.yml` validity and expiry
- Maker agent is not Checker agent, whenever both agent identities are supplied

Copy `references/check_auto_merge_gates.py` as the starter Layer 1 script. The triage workflow may read GitHub logins for `MAKER` and `CHECKER`. GitHub may show the same account as author and merger for both agents, so a matching GitHub login alone is not a Maker-Checker failure. Compare agent identities only when `MAKER_AGENT` and `CHECKER_AGENT` are both supplied. Do not hardcode a bot login as the Checker identity. Layer 2 runs only on a Red or failed pull request.

A missing `.github/auto-merge.yml` uses the default cap, default Yellow rules, and default CI category names. Those default categories accept common check names such as `Lint and type-check`, `Tests`, and `Security`. Map the repository's actual check names to the categories. A naming difference is not a missing category. A missing category is reported, not treated as Red. A missing config file does not fail closed as Red.

### Layer 2 — Independent AI semantic Checker, Red only

Do not run Layer 2 on a Green pull request. Green means every CI check that ran is green, at least one check exists, and deterministic Layer 1 checks passed, so the Checker merges straight away.

Invoke Layer 2 only when the pull request is Red or failed. The Checker runs in a separate sandbox or session from the Maker. A different model family is recommended. The Maker must not run this check on its own pull request.

- **Red or failed → `medium` reasoning.** Diagnose the root cause and guide the fix. **Never bypass a Red Continuous Integration check to merge.** Route either to a real code, test, or lint fix on the Maker branch, or, if the failure is an unfixable upstream security advisory such as `pip-audit` or `npm audit` with no patch yet, stop in Red and draft a time-bound `.security/waivers.yml` entry for human owner approval.
- After the fix, rerun Layer 1. If the pull request is Green, the Checker merges straight away. Do not start another LLM review loop.

Keep the specific model identifier configurable in `.github/auto-merge.yml`. Document Grok Build's `deepseek-v41-flash-1017` as the recommended concrete example, with `failed_reasoning: medium`. Other hosts fill in their own model identifier.

## Time-bound security waivers

An agent may propose a waiver. Only a human owner approves that waiver. The agent does not approve its own waiver. After the owner approves, the waiver is recorded and, when CI is green, the Checker merges.

Each entry requires:

- exact advisory `id` (`CVE-...` or `GHSA-...`)
- `package`
- `severity`
- `reason`
- `mitigation`
- `approved_by`
- `expires_at`
- `recheck_on_fix`
- `tracking_issue`

Mandatory expiry ceilings:

- **14 days** maximum for `critical` or `high`
- **30 days** maximum for `medium` or `low`
- **default 30 days**
- never permanent

The CI waiver-check wrapper fails when:

- a new unwaived vulnerability appears
- any waiver is expired
- a waived advisory now has an upstream fix

A weekly recheck cron runs the same wrapper. Copy these starters:

- `references/auto-merge.yml` → `.github/auto-merge.yml`
- `references/waivers.yml` → `.security/waivers.yml`
- `references/check_security_waivers.py` → the CI waiver-check wrapper
- `references/waiver-recheck.yml` → the weekly recheck workflow
- `references/pr-triage.yml` → the traffic-light triage workflow
- `references/check_auto_merge_gates.py` → the Layer 1 deterministic Checker

## Tag after a version-changing merge

Owner rule, for every repository the owner owns: GitHub itself creates the version tag and release when a merge to the default branch changes the package version. A merge that leaves the version alone creates no tag. The Maker sets the new version and changelog entry in the pull request when the change deserves a release. The Checker confirms the version before merging, then confirms after the merge that the tag and release appeared on the merge commit.

A repository that declares a package version but has no release workflow gets one. The Maker adds it in its next pull request there, or in its own small pull request. A repository with no package version gets no tags. Do not invent a version for it.

Copy `references/release.yml` and `references/release_on_version_change.py` into the consuming repository. The version file and the optional manifest list are configurable. Supported version files include `apm.yml`, `pyproject.toml`, and `package.json`. Before adding the workflow, check for workflows triggered by tags or releases. If a tag or release would start a production deploy or live trading, do not add it without the owner's explicit approval. Tags and releases created with `GITHUB_TOKEN` do not start other workflows, so a repository that publishes from a tag needs that considered explicitly.

Never move or overwrite a tag. If the release workflow is missing or failed, the existing coding-agent tagging step stays as the fallback: the Checker may ask a coding agent to create exactly that one tag and release on the exact merge commit it names. That is a mechanical step. It includes no merge and no code change. If pushing a tag triggers a production deploy or live trading, the owner's explicit approval is still required first.

## Steps

1. The Checker reads the pull request: number, base branch, draft state, mergeable state, review decision, labels, author, changed files, and changed-line count. Count production lines separately from tests, lockfiles including `uv.lock`, generated files, and docs. Read the full diff and confirm it matches the agreed scope. Send problems back to the Maker.
2. Read the checks. Confirm at least one check exists and that every check that ran is green. Map the repository's actual check names to the expected CI categories. A naming difference is not a missing category. A missing category is not a stop: do what that missing check would have covered where you can, and name the missing category in the report. Wait until each existing check has a conclusion, unless the Checker is only arming auto-merge because checks are still running. If the pull request has a merge conflict, send it back to the Maker to resolve first.
3. Apply the gates above, including Maker-Checker separation, the size cap, valid waivers, the traffic-light lane, and Layer 1. Run Layer 2 only when the pull request is Red or failed.
4. The Checker merges a Green pull request straight away. Do not run an LLM Checker review loop on Green. Yellow stays open while the Maker resolves it. Once the Yellow check is done and CI is green, the Checker merges, even if Layer 1 still reports Yellow because a dependency manifest, public interface, or additive schema file remains in the diff. Do not escalate Yellow to the human owner. If CI is not green, send the real cause back to the Maker, wait for Green, and merge. Red stays open, is inspected at `medium` reasoning, and is flagged out to the human owner only when it cannot be resolved or there is genuine doubt. Prefer merging directly after confirming checks are green over background watch-and-merge scripts.

Checks already green:

```bash
gh pr merge <number> --squash
```

Checks still running, and `allow_auto_merge` is true:

```bash
gh pr merge <number> --squash --auto
```

Replace `--squash` when the repository's stated method is merge or rebase. Only the Checker runs these commands.

5. If Auto-review blocks the merge and no saved rule covers it, the Checker proposes the exact text from `references/auto-review-rule.md` with ProposeRuleChange. Prefer updating an existing narrower merge rule to adding a second. Tell the owner one line why. Do not retry the merge until that rule is saved. Never route around the block with a script, a renamed command, or a split command. A denied or expired card is final for that action.
6. After the merge, if the pull request changed the package version, the Checker confirms that the release workflow created the tag and release on the merge commit. Use the coding-agent fallback only when that workflow is missing or failed.
7. Report the pull request URL, the merge commit, the method, the checks that were green, any missing CI category, and the tag when one was created. If auto-merge was armed, say that GitHub will merge it when the required checks pass, and watch that pull request until it merges or a check fails.
8. Delete the head branch only when the user asked, or when the repository already deletes head branches on merge.

## When a check fails after auto-merge is armed

Leave the pull request open. Do not merge it by hand while the check is red. The Checker sends the real cause back to the Maker on that same branch, waits for CI to go green, and then merges. Never disable or weaken the check to make it pass. If the Maker cannot fix the failure, or the failure is an unfixable security advisory, flag the owner with the pull request link, the exact question, and the recommendation. If CI failed, run Layer 2 at `medium` reasoning. Never bypass the red check to merge.

## References

- `references/auto-review-rule.md`: the canonical Auto-review Allow rule text. This file is the only place that wording changes. The saved Settings rule mirrors it.
- `references/rule-vs-playbook.md`: when a bot uses an Auto-review rule versus this playbook.
- `references/auto-merge.yml`: repository config for the `max_prod_changed_lines` 800-line cap, Yellow path rules, Checker model, `medium` reasoning on Red, and waiver ceilings.
- `references/waivers.yml`: time-bound waiver schema and an example entry.
- `references/check_security_waivers.py`: CI wrapper for `pip-audit` and `npm audit` JavaScript Object Notation (JSON) output.
- `references/waiver-recheck.yml`: weekly recheck cron workflow.
- `references/pr-triage.yml`: GitHub Actions triage that applies `merge:green`, `merge:yellow`, or `merge:red`.
- `references/check_auto_merge_gates.py`: Layer 1 deterministic Checker.
- `references/release.yml`: release workflow that tags only when the package version changed.
- `references/release_on_version_change.py`: standard-library release planner and publisher.

## Change log

- 1.8 (2026-12-31): Add `references/auto-review-rule.md` as the only place the Grok Bot Auto-review Allow rule wording changes. Add `references/rule-vs-playbook.md` so bots use a playbook for process and an Auto-review rule only to unlock an action the owner already wants automatic. If Auto-review blocks a merge and no saved rule covers it, the Checker proposes the exact text from `references/auto-review-rule.md` with ProposeRuleChange, prefers updating an existing narrower merge rule to adding a second, tells the owner one line why, and does not retry until the rule is saved. Prefer merging directly after confirming checks are green over background watch-and-merge scripts. Never route around an Auto-review block. A denied or expired card is final for that action.
- 1.7 (2026-12-29): GitHub creates the version tag and release when a merge to the default branch changes the package version. A merge that leaves the version alone creates no tag. The Maker sets the new version and changelog entry when the change deserves a release. The Checker confirms the version before merging and confirms the tag and release after the merge. A repository with a package version and no release workflow gets one. A repository with no package version gets no tags. The coding-agent tagging step remains only as the fallback when the workflow is missing or failed.
- 1.6 (2026-12-29): The Maker writes the code, opens the pull request, and fixes what the Checker finds. The Maker never merges, never arms auto-merge, and never approves. The Checker is the owning bot that delegated the work, a different agent from the Maker. The Checker reads the full diff, confirms CI is green, sends problems back to the Maker, and is the only one that merges. The Checker owns the tag and release decision after its merge. If the same agent wrote the code and owns the pull request, hand the check and merge to a different owning bot; if none is available, ask the owner. If the Checker has no tag tool, it may ask a coding agent to create exactly that one tag and release on the named merge commit, with no merge and no code change. A matching GitHub login alone is not proof that Maker and Checker are the same agent. When every check that runs is green and at least one check exists, the Checker merges. A missing CI category is no longer a stop and does not make the lane Red. Zero checks is still a stop. Never move or overwrite a tag. A tag that would trigger production deploy or live trading still needs owner approval.
- 1.5 (2026-12-28): Merge a Green pull request even when it touches a workflow, `CODEOWNERS`, config, security, guardrail, migration, or trading file. A missing `.github/auto-merge.yml` no longer fails closed as Red. Default CI categories accept common check names such as `Lint and type-check`, `Tests`, and `Security`. The agent maps the repository's actual check names to the categories; a naming difference is not a missing category. If CI is not green, the owning agent fixes the real cause when capable, waits for Green, and merges itself. Once the agent has done the Yellow check and CI is green, the agent merges itself, even when a dependency manifest, public interface, or additive schema file remains in the diff. Try to resolve a merge conflict itself first, and escalate only when it cannot. An unfixable security advisory still needs owner waiver approval; the agent does not approve its own waiver, and after approval it records the waiver and merges when CI is green. Flag the owner only for genuine doubt, waiver approval, or a safeguard stop, with the pull request link, the exact question, and a recommendation. After owner guidance and Green CI, the owning agent merges itself. When coding was delegated, the delegating agent owns the merge. Keep draft, `do-not-merge`, leaked-secret, no-`--admin`, live-trading, and production-deploy stops. Keep the 800-line cap and Maker-Checker, resolved by the agent where possible. Red remains the lane that stops and asks the owner.
- 1.4 (2026-12-28): Make Green auto-merge the default when this skill is active. Replace the stale standing-permission section with Default Green auto-merge. Never pause to ask the human owner to merge a Green pull request. Merge straight away, or arm `--auto` when checks are still running and `allow_auto_merge` is true. Only Red escalates to the human owner. A repository or user can still opt out per pull request with the `do-not-merge` label, draft status, or an explicit opt-out line in repository instructions. Keep every safety gate: the three required Continuous Integration categories, the 800-line production diff cap, zero protected Red paths, valid time-bound waivers, Maker-Checker separation, no `--admin`, no force merge, and no pushing directly to the default branch.
- 1.3 (2026-12-27): Align traffic-light lanes with the Maker-to-Checker merge contract. Green still merges straight away with no Large Language Model Checker loop. Yellow is auto-checked and resolved within the agent, then merged once Green, with no human escalation. Red is the only lane that flags out to the human owner, after `medium` reasoning inspection, and never bypasses a red Continuous Integration check. Detect Yellow from a production diff over 800 lines or a dependency manifest change. Exclude `uv.lock` from the production-line count. Remove the stale solo `checker-review` status check and `checker_uncertainty` leftovers.
- 1.2 (2026-12-27): Turn this skill into a complete Auto Pull Request Merge Playbook. Add the 7 Good Pull Request criteria, traffic-light merge lanes, a two-layer Maker-Checker, and time-bound security waivers. Default the production diff cap to 800 changed production lines, excluding tests, lockfiles, generated files, and docs. Count that diff from the merge-base. Exclude root-level Markdown files. Match Continuous Integration check names case-insensitively. Fail closed when `.github/auto-merge.yml` is missing. Green means merge straight away with no Large Language Model Checker loop. Red means inspect why, using `medium` reasoning only then, and never bypass a Red check. Yellow means a quick owner check or a split. Add starter templates under `references/`. Keep every version 1.1 gate: standing permission, no `--admin`, no force merge, no merging drafts, conflicts, or `do-not-merge`, the three required CI categories, protected high-risk paths, Maker-Checker separation, and a size cap.
- 1.1 (2026-12-21): Require a non-empty, verified set of Continuous Integration check categories before auto-merge: code lint and type checks, tests plus test-structure guardrails, and security, secrets, and dependency scans. Block auto-merge on protected high-risk paths unless a human owner explicitly approves and merges. Enforce Maker-Checker separation, so the agent that authored the pull request cannot approve it. Respect any repository pull request size cap. Keep the version 1.0 gates: no `--admin`, no force merge, no merging drafts, conflicts, or `do-not-merge`, and standing permission is still required.
- 1.0 (2026-12-11): First version. Merge one pull request when its gates pass, or arm GitHub auto-merge when checks are still running and the repository allows it.

## Legend

- **Checker:** the owning bot that delegated the work. It reviews and is the only one that merges.
- **CI:** Continuous Integration, automated checks that run when code changes.
- **CVE:** Common Vulnerabilities and Exposures, a published identifier for a security flaw.
- **GHSA:** GitHub Security Advisory, GitHub's published identifier for a security flaw.
- **JSON:** JavaScript Object Notation, a machine-readable text format.
- **LLM:** Large Language Model, used here only to inspect a Red or failed pull request. Yellow is resolved by sending the work back to the Maker.
- **Maker:** the coding agent that writes the code and opens the pull request.
- **Maker-Checker:** a two-role control. The Maker creates or updates the work. The Checker is a different agent who verifies it and merges.
- **PR:** Pull Request, the review request that asks to bring a branch into the default branch.
- **Auto-review:** Grok Bot's app-level safety check on each command or connector call. It never reads playbooks, chat, or memory. It honours only the owner's saved Allow and Ask-first rules in Settings.
