---
name: ui-prototyper
description: Builds a clickable, interactive UI prototype (without a full backend codebase) so the user can walk through and experience the product's end state and refine the PRD before any full build begins.
---

# UI Prototyper

Version: 1.0.0

## Change log
- 1.0.0: Initial release.

Use this skill for any UI-based product in `01-hustle` **before** building the full codebase. The goal is to let the user click through and experience the end state of the product first.

## Core Rules
1. **No Full Codebase Yet**: Do NOT build backend services, databases, or production infrastructure. Use mock/static data + **`localStorage` persistence** (with a **Reset Demo Data** button) so the UI is immediately clickable and user actions survive page refreshes.
2. **Interactive & Clickable**: Deliver a working clickable prototype (e.g., standalone HTML/CSS/JS or interactive preview) covering the core user flows from `mvp-prd-writer`.
3. **Walkthrough & Iterate**:
   - Guide the user through each screen/flow so they can test and click through it.
   - Collect feedback, update the UI prototype, and sync any changes back into the PRD (`mvp-prd-writer`) until the user explicitly validates the UI and PRD.
