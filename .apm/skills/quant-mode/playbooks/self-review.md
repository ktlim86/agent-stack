# Playbook: self-review

Check your own work as hard as you would check someone else's, before it leaves you.

## Before you start
Do not start this playbook until `init` has run for this workspace: `env.md` and `README.md` exist, and the root has `spec/`, `research/`, `src/`, `tests/` and `backtests/`. If any is missing, stop, say so in one line, and run `playbooks/init.md` first. Then read `env.md` and `README.md` and continue.

## When to use
Before any result, report, code change or spec is handed off, approved or reported.

## Inputs
- The code or report, the data and date range, the ledger with every attempt (including failures), and the exact commands used.
- If any of these is missing, the result is **FAIL: missing input**.

## Steps
1. **Run `deep-review`.** Restate the claim, list assumptions, steelman the opposite, run the pre-mortem, test the what-ifs, check the evidence, find blind spots and biases, and rank the issues.
2. **Run `data-science-work-check`**, every item:
   - **Reproducibility.** Rerun from a clean start with only the stated code, data and commands. Every key number must match. Record seeds, library versions and data snapshot dates.
   - **Backtest errors.** Look-ahead bias, survivorship bias, timing, data gaps and adjustments, costs and slippage, position sizes within available cash, and the multiple-testing count.
   - **Formula and calculation checks.** Recompute every headline figure on its own. Read each formula line by line: inputs, units, annualization, compounding, signs, off-by-one errors. Hand-check a few trades from raw data to profit or loss.
   - **Devil's advocate.** What if the regime changes, costs double, the best result was luck, a data source fails, or the worst plausible case happens?
3. **Rank every issue** as fatal, major or minor, with the evidence or change that would resolve it.
4. **Fix what you can**, through the proper route (code changes via `delegate-coding-cursor`, following `references/core-standards.md` (Code standard)). List what you could not fix and say why.
5. **Rerun** the failed checks after each fix.
6. **Give the verdict.** Holds up, holds up with fixes, or does not hold up. A reviewer role, if there is one, runs the same checks on its own and never edits your work.

## Skills used
- `quant-mode` references: `core-standards.md`
- `work-ledger`
- `deep-review`
- `data-science-work-check`
- `delegate-coding-cursor` for fixes
- `write-clean-codes` for fixes
- `simple-english` for the summary

## Verification gate
- Every check above has a result, or a reason it could not run.
- No fatal issue is open.
- Each key number was reproduced from a clean start.
- You can point to the ledger entry for every step. Unlogged work counts as not done.
- Code met the Code standard (tests passed before the run).

## Output
A one-line verdict, then numbered issues by severity with evidence and a fix or test, what would change your mind, what is genuinely strong, and the legend. Do not stop at the first issue. Do not keep going once only minor points remain.
