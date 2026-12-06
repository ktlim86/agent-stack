---
name: coding-handoff-packager
description: Packages the validated PRD, MVP roadmap, clickable UI prototype, and exact build specifications into a self-contained .zip handoff bundle with HANDOFF.md and SHA-256 verification in README.md.
---

# Coding Handoff Packager

Version: 1.0.0

## Change log
- 1.0.0: Initial release.

Use this skill **only after** the user has validated the UI prototype (`ui-prototyper`) and signed off on the PRD (`mvp-prd-writer`).

## Core Rule
The handoff `.zip` package must be completely self-contained so the assigned coding agent can read the UI, read the spec, and build the full codebase **exactly** to match—without guessing or inventing requirements.

## Required Zip Structure (`<project-name>-handoff.zip`)
```text
<project-name>-handoff/
├── HANDOFF.md                 # Agent instructions: what this handoff means, how to interpret the structure, and build rules
├── README.md                  # Human/integrity manifest: project overview + SHA-256 checksum of HANDOFF.md
├── docs/
│   ├── PRD.md                 # Finalized Product Requirements Document & acceptance criteria
│   └── ROADMAP.md             # Phased MVP Roadmap (Phase 0, Phase 1, Phase 2+ deferred)
├── prototype/
│   └── index.html             # Validated clickable UI prototype
└── specs/
    ├── data-models.md         # Exact schemas / data models
    └── api-contracts.md       # Endpoints / actions needed for Phase 1
```

## Execution Steps

1. **Assemble the Handoff Folder**:
   - Write `HANDOFF.md` explaining what this handoff means, how to interpret each folder, and the strict rule: *"Build the production codebase to match `prototype/index.html` and `docs/PRD.md` exactly. Do not add out-of-scope v2 features."*
   - Populate `docs/PRD.md`, `docs/ROADMAP.md`, `prototype/index.html`, `specs/data-models.md`, and `specs/api-contracts.md`.
2. **Generate SHA-256 & Write `README.md`**:
   - Compute the SHA-256 hash of `HANDOFF.md` and write it into `README.md` for integrity verification.
3. **Create `.zip` Archive**:
   - Compress the folder into `<project-name>-handoff.zip` and output the path + ready-to-use prompt for the coding agent.
