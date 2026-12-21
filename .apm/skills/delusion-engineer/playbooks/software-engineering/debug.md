# Playbook: debug

Find the root cause. Do not guess, and do not apply a band-aid.

## Before you start
Do not start this playbook until `init` has run for this workspace. If `env.md` or `README.md` is missing, run `playbooks/software-engineering/init.md` first. Read `references/core-standards.md`. Reproduce in the cloud sandbox unless the owner explicitly asked to use their local computer.

## When to use
Something failed or behaved unexpectedly: a test failed, a build broke, a check disagreed with the specification, a deploy check failed, or a result looks wrong.

## Inputs
- The symptom: what was expected, what happened, and the command that shows it.
- The specification, the current commit, logs with secrets removed, and the ledger.

## Steps
1. **Reproduce first.** Run the failing command until the failure happens again, or report that it did not reproduce and what you tried. Do not change code before a reproduction exists, unless the owner asked only for a diagnosis of a one-off log.
2. **State the symptom exactly.** Expected result, actual result, and the size of the gap. Include the source of each figure.
3. **Isolate the root cause.** List possible causes. Test each with the smallest check that could rule it out. Ask "why" until the answer is something you can fix once. If you infer a cause from a pattern, label it **Inference (not verified in source)** and state what you observed. Do not guess.
4. **Write a failing regression test** that shows the bug. Confirm it fails on the current code.
5. **Fix through `delegate-coding-cursor`.** Follow `hand-off` and `hand-back` with the same task ID. The fix follows `write-clean-codes`. Do not patch the one case that looks bad while leaving the cause in place.
6. **Verify the fix.** The regression test passes. The original failing command passes. Related checks still pass.
7. **Check blast radius.** Name the callers, data paths and environments the change can affect. Re-run the checks that cover them. If a critical invariant changed, re-run the planted-bug check from `verify`.
8. **Run `deep-review`** on the diagnosis and the fix.

## Skills used
- `delusion-engineer` references: `core-standards.md`
- `work-ledger`
- `step-by-step`
- `hand-off` and `hand-back`
- `delegate-coding-cursor`
- `write-clean-codes`
- `deep-review`

## Verification gate
- The failure was reproduced, or the report says it did not reproduce and what was tried.
- The root cause is one sentence that names a fixable thing, with evidence. Unverified inference is labelled as such.
- A regression test failed before the fix and passed after the fix.
- The original symptom is gone, and blast-radius checks passed or are listed with results.
- Code met the Code standard.
- `deep-review` ran.

## Output
A debug report: the symptom, the reproduction command, the root cause and evidence, the regression test, the fix, blast-radius results, and the next playbook (`verify`, or `build` if more work remains).
