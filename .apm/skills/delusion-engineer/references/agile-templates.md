# Agile templates

Every `delusion-engineer` engineering build works from a Product Requirements Document (PRD), story cards, and a Feature Map. They apply to a web app, a mobile app, a backend service, infrastructure, or a data pipeline. A single-part slice still writes a one-story Feature Map. Copy the blank template, then fill it from the locked specification, the owner's goal, and `env.md`. Every filled-in block below is **example data**. It is not a real project, a real person, or a measured result.

Software engineering playbooks always use these templates. Data engineering playbooks use the same templates, and they fill the **Optional fields (data projects)** block. When the host uses Git worktrees, each story records `worktree` as `.gittrees/<name>`, where `<name>` is the story id or sprint id. When the host has no local Git, set `worktree` to `null` and use separate branches or sequential sprints.

## Naming and folders

- PRD files use `prd_XXXX.md`, for example `prd_0001.md`.
- Story card files use `story_YYYY.md`, for example `story_0001.md` and `story_0002.md`.
- `XXXX` and `YYYY` are monotonically increasing 4-digit running numbers. Never reuse a number, even if a file is dropped.
- Suggested layout:

```text
docs/prd/prd_XXXX.md
docs/stories/story_YYYY.md
feature-map.yaml
```

`feature-map.json` is allowed when the workspace already uses JavaScript Object Notation (JSON). Prefer YAML (a human-readable settings format) unless the project already chose JSON.

## 1. Product Requirements Document (`prd_XXXX.md`)

### Blank template

```markdown
---
prd_id: prd_XXXX
title: <short title>
status: draft
owner_role: Software Engineer
project_kind: <web | mobile | backend | infrastructure | data>
created: YYYY-MM-DD
updated: YYYY-MM-DD
---

# <title>

## Business goal
<what this product or change must deliver and why>

## Users and consumers
- <user role, caller, or downstream system>

## Scope
- <screens, services, jobs, infrastructure, or data assets in this PRD>

## Interfaces and contracts
- <application programming interface, user flow, infrastructure plan, or data contract this work must honour>

## Quality and reliability targets
- Latency, throughput, availability, or other measurable targets:
- The command or check that will measure each target:
- If a target is not yet known, say so. Do not invent a number.

## Definition of done
- <observable checks that must pass before this PRD is complete>

## Out of scope
- <what this PRD will not deliver>

## Linked story cards
- story_0001
- story_0002

## Optional fields (data projects)
Use this block only for a data pipeline, warehouse, lake, or certified data asset. Leave it out of a general software project.

- data_steward_role: Data Steward
- data_steward_contact: <role mailbox or owner-supplied contact; do not invent a person>
- data_classification: <Public | Internal | Confidential | Restricted>
- contract_ref: <path to the machine-readable data contract>
- sla:
  - Freshness:
  - Runtime:
  - Quality thresholds:
  - Triage and resolution:
```

### Filled-in example (example data only)

This example is a web and backend slice. It is example data only.

```markdown
---
prd_id: prd_0001
title: Order status page
status: draft
owner_role: Software Engineer
project_kind: web
created: 2026-12-21
updated: 2026-12-21
---

# Order status page

## Business goal
Let a signed-in customer see the latest status of one order. Example data only.

## Users and consumers
- Signed-in customer
- Support agent looking up the same order

## Scope
- Order status screen
- Read-only order status application programming interface

## Interfaces and contracts
- `GET /orders/{order_id}` returns status, last updated time, and a not-found error
- The screen shows loading, empty, and error states

## Quality and reliability targets
- Latency: unknown until measured on the real artifact
- The command that will measure it: the load check recorded in `env.md`

## Definition of done
- Story cards `story_0001` and `story_0002` pass `verify_cmd`
- The signed-in customer can open one order and see its status
- Lint, type-check, unit, and end-to-end checks pass

## Out of scope
- Changing an order
- Payments

## Linked story cards
- story_0001
- story_0002
```

### Filled-in example for a data project (example data only)

This example fills the optional data fields. It is example data only.

```markdown
---
prd_id: prd_0002
title: Certified daily orders asset
status: draft
owner_role: Software Engineer
project_kind: data
created: 2026-12-21
updated: 2026-12-21
---

# Certified daily orders asset

## Business goal
Give finance a trusted daily orders table for reconciliation. Example data only.

## Users and consumers
- Finance reconciliation job
- Operations dashboard

## Scope
- Daily orders staging table and certified daily mart

## Interfaces and contracts
- Machine-readable data contract at `contracts/orders.yaml`

## Quality and reliability targets
- Freshness, runtime, and completeness targets are recorded in the optional Service Level Agreement (SLA) block below

## Definition of done
- Source-to-target reconciliation passes
- Story cards pass `verify_cmd`
- Maker-Checker gate passes and the asset can be tagged `certified`

## Out of scope
- A user interface or governance dashboard

## Linked story cards
- story_0003
- story_0004

## Optional fields (data projects)
- data_steward_role: Data Steward
- data_steward_contact: data-steward@examplecorp.invalid
- data_classification: Internal
- contract_ref: contracts/orders.yaml
- sla:
  - Freshness: 4 hours
  - Runtime: 4 hours
  - Quality thresholds: 99% completeness
  - Triage and resolution: within the SLA recorded on the contract
```

## 2. Story card (`story_YYYY.md`)

### Blank template

```markdown
---
story_id: story_YYYY
prd_ref: prd_XXXX
title: <short title>
status: draft
story_points: <1 | 2 | 3 | 5 | 8>
depends_on: []
sprint: <sprint number>
---

# <title>

## User or business value
As a <user, caller, or consumer role>, I need <capability>, so that <outcome>.

## Acceptance criteria
### Happy cases
- [ ] <expected success path>

### Unhappy cases
- [ ] <invalid or missing input is rejected>

### Safeguarding fail points
- [ ] <failure stays visible, with no silent drop or partial write>

## Outputs and owned paths
- outputs: <screens, endpoints, jobs, tables, or files this story produces>
- owned_paths: <non-overlapping files, modules, tables, or schemas>

## Verify command
`verify_cmd`: <exact test, check, or contract-check command>

## Completion duration tracking
- started_at: <real timestamp, or blank until the run starts>
- completed_at: <real timestamp, or blank until the run finishes>
- actual_duration: <minutes or seconds from real timestamps; never invent>
- actual_vs_estimated: <notes after the run>

## Optional fields (data projects)
Use this block only for a data project. Leave it out of a general software project.

- contract_ref: <path to the machine-readable data contract>
```

Story points use the Fibonacci scale `1, 2, 3, 5, 8`. If a card is larger than 8, split it before building. `owned_paths` must not overlap another story card in the same sprint.

Each story card is also sized so its pull request stays at or under **800 changed production lines**, excluding tests, lockfiles, generated files, and docs. That is the `auto-pr-merge` 1.7 Green-lane default. If a feature would exceed the cap, split it into smaller story-point slices before build starts. One story card is one pull request. Do not bundle unrelated stories onto one oversized pull request.

### Filled-in example (example data only)

This example is a web and backend slice. It is example data only.

```markdown
---
story_id: story_0001
prd_ref: prd_0001
title: Read order status endpoint
status: draft
story_points: 3
depends_on: []
sprint: 0
---

# Read order status endpoint

## User or business value
As a signed-in customer, I need a read-only order status endpoint, so that the status page can load one order.

## Acceptance criteria
### Happy cases
- [ ] A signed-in customer can read the status of an order they own.

### Unhappy cases
- [ ] An unknown `order_id` returns a not-found error.

### Safeguarding fail points
- [ ] A caller without access cannot read another customer's order.

## Outputs and owned paths
- outputs: `GET /orders/{order_id}`
- owned_paths:
  - `src/orders/status_handler.ts`
  - `tests/orders/status_handler.test.ts`

## Verify command
`verify_cmd`: `npm test -- tests/orders/status_handler.test.ts`

## Completion duration tracking
- started_at: 2026-12-21T09:00:00Z
- completed_at: 2026-12-21T09:18:00Z
- actual_duration: 18 minutes
- actual_vs_estimated: Example data only. Estimated 3 story points; measured 18 minutes.
```

A second example card, `story_0002`, would depend on `story_0001`, use sprint `1`, and own a different path such as `src/orders/status_page.tsx`.

### Filled-in example for a data project (example data only)

```markdown
---
story_id: story_0003
prd_ref: prd_0002
title: Load and type daily orders
status: draft
story_points: 3
depends_on: []
sprint: 0
---

# Load and type daily orders

## User or business value
As a finance analyst, I need typed daily orders, so that reconciliation can join on `order_id`.

## Acceptance criteria
### Happy cases
- [ ] A valid source batch lands in `staging.orders` with contract types.

### Unhappy cases
- [ ] A row with a blank `order_id` is rejected by the contract check.

### Safeguarding fail points
- [ ] A null `order_id` triggers `hard-fail` and does not write a partial certified table.

## Outputs and owned paths
- outputs: `staging.orders`
- owned_paths:
  - `sql/load_orders.sql`
  - `staging.orders`

## Verify command
`verify_cmd`: `python -m pipelines.day1 --config config/day1.yaml --feature story_0003`

## Completion duration tracking
- started_at: 2026-12-21T09:00:00Z
- completed_at: 2026-12-21T09:18:00Z
- actual_duration: 18 minutes
- actual_vs_estimated: Example data only. Estimated 3 story points; measured 18 minutes.

## Optional fields (data projects)
- contract_ref: contracts/orders.yaml
```

## 3. Feature Map and Dependency Graph (`feature-map.yaml`)

Treat the map as a Directed Acyclic Graph (DAG), a graph of dependencies with no loops. Sprint 0 is every story card with no upstream dependencies. Each later sprint is every story card whose dependencies all finished in earlier sprints. Record total story points per sprint and the critical path (the longest dependency chain of story points). Slice the sprint so each story card can land as its own pull request at or under 800 changed production lines, excluding tests, lockfiles, generated files, and docs. Record `worktree` on each story: `.gittrees/<story_id>` or `.gittrees/<sprint_id>` while that worktree is in use, or `null` when the host has no local Git or the worktree has been removed after merge.

### Blank template

```yaml
prd_ref: prd_XXXX
config_ref: <path to the configuration file, if the project uses one>
stories:
  story_YYYY:
    story_file: docs/stories/story_YYYY.md
    story_points: 0
    depends_on: []
    sprint: 0
    owned_paths: []
    verify_cmd: <exact test, check, or contract-check command>
    worktree: null
    started_at: null
    completed_at: null
    actual_duration: null
    # Optional fields (data projects)
    # contract_ref: <path to the machine-readable data contract>
sprints:
  - sprint: 0
    stories: []
    total_story_points: 0
critical_path:
  stories: []
  total_story_points: 0
```

### Filled-in example (example data only)

This example is a web and backend slice. It is example data only.

```yaml
prd_ref: prd_0001
config_ref: env.md
stories:
  story_0001:
    story_file: docs/stories/story_0001.md
    story_points: 3
    depends_on: []
    sprint: 0
    owned_paths:
      - src/orders/status_handler.ts
      - tests/orders/status_handler.test.ts
    verify_cmd: npm test -- tests/orders/status_handler.test.ts
    worktree: .gittrees/story_0001
    started_at: "2026-12-21T09:00:00Z"
    completed_at: "2026-12-21T09:18:00Z"
    actual_duration: 18m
  story_0002:
    story_file: docs/stories/story_0002.md
    story_points: 5
    depends_on:
      - story_0001
    sprint: 1
    owned_paths:
      - src/orders/status_page.tsx
      - tests/orders/status_page.test.tsx
    verify_cmd: npm test -- tests/orders/status_page.test.tsx
    worktree: .gittrees/story_0002
    started_at: "2026-12-21T09:20:00Z"
    completed_at: "2026-12-21T09:47:00Z"
    actual_duration: 27m
sprints:
  - sprint: 0
    stories:
      - story_0001
    total_story_points: 3
  - sprint: 1
    stories:
      - story_0002
    total_story_points: 5
critical_path:
  stories:
    - story_0001
    - story_0002
  total_story_points: 8
```

### Filled-in example for a data project (example data only)

```yaml
prd_ref: prd_0002
config_ref: config/day1.yaml
stories:
  story_0003:
    story_file: docs/stories/story_0003.md
    story_points: 3
    depends_on: []
    sprint: 0
    owned_paths:
      - sql/load_orders.sql
      - staging.orders
    verify_cmd: python -m pipelines.day1 --config config/day1.yaml --feature story_0003
    worktree: .gittrees/story_0003
    started_at: "2026-12-21T09:00:00Z"
    completed_at: "2026-12-21T09:18:00Z"
    actual_duration: 18m
    contract_ref: contracts/orders.yaml
  story_0004:
    story_file: docs/stories/story_0004.md
    story_points: 5
    depends_on:
      - story_0003
    sprint: 1
    owned_paths:
      - sql/build_orders_daily.sql
      - mart.orders_daily
    verify_cmd: python -m pipelines.day1 --config config/day1.yaml --feature story_0004
    worktree: .gittrees/story_0004
    started_at: "2026-12-21T09:20:00Z"
    completed_at: "2026-12-21T09:47:00Z"
    actual_duration: 27m
    contract_ref: contracts/orders.yaml
sprints:
  - sprint: 0
    stories:
      - story_0003
    total_story_points: 3
  - sprint: 1
    stories:
      - story_0004
    total_story_points: 5
critical_path:
  stories:
    - story_0003
    - story_0004
  total_story_points: 8
```

### Story points versus actual completion duration (example data only)

| Story or sprint | Story points | started_at | completed_at | actual_duration |
|---|---|---|---|---|
| story_0001 | 3 | 2026-12-21T09:00:00Z | 2026-12-21T09:18:00Z | 18 minutes |
| story_0002 | 5 | 2026-12-21T09:20:00Z | 2026-12-21T09:47:00Z | 27 minutes |
| sprint 0 | 3 | 2026-12-21T09:00:00Z | 2026-12-21T09:18:00Z | 18 minutes |
| sprint 1 | 5 | 2026-12-21T09:20:00Z | 2026-12-21T09:47:00Z | 27 minutes |

These timestamps and durations are example data. A real run must copy them from command or run output and must not invent them. Record `started_at`, `completed_at`, and `actual_duration` for each story card and sprint.

## Legend

- **DAG:** Directed Acyclic Graph, a graph of dependencies with no loops.
- **JSON:** JavaScript Object Notation, a machine-readable text format.
- **PRD:** Product Requirements Document, the written specification of what the product or change must deliver and why.
- **SLA:** Service Level Agreement, the promised time to keep a service or dataset within its targets and to triage and resolve a failure. Used in the optional data-project fields.
- **YAML:** a human-readable text format for configuration files.
