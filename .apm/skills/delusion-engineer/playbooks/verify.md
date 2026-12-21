# Playbook: verify

Prove the real artifact works. Untested code is not a result.

## Before you start
Do not start this playbook until `init` has run and a build exists to check. If `init` is missing, run `playbooks/init.md` first. Read `references/core-standards.md` and the matching stack reference. Run checks in the cloud sandbox unless the owner explicitly asked to use their local computer.

## When to use
The owner says "verify it", "run the full checks", "is it done", or `build` has finished a slice that must be proved before `optimize` or `ship`.

## Inputs
- The locked specification and the built artifact.
- `env.md` check commands.
- The matching stack reference.

## Steps
1. **Run the full check set on the real artifact.** Unit tests, integration tests, and end-to-end checks of the user or caller path. Record each command, its date, and its real output.
2. **Planted-bug check.** For critical logic or invariants (money, authentication, state transitions, data integrity), introduce a deliberate bug, confirm the covering test fails, then restore the code and confirm the test passes again. Re-run this check whenever covered code changes.
3. **Failure-mode and resilience testing.** Exercise crashes, retries, bad input, and concurrency. Record what happened. A check that was not run is listed as not run, with the reason.
4. **Security check.** Run `owasp` on the code path. Run `cloud-security` when cloud accounts, networks, secrets or deploy are in scope.
5. **Stack checks.** Follow the matching stack reference for browser flows, device flows, API contracts, or infrastructure plans.
6. **Run `deep-review`** on the evidence. Fix what you can through `debug` or `build`. List what you could not fix.
7. **Do not report done** if any required check failed or was skipped without the owner's say-so.

## Skills used
- `delusion-engineer` references: `core-standards.md` and the matching stack file
- `work-ledger`
- `write-clean-codes`
- `owasp`
- `cloud-security`, when cloud or deploy is in scope
- `deep-review`
- The stack skills named in the matching stack reference

## Verification gate
- Unit, integration and end-to-end checks passed on the real artifact, with commands and output recorded.
- Each critical invariant has a planted-bug check that failed when the bug was present and passed after restore.
- Failure-mode checks for crashes, retries, bad input and concurrency were run, or listed as not run with a reason.
- `owasp` ran. `cloud-security` ran when cloud or deploy was in scope.
- `deep-review` produced a verdict.
- No invented number appears. Every figure has a source, a date, and the command that produced it.

## Output
A verification report: the artifact and commit, each check and its result, planted-bug results, failure-mode results, security findings, the `deep-review` verdict, open issues, and the next playbook (`optimize` if targets or bottlenecks exist, otherwise `ship`, or `debug` if a check failed).

## Legend

- **OWASP:** a published list of common web security failures, used here through the `owasp` skill.
