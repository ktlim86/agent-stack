# Playbook: spec

Lock the architecture and design specification before any production code is written. The specification is the source of truth for `build`.

## Before you start
Do not start this playbook until `init` has run for this workspace: `env.md` and `README.md` exist, runtimes and lockfiles are pinned, check commands are known, continuous integration (CI) is checked, and secrets hygiene is in place. If any is missing, stop, say so in one line, and run `playbooks/software-engineering/init.md` first. Then read `env.md` and `README.md` and continue. Load the matching stack reference from `references/stacks/`.

## When to use
The owner says "write the spec", "lock the design", "architecture first", or a build is about to start and no locked specification exists.

## Inputs
- The owner's goal from `README.md`.
- `env.md` and the current repository.
- Any existing product notes, prototype, or requirements document.

## Steps
1. **Write the specification.** Include, each in words that can be coded with no discretion:
   - Name, task ID, the problem in one paragraph, and the minimal viable product (MVP) scope. List what is out of scope.
   - Data model: entities, fields, invariants, and who may read or write each one.
   - Application programming interface (API) contracts: inputs, outputs, errors, and idempotency rules where a retry must not double-apply a change.
   - Failure modes: crashes, retries, bad input, timeouts, and concurrency.
   - Security boundaries: authentication, authorization, secrets, and untrusted input.
   - Measurable latency, throughput and reliability targets, each with the command or check that will measure it. If a target is not yet known, say so. Do not invent a number.
2. **Wire in product skills when they apply.** Use `mvp-prd-writer` when the idea still needs a lean requirements document. Use `ui-prototyper` when a clickable screen is needed before the full build. Use `coding-handoff-packager` when the validated requirements, prototype and build notes must be packed for a coding agent.
3. **Write the Feature Map.** Every locked specification writes a Product Requirements Document as `docs/prd/prd_XXXX.md`, splits it into story cards named `docs/stories/story_YYYY.md`, and compiles those cards into `feature-map.yaml`. A single-part slice still writes a one-story map. Follow `references/agile-templates.md`. `XXXX` and `YYYY` are never-reused 4-digit running numbers. Story points use Fibonacci `1, 2, 3, 5, 8`. Each story card records non-overlapping `owned_paths` and a `verify_cmd`. Leave `worktree` as `null` until build assigns a path. Treat the Feature Map as a Directed Acyclic Graph (DAG), a graph of dependencies with no loops, group independent story cards into parallel execution sprints, and record total story points per sprint and the critical path. Leave duration fields blank until a real run produces timestamps. Size every story card so its pull request stays at or under **800 changed production lines**, excluding tests, lockfiles, generated files, and docs. That cap is the `auto-pr-merge` 1.7 Green-lane default. If a feature would exceed it, split the feature into smaller story-point slices before build starts. Do not plan one oversized pull request and hope the Checker will waive it.
4. **Run `deep-review`** on the specification. Fix what is found.
5. **Lock it.** The specification is locked before any production code is written. A change is a new version, logged with the reason.
6. **Stop there.** Do not start `build` in this playbook unless the owner asked for the next step.

## Skills used
- `delusion-engineer` references: `core-standards.md`, `references/agile-templates.md`, and the matching stack file
- `work-ledger`
- `step-by-step`
- `mvp-prd-writer`, when a requirements document is still needed
- `ui-prototyper`, when a clickable prototype is needed
- `coding-handoff-packager`, when a coding handoff bundle is needed
- `deep-review`
- `simple-english` for the one-paragraph summary at the top

## Verification gate
- Every rule in the specification can be coded with no judgement call.
- MVP scope and out-of-scope items are both written down.
- Data model, API contracts, failure modes and security boundaries are present.
- Latency, throughput and reliability targets are measurable, or marked unknown with a reason.
- The locked specification has `prd_XXXX.md`, `story_YYYY.md` cards, and `feature-map.yaml` that follow `references/agile-templates.md`, with never-reused running numbers, Fibonacci story points, non-overlapping `owned_paths`, `verify_cmd`, parallel sprints, sprint story-point totals, and a critical path. A single-part slice still has a one-story Feature Map.
- Each planned pull request is sized at or under 800 changed production lines, excluding tests, lockfiles, generated files, and docs. A larger feature was split into smaller story-point slices.
- No invented number appears without a source, a date, and the command that will produce it.
- `deep-review` ran, and open issues are listed.

## Output
The specification file and a short "ready for build" note to the owner: the problem, the MVP slice, the locked targets, the `prd_XXXX.md`, `story_YYYY.md`, and `feature-map.yaml` paths, what was checked, and what the owner decides next.

## Legend

- **API:** application programming interface, the contract a program uses to talk to another program.
- **CI:** continuous integration, automated checks that run when code changes.
- **DAG:** Directed Acyclic Graph, a graph of dependencies with no loops.
- **MVP:** minimal viable product, the smallest slice that proves the goal.
- **PRD:** Product Requirements Document, the written specification of what the product or change must deliver and why.
