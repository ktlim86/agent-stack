# Stack: backend

Load this file when the work is a service, application programming interface (API), database or worker. Do not copy the skills named here. Load them and follow them.

## Skills to wire in

- `owasp` for the security review of the code path.
- `write-clean-codes` for architecture, linting and tests.

## Checks this stack requires

- **API schema and contract tests.** Inputs, outputs and error shapes match the locked specification.
- **Database migrations.** Apply and roll back on a non-production database. Record the commands and results.
- **Indexing and query-plan checks.** Eliminate N+1 queries (one extra query per row instead of one batched query). Record the query plan the database actually produced.
- **Idempotency.** A retry must not double-apply a change that the specification says is safe to retry.
- **Concurrency and race conditions.** Run overlapping requests against the same records when the path can race.
- **Backpressure and timeouts.** Slow or overloaded dependencies fail in the way the specification names.
- **Load and latency benchmarks.** Use identical inputs, a recorded command, and before-and-after figures when a speedup is claimed.
- **Authentication and authorization checks.** A caller without the right role cannot read or write the protected path.

## Legend

- **API:** application programming interface, the contract a program uses to talk to another program.
- **N+1:** one query to load a list, then one extra query per row, instead of one batched query.
- **OWASP:** a published list of common web security failures, used here through the `owasp` skill.
