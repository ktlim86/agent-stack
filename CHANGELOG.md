# Change log

## v1.21.0 (2027-01-01)

- The package version in `apm.yml` is 1.21.0. Plugin manifests use 1.21.0 as well.
- `delusion-engineer` 1.19: `references/core-standards.md` keeps the 1000x line and adds "How 1000x is measured". The agent picks the relevant metrics, measures each one before and after with the same command and input, and always shows the `Metric | Goal | Before | After | Ratio | Hit?` table. Build, verify, optimize, data-build, and data-verify capture those metrics and show the table. A missed 1000x goal shows the real ratio and the blocker to the next 10x.

| Skill | Version |
|---|---|
| delusion-engineer | 1.19 |

Earlier skills keep the versions from v1.20.0. Agents are unchanged.

## v1.20.0 (2027-01-01)

- The package version in `apm.yml` is 1.20.0. Plugin manifests use 1.20.0 as well.
- `reflect-and-improve` 3.0: the goal is that each task is done better than the last. Instruction changes are a by-product. After every task, write `REFLECT NOTE` lessons. At the start of the next task, apply the relevant lessons. Weekly Gate mode stays as in 2.0.
- `work-ledger` 1.2: adds the `APPLIED NOTES` entry used when recent lessons are applied at the start of a task. `REFLECT NOTE` points are phrased as lessons for next time.
- `quant-mode` 1.10, `delusion-engineer` 1.18, `delusion-wealth-manager` 1.4, `career-mentor-playbooks` 1.1, and `lifestyle-mode` 1.1: after every task, run `reflect-and-improve`. At the start of a task, apply the relevant lessons.

| Skill | Version |
|---|---|
| reflect-and-improve | 3.0 |
| work-ledger | 1.2 |
| quant-mode | 1.10 |
| delusion-engineer | 1.18 |
| delusion-wealth-manager | 1.4 |
| career-mentor-playbooks | 1.1 |
| lifestyle-mode | 1.1 |

Earlier skills keep the versions from v1.19.0. Agents are unchanged.

## v1.19.0 (2026-12-31)

- The package version in `apm.yml` is 1.19.0. Plugin manifests use 1.19.0 as well.
- `reflect-and-improve` 2.0: reflection covers owner corrections, interaction friction, the agent's own work quality, and a keep-doing list. End-of-task mode writes `REFLECT NOTE` entries only. Weekly mode clusters notes, replays proposals, and hands them to the Gate. The Gate batches accepted changes into one pull request per week through a Maker. The reflecting agent never edits instructions and never opens that pull request.
- `work-ledger` 1.1: adds the `REFLECT NOTE` entry format and the append-only `## REFLECT-REVIEW SNAPSHOT` line.
- `quant-mode` 1.9, `delusion-engineer` 1.17, and `delusion-wealth-manager` 1.3: end-of-task reflection writes ledger notes only. Weekly reflection sends proposals to the Gate.

| Skill | Version |
|---|---|
| reflect-and-improve | 2.0 |
| work-ledger | 1.1 |
| quant-mode | 1.9 |
| delusion-engineer | 1.17 |
| delusion-wealth-manager | 1.3 |

Earlier skills keep the versions from v1.18.0. Agents are unchanged.

## v1.18.0 (2026-12-31)

- The package version in `apm.yml` is 1.18.0. Plugin manifests use 1.18.0 as well.
- `delusion-wealth-manager` 1.2: add `optimise-portfolio`, `market-scan`, and `cpf-update`. `init` sets up the Google Drive sheet `Finance/<USER>/overall_finance` with Financial Health, Wealth Protection, Wealth Growth, and Goals, and never overwrites existing data. `monthly-review` writes the month into Financial Health. `periodic-review` scores each goal red, amber, or green. CPF figures are re-verified live before advice.

| Skill | Version |
|---|---|
| delusion-wealth-manager | 1.2 |

Earlier skills keep the versions from v1.17.0. Agents are unchanged.

## v1.17.0 (2026-12-31)

- The package version in `apm.yml` is 1.17.0. Plugin manifests use 1.17.0 as well.
- `auto-pr-merge` 1.8: `references/auto-review-rule.md` is the only place the Grok Bot Auto-review Allow rule wording changes. The saved Settings rule mirrors that text. `references/rule-vs-playbook.md` tells bots to keep process in the playbook and to use an Auto-review rule only when a card appears for an action the owner already wants automatic. If Auto-review blocks a merge and no saved rule covers it, the Checker proposes the exact rule text with ProposeRuleChange, prefers updating an existing narrower merge rule, tells the owner one line why, and does not retry until the rule is saved. Prefer merging directly after confirming checks are green over background watch-and-merge scripts.

| Skill | Version |
|---|---|
| auto-pr-merge | 1.8 |

Earlier skills keep the versions from v1.16.0. Agents are unchanged.

## v1.16.0 (2026-12-31)

- The package version in `apm.yml` is 1.16.0. Plugin manifests use 1.16.0 as well.
- Add `delusion-wealth-manager` 1.0. Sixteen playbooks for Singapore wealth planning: init, client discovery, net worth and cash flow, cash-flow tracking, CPF optimisation, protection and insurance, investment portfolio, stock research, portfolio stress test, retirement and decumulation, property and debt, tax and SRS, estate, monthly review, periodic review, and auto end to end. The skill is trained to the full syllabus of CMFAS, CKA, CAR, CFP, ChFC, CFA, and CAIA, and never claims a licence or certification. CPF, healthcare, tax, and regulatory figures are taken from official sources and must be re-checked live before quoting.

| Skill | Version |
|---|---|
| delusion-wealth-manager | 1.0 |

Earlier skills keep the versions from v1.15.0. Agents are unchanged.

## v1.15.0 (2026-12-31)

- The package version in `apm.yml` is 1.15.0. Plugin manifests use 1.15.0 as well.
- `delusion-engineer` 1.16: engineering playbooks always work from a Feature Map. Init records Git worktrees at `<project root>/.gittrees/<name>` and adds `.gittrees/` to the project's `.gitignore`. Build creates every worktree under `.gittrees/`, ties it to a Feature Map story or sprint id, refuses to create a worktree until `.gittrees/` is ignored, and removes the worktree after its branch is merged. Hosts without local Git still use separate branches or sequential sprints. Ready-to-merge and the guardrail script fail a pull request that would commit anything under `.gittrees/`.

| Skill | Version |
|---|---|
| delusion-engineer | 1.16 |

Earlier skills keep the versions from v1.14.0. Agents are unchanged.

## v1.14.0 (2026-12-29)

- The package version in `apm.yml` is 1.14.0. Plugin manifests use 1.14.0 as well.
- `auto-pr-merge` 1.7: GitHub creates the version tag and release when a merge to the default branch changes the package version. A merge that leaves the version alone creates no tag. The Maker sets the new version and changelog entry when the change deserves a release. The Checker confirms the version before merging and confirms the tag and release after the merge. The coding-agent tagging step remains only as the fallback when the release workflow is missing or failed.
- `delusion-engineer` 1.15: Checker rules, playbooks, and `references/ready-to-merge.md` now name `auto-pr-merge` 1.7.
- `delegate-coding-cursor` 1.3: after a version-changing merge, the Checker confirms the tag and release created by the release workflow.
- `git` 1.4: after a version-changing merge, the Checker confirms the tag and release created by the release workflow.
- `reflect-and-improve` 1.2: after a version-changing merge, the Checker confirms the tag and release created by the release workflow.
- This repository now runs that release workflow on push to `main`, and pull request CI runs the release planner tests and the auto-pr-merge reference tests.

| Skill | Version |
|---|---|
| auto-pr-merge | 1.7 |
| delusion-engineer | 1.15 |
| delegate-coding-cursor | 1.3 |
| git | 1.4 |
| reflect-and-improve | 1.2 |

Earlier skills keep the versions from v1.13.0. Agents are unchanged.

## v1.13.0 (2026-12-29)

- The package version in `apm.yml` is 1.13.0. Plugin manifests use 1.13.0 as well.
- `auto-pr-merge` 1.6: the Maker writes the code, opens the pull request, and fixes what the Checker finds. The Maker never merges, never arms auto-merge, and never approves. The Checker is the owning bot that delegated the work, a different agent from the Maker. The Checker reads the full diff, confirms Continuous Integration is green, sends problems back to the Maker, and is the only one that merges. The Checker owns the tag and release decision after its merge. If the same agent wrote the code and owns the pull request, hand the check and merge to a different owning bot; if none is available, ask the owner. A matching GitHub login alone is not proof that Maker and Checker are the same agent. When every check that runs is green and at least one check exists, the Checker merges. A missing Continuous Integration category is no longer a stop and does not make the lane Red. Zero checks is still a stop. Never move or overwrite a tag.
- `delusion-engineer` 1.14: Checker rules, playbooks, and `references/ready-to-merge.md` now name `auto-pr-merge` 1.6. The Maker never merges.
- `delegate-coding-cursor` 1.2: the coding agent is the Maker. The owning bot is the Checker, reviews the full diff, merges under `auto-pr-merge` 1.6, and owns the tag decision after a version-changing merge.
- `git` 1.3: when `auto-pr-merge` is active, the Maker opens the pull request and the Checker reviews, merges, and tags under that skill.
- `reflect-and-improve` 1.1: a reflection pull request follows `auto-pr-merge` when that skill is active. The Maker never merges.
- `CONTRIBUTING.md` allows the package version bump and changelog in the same pull request as the skill change.

| Skill | Version |
|---|---|
| auto-pr-merge | 1.6 |
| delusion-engineer | 1.14 |
| delegate-coding-cursor | 1.2 |
| git | 1.3 |
| reflect-and-improve | 1.1 |

Earlier skills keep the versions from v1.12.0. Agents are unchanged except where merge and tag instructions now follow `auto-pr-merge`.

## v1.12.0 (2026-12-29)

- The package version in `apm.yml` is 1.12.0. Plugin manifests use 1.12.0 as well.
- `quant-mode` 1.8: start small, always. Before any full run, build or fix, try the smallest slice that could prove it wrong, grow in steps, and measure time and peak memory. A small run checks code and logic. It is not evidence that a strategy works, and it never uses the sealed out-of-sample range. Claims match their evidence. A status or timing claim names what was checked, or it is labelled unverified. `quick-test` reproduces or ports an earlier study from the original code, data and trade list.

| Skill | Version |
|---|---|
| quant-mode | 1.8 |

Earlier skills keep the versions from v1.11.0. Agents are unchanged.

## v1.11.0 (2026-12-28)

- The package version in `apm.yml` is 1.11.0. Plugin manifests use 1.11.0 as well.
- `auto-pr-merge` 1.5: a Green pull request merges even when it touches a workflow, `CODEOWNERS`, config, security, guardrail, migration, or trading file. A missing `.github/auto-merge.yml` no longer fails closed as Red. Default Continuous Integration categories accept common check names such as `Lint and type-check`, `Tests`, and `Security`. The agent maps the repository's actual check names to the categories. Once the agent has done the Yellow check and Continuous Integration is green, the agent merges itself, even when a dependency manifest, public interface, or additive schema file remains in the diff. The agent tries to resolve a merge conflict itself first. If Continuous Integration is not green, the owning agent fixes the real cause when capable, waits for Green, and merges itself. An unfixable security advisory still needs owner waiver approval; after approval the agent records the waiver and merges when Continuous Integration is green. Red remains the lane that stops for genuine doubt, waiver approval, or a safeguard stop. After owner guidance and Green Continuous Integration, the owning agent merges itself.
- `delusion-engineer` 1.13: Checker rules, playbooks, and `references/ready-to-merge.md` now name `auto-pr-merge` 1.5. Database migrations are no longer Red solely because that path changed.
- `delegate-coding-cursor` 1.1: the delegating agent owns the merge and follows `auto-pr-merge`. The coding agent still does not merge.
- `git` 1.2: when `auto-pr-merge` is active, the owning agent merges a Green pull request itself.

| Skill | Version |
|---|---|
| auto-pr-merge | 1.5 |
| delusion-engineer | 1.13 |
| delegate-coding-cursor | 1.1 |
| git | 1.2 |

Earlier skills keep the versions from v1.10.1. Agents are unchanged.

## v1.10.1 (2026-12-28)

- The package version in `apm.yml` is 1.10.1. Plugin manifests use 1.10.1 as well.
- `auto-pr-merge` 1.4: having this skill active is standing permission to auto-merge Green pull requests by default. No extra per-repository standing line or per-pull-request user reply is needed. Never pause to ask the human owner to merge a Green pull request. Merge straight away, or arm `--auto` when checks are still running and `allow_auto_merge` is true. Only Red escalates to the human owner. A repository or user can still opt out with the `do-not-merge` label, draft status, or an explicit opt-out line in repository instructions. Every safety gate stays in force.
- `delusion-engineer` 1.12: Checker rules, playbooks, and `references/ready-to-merge.md` now name `auto-pr-merge` 1.4. Ship merges a Green pull request straight away instead of waiting for a separate owner merge ask.

| Skill | Version |
|---|---|
| auto-pr-merge | 1.4 |
| delusion-engineer | 1.12 |

Earlier skills keep the versions from v1.10.0. Agents are unchanged.

## v1.10.0 (2026-12-28)

- The package version in `apm.yml` is 1.10.0. Plugin manifests use 1.10.0 as well.
- `quant-mode` 1.7: a strategy test needs a testable hypothesis or a statistical anomaly. A known cause is optional; if the cause is unknown, label the idea as an unexplained empirical anomaly. Blind magic-number tweaking on noise stays forbidden. Creative in-sample grilling of the full dataset and genuinely different structural angles are allowed, with out-of-sample sealed and every round counted. A failed version 1 quick test is not a drop. An idea is dropped only after grilling the full data and testing multiple genuinely different angles.

| Skill | Version |
|---|---|
| quant-mode | 1.7 |

Earlier skills keep the versions from v1.9.0. Agents are unchanged.

## v1.9.0 (2026-12-27)

- The package version in `apm.yml` is 1.9.0. Plugin manifests use 1.9.0 as well.
- `delusion-engineer` 1.11: split Day 1 and Day 2 into eleven standalone data playbooks under `playbooks/data-engineering/`. `data-day1.md` and `data-day2.md` are thin end-to-end automatic orchestrators. Day 1 Stage 7 `data-verify.md` keeps the pass/fail Data-Quality Check. Users can invoke any of the eleven modes directly, or `data-day1` / `data-day2` for a full automatic run.

| Skill | Version |
|---|---|
| delusion-engineer | 1.11 |

Earlier skills keep the versions from v1.8.1. Agents are unchanged.

## v1.8.1 (2026-12-27)

- The package version in `apm.yml` is 1.8.1. Plugin manifests use 1.8.1 as well.
- `auto-pr-merge` 1.3: Green still merges straight away. Yellow is auto-checked and resolved within the agent, then merged once Green. Red is the only lane that flags out to the human owner. Layer 1 now detects Yellow from a production diff over 800 lines or a dependency manifest change, excludes `uv.lock` from the production-line count, and drops the stale solo `checker-review` status check and `checker_uncertainty` leftovers.
- `delusion-engineer` 1.10: add `references/ready-to-merge.md` as the single Maker-to-Checker pre-flight checklist. Build, verify, ship, Day 1, and Day 2 link that contract. Day 1 Stage 7 runs data quality checks as a pass or fail gate. Traffic-light wording matches `auto-pr-merge` 1.3.

| Skill | Version |
|---|---|
| auto-pr-merge | 1.3 |
| delusion-engineer | 1.10 |

Earlier skills keep the versions from v1.8.0. Agents are unchanged.

## v1.8.0 (2026-12-27)

- The package version in `apm.yml` is 1.8.0. Plugin manifests use 1.8.0 as well.
- `auto-pr-merge` 1.2: complete Auto Pull Request Merge Playbook with the 7 Good Pull Request criteria, traffic-light merge lanes, a two-layer Maker-Checker, time-bound security waivers, a default cap of 800 changed production lines, and starter templates under `references/`. Green pull requests merge straight away. Red or failed pull requests are inspected at `medium` reasoning. Every version 1.1 gate stays in force.
- `delusion-engineer` 1.9: spec, story cards, `feature-map.yaml`, and sprint slicing keep each pull request at or under 800 changed production lines, excluding tests, lockfiles, generated files, and docs. Build, verify, and `references/engineering-guardrails.md` name the 7 Good Pull Request criteria and traffic-light lanes, require mirrored unit tests under `tests/`, and remind the Maker that a Green pull request merges straight away, while a Red or failed pull request is inspected at `medium` reasoning.

| Skill | Version |
|---|---|
| auto-pr-merge | 1.2 |
| delusion-engineer | 1.9 |

Earlier skills keep the versions from v1.7.2. Agents are unchanged.

## v1.7.2 (2026-12-26)

- The package version in `apm.yml` is 1.7.2. Plugin manifests use 1.7.2 as well.
- `delusion-engineer` 1.8: TypeScript and JavaScript unit tests now mirror `src/` under `tests/` (for example `src/orders/pricing.ts` maps to `tests/orders/pricing.test.ts`) instead of colocating inside `src/`. `src/` holds production code only.

| Skill | Version |
|---|---|
| delusion-engineer | 1.8 |

Earlier skills keep the versions from v1.7.1. Agents are unchanged.

## v1.7.1 (2026-12-26)

- The package version in `apm.yml` is 1.7.1. Plugin manifests use 1.7.1 as well.
- `delusion-engineer` 1.7: rename Agile Feature Map execution groups from wave/waves to sprint/sprints. Story cards, `feature-map.yaml`, spec, build, init, Day 1, data-init, the playbook index, and the data stack now use `sprint:`, `sprints:`, Sprint 0, sprint order, and `--sprint <n>`.

| Skill | Version |
|---|---|
| delusion-engineer | 1.7 |

Earlier skills keep the versions from v1.7.0. Agents are unchanged.

## v1.7.0 (2026-12-24)

- The package version in `apm.yml` is 1.7.0. Plugin manifests use 1.7.0 as well.
- Add `career-mentor-playbooks` 1.0. Four playbooks: resume critique and rewrite, workplan to high-value impact, LinkedIn role scan and standout map, and recruiter marketing and positioning.

| Skill | Version |
|---|---|
| career-mentor-playbooks | 1.0 |

Earlier skills keep the versions from v1.6.6. Agents are unchanged.

## v1.6.6 (2026-12-21)

- The package version in `apm.yml` is 1.6.6. Plugin manifests use 1.6.6 as well.
- `delusion-engineer` 1.6: add `playbooks/shared/refactor.md` and `playbooks/software-engineering/ui-test.md`. Fourteen playbooks. A refactoring pull request preserves external behavior, locks characterization tests first, and must show lower-or-equal cyclomatic complexity, duplication, and function and file length. User interface tests ban arbitrary waits, require three consecutive passes, fail on unexpected runtime or network errors, check desktop and mobile viewports, and run an automated accessibility gate. `references/engineering-guardrails.md` adds mechanical checks for those rules. Add `references/env-template.md` as the canonical `env.md` template for `init` and `data-init`. `refactor.md` is shared by software engineering and data engineering, with shadow-run output parity and Data Contract preservation for pipeline refactors.

| Skill | Version |
|---|---|
| delusion-engineer | 1.6 |

Earlier skills keep the versions from v1.6.5. Agents are unchanged.

## v1.6.5 (2026-12-21)

- The package version in `apm.yml` is 1.6.5. Plugin manifests use 1.6.5 as well.
- `delusion-engineer` 1.5: add starter templates to `references/engineering-guardrails.md` for a fast pre-commit seatbelt, shared Cursor and Visual Studio Code settings, and GitHub Actions Continuous Integration with branch protection and `CODEOWNERS`.
- `auto-pr-merge` 1.1: require real Continuous Integration check categories, block auto-merge on high-risk paths, enforce Maker-Checker separation, and respect a pull request size cap.
- Add multi-agent plugin manifests that point at `.apm/skills/`. The existing Cursor marketplace files stay in place.

| Skill | Version |
|---|---|
| delusion-engineer | 1.5 |
| auto-pr-merge | 1.1 |

Earlier skills keep the versions from v1.6.4. Agents are unchanged.

## v1.6.4 (2026-12-21)

- The package version in `apm.yml` is 1.6.4.
- `delusion-engineer` 1.4: add `references/engineering-guardrails.md`. Init and data-init wire strict linter rules, complexity and length caps, and a mechanical guardrail script into pre-commit and continuous integration. Build uses the Execution Adapter, defaults to `delegate-coding-cursor` in Cursor or Grok Bot, and requires Test-Driven Development in mirrored test files. Verify fails on unwaived suppressions, orphaned or generic test files, or a unit test that does not import its production module.

| Skill | Version |
|---|---|
| delusion-engineer | 1.4 |

Earlier skills keep the versions from v1.6.3. Agents are unchanged.

## v1.4.0 (2026-12-20)

- The package version in `apm.yml` is 1.4.0. `.cursor-plugin/plugin.json` is 1.4.0 as well.
- `quant-mode` 1.3: a fail requires a cause analysis that compares winners and losers and explains the reason. `what-went-wrong` runs when a strategy test failed. `auto-end-to-end` no longer ends on a failed quick test. "No edge found" counts only with that explanation. New `reflect-and-improve` playbook. Twelve playbooks. The skill map was added to `references/playbook-index.md`.

| Skill | Version |
|---|---|
| quant-mode | 1.3 |

Earlier skills keep the versions from v1.3.1. Agents are unchanged.

## v1.3.1 (2026-12-13)

- The package version in `apm.yml` is 1.3.1. `.cursor-plugin/plugin.json` is 1.3.1 as well.
- Remove four retired quant skills: `quant-idea-pipeline`, `quant-autonomous-research`, `quant-scientific-validator` and `quant-research-pipeline`. Use `quant-mode` for quant research.
- `quant-mode` 1.2: `iterate` splits a technical failure from a business failure; `validate` adds a drawdown and tail-risk check and a no-manual-overrides rule; `quick-test` and `validate` point to `references/core-standards.md` and the `validate` steps instead of `quant-scientific-validator`.
- `write-clean-codes` 1.1: the description points to `quant-mode` instead of `quant-autonomous-research`.
- `momentum-strategy-architect` 1.1: the two mentions of the quant research pipeline point to `quant-mode`.

| Skill | Version |
|---|---|
| quant-mode | 1.2 |
| write-clean-codes | 1.1 |
| momentum-strategy-architect | 1.1 |
| quant-idea-pipeline | removed |
| quant-autonomous-research | removed |
| quant-scientific-validator | removed |
| quant-research-pipeline | removed |

Earlier skills keep the versions from v1.3.0. Agents are unchanged.

## v1.3.0 (2026-12-13)

- The package version in `apm.yml` is 1.3.0. `.cursor-plugin/plugin.json` is 1.3.0 as well.
- Add `quant-mode` 1.1. One skill with eleven playbooks: `init`, `paper-to-idea`, `chart-replay`, `quick-test`, `iterate`, `validate`, `self-review`, `spec`, `data-check`, `what-went-wrong`, and `auto-end-to-end`. A router in `SKILL.md` picks the playbook the request names. `references/core-standards.md` holds the shared rules, the Toolkit, the Rigour standard and the Code standard.

| Skill | Version |
|---|---|
| quant-mode | 1.1 |

Earlier skills keep the versions from v1.2.5. Agents are unchanged.

## v1.2.5 (2026-12-12)

- The package version in `apm.yml` is 1.2.5. `.cursor-plugin/plugin.json` is 1.2.5 as well.
- Add `ios-development` 1.0 and `ios-testing` 1.0. Swift and SwiftUI for features. Unit tests for decision logic. Appium drives critical screens from a capabilities file, and a person can finish a step on the open session.
- Known limits in this tag: the Robot variable-file example does not load the JSON capabilities sample; the human step does not pause the Robot flow; `ios-development` does not require `accessibilityIdentifier`; the sample config is a simulator `.app` only.

| Skill | Version |
|---|---|
| ios-development | 1.0 |
| ios-testing | 1.0 |

Earlier skills keep the versions from v1.2.4. Agents are unchanged.

## v1.2.4 (2026-12-11)

- The package version in `apm.yml` is 1.2.4. Tag `v1.2.3` already exists, so this release is the next one.
- Merge `quant-idea-pipeline` and `quant-autonomous-research` into `quant-research-pipeline` 1.0. The old names are 2.0 and point at the new pipeline.
- Add `quant-scientific-validator` 1.0 and `momentum-strategy-architect` 1.0.
- Add `code-refactor` 1.0. One extraction per branch, with callers updated and tests run before the commit.
- Add `auto-pr-merge` 1.0. `git` is 1.1 and treats that skill as the instruction to merge when its gates pass.
- Add `lifestyle-mode` 1.0.0 and its playbook skills at 1.0.0: `opportunity-scanner`, `gap-checker`, `feature-discoverer`, `value-recommender`, `review-authenticator`, `cost-normalizer`, `mvp-prd-writer`, `ui-prototyper`, `coding-handoff-packager`, `media-law-checker`, `ai-video-prompter`, `drama-storyboarder`.

| Skill | Version |
|---|---|
| git | 1.1 |
| auto-pr-merge | 1.0 |
| code-refactor | 1.0 |
| quant-research-pipeline | 1.0 |
| quant-scientific-validator | 1.0 |
| momentum-strategy-architect | 1.0 |
| quant-idea-pipeline | 2.0 |
| quant-autonomous-research | 2.0 |
| write-clean-codes | 1.0 |
| lifestyle-mode | 1.0.0 |

Earlier skills keep the versions from v1.2.2. Agents are unchanged.

## v1.2.3 (2026-11-29)

- Tag `v1.2.3` adds `write-clean-codes` 1.0 and `quant-autonomous-research` 1.0. The `apm.yml` line on that tag stayed 1.2.2. Later commits moved `quant-autonomous-research` to 2.0.

## v1.2.2 (2026-11-23)

- Add the delegate-coding-cursor skill at version 1.0. Update hand-off to version 1.2. The package version in `apm.yml` is 1.2.2.
- delegate-coding-cursor hands coding work to a Cursor coding agent. The user picks a cloud agent or Cursor in a local Docker container for each job. The coding agent follows a set engineering standard and opens a pull request.
- hand-off 1.2 fixes the example ledger table so it has 8 separator cells, with Type before Task ID.

| Skill | Version |
|---|---|
| git | 1.0 |
| hand-off | 1.2 |
| hand-back | 1.1 |
| delegate-coding-cursor | 1.0 |
| data-science-work-check | 1.0 |
| quant-idea-pipeline | 1.0 |
| deep-review | 1.0 |
| simple-english | 1.0 |
| work-ledger | 1.0 |
| aws-cloud | 1.0 |
| azure-cloud | 1.0 |
| cloud-security | 1.0 |
| docker | 1.0 |
| gcp-cloud | 1.0 |
| github-actions | 1.0 |
| kubernetes | 1.0 |
| nextjs-frontend | 1.0 |
| owasp | 1.0 |
| react-frontend | 1.0 |
| vanilla-frontend | 1.0 |
| vue-frontend | 1.0 |

Earlier skills are unchanged. Agents are unchanged.

## v1.2.1 (2026-11-22)

- Enhance hand-off, and hand-back skills at version 1.1. The package version in `apm.yml` is 1.2.1.

| Skill | Version |
|---|---|
| git | 1.0 |
| hand-off | 1.1 |
| hand-back | 1.1 |
| data-science-work-check | 1.0 |
| quant-idea-pipeline | 1.0 |
| deep-review | 1.0 |
| simple-english | 1.0 |
| work-ledger | 1.0 |
| aws-cloud | 1.0 |
| azure-cloud | 1.0 |
| cloud-security | 1.0 |
| docker | 1.0 |
| gcp-cloud | 1.0 |
| github-actions | 1.0 |
| kubernetes | 1.0 |
| nextjs-frontend | 1.0 |
| owasp | 1.0 |
| react-frontend | 1.0 |
| vanilla-frontend | 1.0 |
| vue-frontend | 1.0 |

Earlier skills are unchanged. Agents are unchanged.

## v1.2.0 (2026-11-21)

- Add the git, hand-off, and hand-back skills at version 1.0. The package version in `apm.yml` is 1.2.0.
- The git skill starts each feature on its own branch, checks work in on that branch, and finishes with a pull request or merge request. It does not check in to main.
- Hand-off gives an existing task to another agent and keeps the same task ID. Hand-back returns that task to the agent that sent it.

| Skill | Version |
|---|---|
| git | 1.0 |
| hand-off | 1.0 |
| hand-back | 1.0 |
| data-science-work-check | 1.0 |
| quant-idea-pipeline | 1.0 |
| deep-review | 1.0 |
| simple-english | 1.0 |
| work-ledger | 1.0 |
| aws-cloud | 1.0 |
| azure-cloud | 1.0 |
| cloud-security | 1.0 |
| docker | 1.0 |
| gcp-cloud | 1.0 |
| github-actions | 1.0 |
| kubernetes | 1.0 |
| nextjs-frontend | 1.0 |
| owasp | 1.0 |
| react-frontend | 1.0 |
| vanilla-frontend | 1.0 |
| vue-frontend | 1.0 |

Earlier skills are unchanged. Agents are unchanged.

## v1.1.0 (2026-11-21)

- Add twelve skills, sixteen agents, and the orchestrator instructions from the universal agents and skills pack. The package version in `apm.yml` is 1.1.0.
- Leave out the example skill template, local Claude settings, and the bt_engine-only GitHub release scripts.

| Skill | Version |
|---|---|
| data-science-work-check | 1.0 |
| quant-idea-pipeline | 1.0 |
| deep-review | 1.0 |
| simple-english | 1.0 |
| work-ledger | 1.0 |
| aws-cloud | 1.0 |
| azure-cloud | 1.0 |
| cloud-security | 1.0 |
| docker | 1.0 |
| gcp-cloud | 1.0 |
| github-actions | 1.0 |
| kubernetes | 1.0 |
| nextjs-frontend | 1.0 |
| owasp | 1.0 |
| react-frontend | 1.0 |
| vanilla-frontend | 1.0 |
| vue-frontend | 1.0 |

Agents are not versioned one by one. They live in `.apm/agents/`: git-agent, github-project-sync, lead-devops-engineer, lead-frontend-engineer, lead-infrastructure-engineer, lead-reviewer, lead-software-engineer, lead-tester, release-manager, security-reviewer, solution-architect, sprint-planner, sprint-retrospective, sprint-reviewer, sre-agent, story-card-creator.

## v1.0.0 (2026-11-21)

First versioned release of the shared skill package. The repository is tagged as a whole; each skill also carries its own version.

- Add a Cursor plugin manifest and a marketplace manifest. The plugin points at `.apm/skills/`, so the skill files stay in one place. No skill version changed.

| Skill | Version |
|---|---|
| data-science-work-check | 1.0 |
| quant-idea-pipeline | 1.0 |
| deep-review | 1.0 |
| simple-english | 1.0 |
| work-ledger | 1.0 |
