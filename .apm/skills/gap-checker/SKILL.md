---
name: gap-checker
description: Evaluates existing tools, habits, and workarounds against scored opportunities to detect good-enough traps, pinpoint real gaps, and define a clear wedge before deep review or building.
---

# Gap Checker

Version: 1.0.0

## Change log
- 1.0.0: Initial release.

Use this skill after `opportunity-scanner` (or on a candidate idea) to verify whether existing tools, built-in features, or everyday workarounds already solve enough of the job.

## When to Use
- Evaluating top candidates that pass `opportunity-scanner` Pass 3.
- Checking whether a proposed tool, workflow, or habit faces strong "good enough" alternatives or crowded competition.
- Before running `deep-review` or advancing an idea into `01-hustle`.

## Retrieval & Evidence Rules
1. **Use What Is Provided or Searchable**: Inspect any alternatives mentioned by the user or discovered via available search/app tools. Tag every claim about an alternative's features, pricing, limits, or user habits as `[MEASURED]` (verified from a source/tool), `[INFERRED]` (deduced from observed patterns), or `[GUESS]` (unverified assumption).
2. **Do Not Invent Competitor Facts**: Never guess pricing, features, or user adoption numbers as facts; mark unverified competitor details as `[GUESS]`.

## Execution Steps

1. **Map Existing Alternatives & Workarounds**:
   - List direct apps/tools, general-purpose software (spreadsheets, notes, calendars, chat), manual habits, and the "do nothing / live with it" option.
   - Note what each alternative already does well and where it creates friction.
2. **Run the "Good Enough" Trap Check**:
   - Test whether free, built-in, or habitual workarounds already solve 70–80%+ of the job—especially for low-friction or entertainment/boredom triggers where switching effort is low.
   - Flag high switching friction (e.g., asking users to abandon an entrenched habit or export/import data manually every time).
3. **Define the Wedge & Gap**:
   - State the exact unmet gap in 1–2 plain sentences, connecting it back to the candidate's target segment, JTBD, and `SCAMPER + Withered Tech` angle.
   - Clarify why the candidate is noticeably simpler, faster, more private, or better suited to the segment than existing options.
4. **Issue Gap Verdict & Handoff**:
   - Classify each candidate cleanly:
     - `OPEN GAP`: Clear unmet need or broken current option; weak or overly heavy alternatives.
     - `NARROW WEDGE`: Crowded space, but a specific segment, workflow step, or simplicity/privacy angle is underserved.
     - `GOOD-ENOUGH TRAP`: Existing tools or habits already cover enough of the job; high risk users won't switch or stick.
     - `NO REAL GAP`: Weak pain/trigger or no real advantage over current options.

## Output Format

| Candidate Ref | Existing Alternatives & Workarounds | What Falls Short / "Good Enough" Risk | Gap & Wedge (with SCAMPER / Withered Tech) | Evidence Tag | Gap Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `<P2/P3 ref>` | `<apps, sheets, built-ins, manual habits>` | `<friction, cost, setup, or "good enough" risk>` | `<exact unmet gap + how the simple/proven approach wins>` | `[MEASURED/INFERRED/GUESS]` | `OPEN GAP` / `NARROW WEDGE` / `GOOD-ENOUGH TRAP` / `NO REAL GAP` |

- **Advancing to `deep-review`**: <list `OPEN GAP` and `NARROW WEDGE` items + key `[GUESS]` checks to stress-test next>
- **Parked / Dropped**: <list `GOOD-ENOUGH TRAP` or `NO REAL GAP` items and why>

## Verification Gate
- Every candidate lists both existing alternatives/workarounds and a concrete reason why they do or do not suffice.
- "Good enough" workarounds (spreadsheets, built-in tools, manual habits) are explicitly evaluated rather than ignored.
- All claims about alternatives or market gaps carry `[MEASURED]`, `[INFERRED]`, or `[GUESS]` tags.