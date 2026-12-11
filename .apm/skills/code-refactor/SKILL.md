---
name: code-refactor
description: >
  Reorganize a codebase for reuse under SOLID and DRY. Use when the same
  logic lives in more than one package, when a module has more than one job,
  or when shared code should move into a common package. One refactor per
  branch. Update every dependent and run tests before committing. Do not put
  the whole reorganization on one branch.
---

# Code refactor

Version: 1.0 (2026-12-11)

Move duplicated or misplaced code into one shared home, then update every caller. Follow `write-clean-codes` for how a module is shaped and how tests are written. Follow `git` for the branch and the pull request. This skill decides the size of the slice: one extraction, one branch.

## When to use

- The same helper exists in two packages, for example `packageA/utils.py` and `packageB/utils.py`.
- A module mixes unrelated jobs and callers would be clearer if those jobs lived apart.
- A new feature is about to copy a function that already exists.

Do not use this skill to add a feature, to restyle the whole repository, or to rename files that have no shared logic.

## Principles

Apply these to the extraction, not as a license to rewrite unrelated code:

- **Single responsibility:** the new module does one job. A shared `utils.py` that mixes dates, prices, and file paths is still two or three modules inside the common package.
- **Open/closed:** callers switch to the shared module. Do not rewrite their business rules in the same change.
- **Liskov substitution:** after the move, the same inputs still produce the same outputs. Behavior does not "improve" silently.
- **Interface segregation:** move only the functions the callers use. Do not drag unused helpers into the common package.
- **Dependency inversion:** callers depend on the common package, not on each other's copies.
- **Don't Repeat Yourself:** one copy of the logic remains. Delete the old copies in this same branch once the callers compile and the tests pass.

If the repository already has a shared package, put the code there. If it does not, create one package named `common`. Match the repository's layout and naming. Do not invent a second shared package beside an existing one.

## One refactor, one branch

Each extraction is its own branch, cut from `main`, with its own commits and its own pull request.

Example: `packageA/utils.py` and `packageB/utils.py` both format dates and both parse prices.

1. Branch `refactor/common-dates` moves only the date helpers into `common` and updates every caller of those date helpers.
2. After that pull request is merged, branch `refactor/common-prices` moves the price helpers.

Do not put the date move and the price move on the same branch. Do not save up several extractions and commit them together. A branch whose summary needs the word "and" between two extractions is two branches.

If the second extraction cannot compile until the first is merged, wait for the merge, then cut the next branch from the updated `main`. Do not stack the second extraction as extra commits on the first branch.

## Steps

1. **Map one duplication.** List the files, the functions that are the same, the functions that differ, and every caller. Search the repository for imports of the old modules. Write one sentence that names this extraction only.
2. **Cut a branch from `main`.** Follow `git`. Never commit on `main`. Name the branch for the extraction, such as `refactor/common-dates`.
3. **Add the shared module.** Move the shared functions into the common package. Keep names that say what the function does. Preserve behavior, including edge cases.
4. **Update every dependent in this branch.** Every file that imported the old module now imports the common module. A caller left on the old path means the extraction is not done.
5. **Delete the old copies in this branch.** Do this only after the callers point at the common module. Leave a function behind only when it is truly different, and say why in the pull request.
6. **Test before any commit.** Add or update unit tests for the moved functions, including the edge cases the old code handled. Run the tests for each package that used the old import, then the repository's relevant suite. Follow the zero-bypass rule in `write-clean-codes`: a failing test is fixed on this branch before a commit. Run the linter and formatter the repository already uses.
7. **Commit this branch only.** The message names the one extraction, for example "Move shared date helpers into common". Push the branch and open one pull request. The description lists the old paths, the new path, the callers updated, and the tests run.
8. **Stop.** The next extraction starts at step 1 on a new branch from `main`. Do not keep committing further reorganizations onto the open branch.

## Checklist before commit

- [ ] The branch contains one extraction.
- [ ] The new code lives in the existing shared package, or in a new `common` package when none exists.
- [ ] Unrelated helpers were not swept into the same module.
- [ ] Every former caller imports the new module.
- [ ] The old duplicate is gone, or the pull request explains the part that stayed.
- [ ] Behavior matches the old functions for the same inputs.
- [ ] Tests for the moved code and for the dependent packages passed.
- [ ] No commit was made before those tests passed.

## Change log

- 1.0 (2026-12-11): First version. One SOLID/DRY extraction per branch, with dependents updated and tests run before the commit.
