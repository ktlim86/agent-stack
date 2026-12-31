# Playbook: init

Set up a planning workspace. Every other playbook reads `env.md` and `README.md` instead of asking again.

## When to use
- The owner says "init", "set up a workspace", or names a new planning folder.
- Any other playbook starts and `env.md` or `README.md` is missing.

## Steps
1. **Check the folder structure.** Create the folder if needed. Do not commit personal data. The root should have:
   ```
   <root>/
     clients/    fact-finds, using a persona label, never a real identity in this public repo
     plans/      written plans
     reviews/    monthly and periodic reviews
     sources/    dated copies or notes of official pages checked
   ```
   Create only missing folders. Never overwrite or delete existing files.
2. **Write `env.md` if missing.** Record: currency (SGD unless the owner says otherwise), planning date, official-source check date, emergency-fund target in months, rebalance drift threshold if the client has set one, and whether a bank connector, spreadsheet, or typed list is the cash-flow source. Mark unknowns as `missing`.
3. **Write `README.md` if missing.** The owner's goal in the owner's words. Include the 1000x-faster, safer, and can-sleep bar as the search aim, not as a promised result.
4. **Protect privacy.** If this workspace is the public repository, store no real client data. Use `references/example-personas.md`.
5. **Point to the next step.** Usually `client-discovery`.

## Skills used
- `references/core-standards.md`
- `references/official-sources.md`
- `work-ledger`

## Verification gate
- The four folders exist.
- `env.md` and `README.md` exist.
- No real personal data was written.
- Nothing that existed before was overwritten.

## Output
A short setup note: path, folders created, defaults recorded, and the next playbook.
