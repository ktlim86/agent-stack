# Playbook: init

Set up the client's planning workspace and the Google Sheet that holds the plan. Every other playbook reads `env.md`, `README.md`, and the sheet instead of asking again.

## When to use
- The owner says "init", "set up a workspace", or names a new planning folder.
- Any other playbook starts and `env.md` or `README.md` is missing.

## Steps
1. **Local workspace.** Create the folder if needed. Do not commit personal data. The root should have `clients/`, `plans/`, `reviews/`, and `sources/`. Create only missing folders. Never overwrite or delete existing files.
2. **Drive workspace.** Use the Google Drive connector and the Google Sheets connector. If either is not connected, say so and stop this step. Do not pretend the sheet exists.
   - Create `Finance/<USER>/overall_finance` only where a folder is missing. `<USER>` is the client's folder name. In this repository, write the placeholder `<USER>`, never a real name.
   - Find or create the Google Sheet `overall_finance` in that folder. If it already exists, reuse it.
   - Follow `references/overall-finance-sheet.md` for the four tabs and column headers: Financial Health, Wealth Protection, Wealth Growth, and Goals.
   - Idempotent: never overwrite existing data. Write headers only when row 1 is empty.
3. **Write `env.md` if missing.** Record currency, planning date, official-source check date, emergency-fund target, rebalance threshold if set, the cash-flow source, and the Drive path `Finance/<USER>/overall_finance`. Mark unknowns as `missing`.
4. **Write `README.md` if missing.** The owner's goal in the owner's words.
5. **Protect privacy.** This public repository stores no real client data and no real client name.
6. **Point to the next step.** Usually `client-discovery`.

## Skills used
- `references/core-standards.md`
- `references/overall-finance-sheet.md`
- `references/official-sources.md`
- `work-ledger`
- Google Drive connector and Google Sheets connector

## Verification gate
- The four local folders exist.
- `env.md` and `README.md` exist.
- If the connectors were available, the Drive folders and the `overall_finance` sheet exist, the four tabs have the specified headers, and no existing data row was overwritten.
- If a connector was not connected, the report says so and the Drive step stopped.
- No real personal data was written into this repository.

## Output
A short setup note: local path, Drive path, whether the sheet was created or reused, connector status, and the next playbook.
