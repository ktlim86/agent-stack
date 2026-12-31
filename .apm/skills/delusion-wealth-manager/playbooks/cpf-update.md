# Playbook: CPF update

Check whether the Central Provident Fund (CPF) figures the agent uses are still current. Figures in the reference files are a starting map. They are re-verified live before advice.

## When to use
- `market-scan` or `periodic-review` starts.
- The owner asks what CPF changed, or asks to refresh CPF figures.
- The date is on or after 1 January and the yearly changes have not been checked yet.

## Steps
1. Open the live pages in `references/official-sources.md`: CPF overview, interest rates, contribution and allocation rates, retirement sums, Basic Healthcare Sum, and the latest Budget or yearly-change announcement.
2. Compare each live figure with `references/cpf-knowledge.md` and `references/healthcare-protection.md`.
3. Record what changed, the old figure, the new figure, the source URL, and the as-of date. If a page cannot be read, leave the figure as a named lookup field. Do not invent a replacement.
4. Tell the owner what changed and how it affects optimisation: cash top-ups, CPF Investment Scheme, housing use and accrued interest, and retirement sums.
5. Do not give advice from a figure that was not re-verified live in this run.

## Skills used
- `work-ledger`, `simple-english`
- `references/cpf-knowledge.md`, `references/healthcare-protection.md`, `references/official-sources.md`

## Verification gate
- Each figure used later in the run was re-checked live, or marked as a lookup field.
- Every change has a source URL and an as-of date.
- The owner is told what changed and the optimisation points: top-ups, CPF Investment Scheme, housing, and retirement sums.

## Output
A change list: figure, old value, new value, source, as-of date, and what the client may want to review.
