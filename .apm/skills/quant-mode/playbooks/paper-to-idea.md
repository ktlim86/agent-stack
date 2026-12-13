# Playbook: paper to idea

## Before you start
Do not start this playbook until `init` has run for this workspace: `env.md` and `README.md` exist, and the root has `spec/`, `research/`, `src/`, `tests/` and `backtests/`. If any is missing, stop, say so in one line, and run `playbooks/init.md` first. Then read `env.md` and `README.md` and continue.

## When to use
The owner gives you a quant paper, article or talk, or asks whether an idea from one can be tested.

## Inputs
- The paper (link or file) and the question: "is there a tradable idea here?"
- The data you have available (the research database or provider named in the task).

## Steps
1. **Read the paper once for the claim.** Write the claimed edge in one sentence: what pattern, in which assets, over which dates, and what the paper says it earns.
2. **Ask why there is an edge, and what we are capitalising on.** Answer both in plain words before anything else:
   - **What are we capitalising on?** Name the source. Common sources are:
     - A seasonal or calendar pattern, for example month-end flows or a recurring time-of-year effect.
     - A behavioural bias, for example FOMO (fear of missing out) chasing, panic selling, overreaction or slow reaction to news.
     - Forced or rule-driven trading, for example index rebalancing or funds that must sell.
     - A risk premium: being paid to hold a risk others avoid.
     - Slow spread of information, or data that is hard to get.
   - **Why does the edge exist?** Write who is on the other side of the trade, why they keep losing, and why the edge has not been traded away already. Name the limit that protects it: cost, risk, capacity, behaviour, or data that is hard to get.
   - If the paper gives no source or cause, say so. An edge with no known cause may still count, but say plainly that the cause is unknown and treat the result with more doubt.
3. **Check the paper itself.** Note the sample period, how many tries the authors made, whether costs were included, whether delisted stocks were included, and whether the result came from one lucky period. Note what looks too good.
4. **Check testability with your data.** For each field the rule needs, say whether you have it, from which source and for which dates. Check that it was known on its date (no look-ahead bias) and that delisted names are present. Missing fields: say what they are and whether a substitute is honest.
5. **Think before testing.** Write what you expect to see if the idea is true, what you expect if it is false, and the one result that would kill it.
6. **Write the hypothesis page** (see output). Propose pass levels with a reason each, but do not lock them yet. They are locked in the quick test.
7. **Decide.** Testable, or not testable here. Both are good results.

If this playbook writes code, for example to check which data fields exist, the code follows `references/core-standards.md` (Code standard).

## Skills used
- `quant-mode` references: `core-standards.md`
- `work-ledger`
- `delegate-coding-cursor` and `write-clean-codes`, if code is written
- `simple-english` for the summary line
- `data-check` playbook, if a needed dataset is new

## Verification gate
- The claim, what we are capitalising on, why the edge exists, and the kill result are each written down.
- Every data field the rule needs is marked available or missing, with a source.
- No number in the page lacks a source. Figures quoted from the paper say "per the paper" and give the page or table.
- Code met the Code standard (tests passed before the run).

## Output
A one-page hypothesis, in this order:
1. Claim (one sentence) and source reference
2. Edge: what we are capitalising on (for example a seasonal pattern or FOMO), who loses, and why the edge persists
3. Rule in words that could be coded with no discretion
4. Expected result if true, if false, and the kill result
5. Data needed, and what is available
6. Proposed pass levels and reasons (not yet locked)
7. Risks: overfitting, look-ahead, survivorship, capacity
8. Verdict: **testable** (next: quick test) or **not testable here, and why**
9. Legend of abbreviations
