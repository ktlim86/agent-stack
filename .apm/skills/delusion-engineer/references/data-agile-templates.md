# Data Agile templates

Use these templates when `playbooks/data-day1.md` writes the Data Product Requirements Document (Data PRD), the story cards, and the Feature Map. Copy the blank template, then fill it from the real profiled dataset and data contract. Every filled-in block below is **example data**. It is not a real project, a real person, or a measured result.

## Naming and folders

- Data PRD files use `prd_XXXX.md`, for example `prd_0001.md`.
- Story card files use `story_YYYY.md`, for example `story_0001.md` and `story_0002.md`.
- `XXXX` and `YYYY` are monotonically increasing 4-digit running numbers. Never reuse a number, even if a file is dropped.
- Suggested layout:

```text
docs/prd/prd_XXXX.md
docs/stories/story_YYYY.md
feature-map.yaml
```

`feature-map.json` is allowed when the workspace already uses JavaScript Object Notation (JSON). Prefer YAML (a human-readable settings format) unless the project already chose JSON.

## 1. Data Product Requirements Document (`prd_XXXX.md`)

### Blank template

```markdown
---
prd_id: prd_XXXX
title: <short title>
status: draft
owner_role: Software Engineer
data_steward_role: Data Steward
data_steward_contact: <role mailbox or owner-supplied contact; do not invent a person>
data_classification: <Public | Internal | Confidential | Restricted>
contract_ref: <path to the machine-readable data contract>
created: YYYY-MM-DD
updated: YYYY-MM-DD
---

# <title>

## Business goal
<what the data product must deliver and why>

## Downstream consumers
- <consumer role or system>

## Source datasets
- <dataset name, path or table, and access method from env.md>

## Data contract and quality summary
- Contract path and version:
- Key fields, types, and uniqueness:
- Quality checks and fail-point actions (`hard-fail` or `quarantine`):

## Service Level Agreement (SLA) targets
- Freshness:
- Runtime:
- Quality thresholds:
- Triage and resolution:

## Definition of done
- <observable checks that must pass before certification>

## Out of scope
- <what this Data PRD will not deliver>

## Linked story cards
- story_0001
- story_0002
```

### Filled-in example (example data only)

```markdown
---
prd_id: prd_0001
title: Certified daily orders asset
status: draft
owner_role: Software Engineer
data_steward_role: Data Steward
data_steward_contact: data-steward@examplecorp.invalid
data_classification: Internal
contract_ref: contracts/orders.yaml
created: 2026-12-21
updated: 2026-12-21
---

# Certified daily orders asset

## Business goal
Give finance a trusted daily orders table for reconciliation. Example data only.

## Downstream consumers
- Finance reconciliation job
- Operations dashboard

## Source datasets
- `raw.orders` from the warehouse path recorded in `env.md`

## Data contract and quality summary
- Contract path and version: `contracts/orders.yaml`, version `0.1.0`
- Key fields, types, and uniqueness: `order_id` string, unique; `order_ts` timestamp
- Quality checks and fail-point actions: null `order_id` is `hard-fail`; late rows are `quarantine`

## Service Level Agreement (SLA) targets
- Freshness: 4 hours
- Runtime: 4 hours
- Quality thresholds: 99% completeness
- Triage and resolution: within the SLA recorded on the contract

## Definition of done
- Source-to-target reconciliation passes
- Story cards `story_0001` and `story_0002` pass `verify_cmd`
- Maker-Checker gate passes and the asset can be tagged `certified`

## Out of scope
- A user interface or governance dashboard. Those use the spec, build, verify, and ship playbooks.

## Linked story cards
- story_0001
- story_0002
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
wave: <wave number>
contract_ref: <path to the machine-readable data contract>
---

# <title>

## Consumer or business value
As a <consumer role>, I need <capability>, so that <outcome>.

## Acceptance criteria
### Happy cases
- [ ] <expected success path>

### Unhappy cases
- [ ] <invalid or missing input is rejected or quarantined>

### Safeguarding fail points
- [ ] <hard-fail or quarantine behaviour, with no silent drop>

## Outputs and owned paths
- outputs: <tables, schemas, or files this story produces>
- owned_paths: <non-overlapping files, tables, or schemas>

## Verify command
`verify_cmd`: <exact test and contract-check command>

## Completion duration tracking
- started_at: <real timestamp, or blank until the run starts>
- completed_at: <real timestamp, or blank until the run finishes>
- actual_duration: <minutes or seconds from real timestamps; never invent>
- actual_vs_estimated: <notes after the run>
```

### Filled-in example (example data only)

```markdown
---
story_id: story_0001
prd_ref: prd_0001
title: Load and type daily orders
status: draft
story_points: 3
depends_on: []
wave: 0
contract_ref: contracts/orders.yaml
---

# Load and type daily orders

## Consumer or business value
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
`verify_cmd`: `python -m pipelines.day1 --config config/day1.yaml --feature story_0001`

## Completion duration tracking
- started_at: 2026-12-21T09:00:00Z
- completed_at: 2026-12-21T09:18:00Z
- actual_duration: 18 minutes
- actual_vs_estimated: Example data only. Estimated 3 story points; measured 18 minutes.
```

A second example card, `story_0002`, would depend on `story_0001`, use wave `1`, and own a different path such as `mart.orders_daily`.

## 3. Feature Map and Dependency Graph (`feature-map.yaml`)

### Blank template

```yaml
prd_ref: prd_XXXX
config_ref: <path to the Day 1 configuration file>
stories:
  story_YYYY:
    story_file: docs/stories/story_YYYY.md
    story_points: 0
    depends_on: []
    wave: 0
    owned_paths: []
    contract_ref: <path to the machine-readable data contract>
    verify_cmd: <exact test and contract-check command>
    started_at: null
    completed_at: null
    actual_duration: null
waves:
  - wave: 0
    stories: []
    total_story_points: 0
critical_path:
  stories: []
  total_story_points: 0
```

### Filled-in example (example data only)

```yaml
prd_ref: prd_0001
config_ref: config/day1.yaml
stories:
  story_0001:
    story_file: docs/stories/story_0001.md
    story_points: 3
    depends_on: []
    wave: 0
    owned_paths:
      - sql/load_orders.sql
      - staging.orders
    contract_ref: contracts/orders.yaml
    verify_cmd: python -m pipelines.day1 --config config/day1.yaml --feature story_0001
    started_at: "2026-12-21T09:00:00Z"
    completed_at: "2026-12-21T09:18:00Z"
    actual_duration: 18m
  story_0002:
    story_file: docs/stories/story_0002.md
    story_points: 5
    depends_on:
      - story_0001
    wave: 1
    owned_paths:
      - sql/build_orders_daily.sql
      - mart.orders_daily
    contract_ref: contracts/orders.yaml
    verify_cmd: python -m pipelines.day1 --config config/day1.yaml --feature story_0002
    started_at: "2026-12-21T09:20:00Z"
    completed_at: "2026-12-21T09:47:00Z"
    actual_duration: 27m
waves:
  - wave: 0
    stories:
      - story_0001
    total_story_points: 3
  - wave: 1
    stories:
      - story_0002
    total_story_points: 5
critical_path:
  stories:
    - story_0001
    - story_0002
  total_story_points: 8
```

### Story points versus actual completion duration (example data only)

| Story or wave | Story points | started_at | completed_at | actual_duration |
|---|---|---|---|---|
| story_0001 | 3 | 2026-12-21T09:00:00Z | 2026-12-21T09:18:00Z | 18 minutes |
| story_0002 | 5 | 2026-12-21T09:20:00Z | 2026-12-21T09:47:00Z | 27 minutes |
| wave 0 | 3 | 2026-12-21T09:00:00Z | 2026-12-21T09:18:00Z | 18 minutes |
| wave 1 | 5 | 2026-12-21T09:20:00Z | 2026-12-21T09:47:00Z | 27 minutes |

These timestamps and durations are example data. A real Day 1 run must copy them from command or run output and must not invent them.

## Legend

- **DAG:** Directed Acyclic Graph, a graph of dependencies with no loops.
- **JSON:** JavaScript Object Notation, a machine-readable text format.
- **PRD:** Product Requirements Document. A Data PRD is the written specification of what the data product must deliver and why.
- **SLA:** Service Level Agreement, the promised time to keep data fresh and to triage and resolve a failure.
- **YAML:** a human-readable text format for configuration files.
