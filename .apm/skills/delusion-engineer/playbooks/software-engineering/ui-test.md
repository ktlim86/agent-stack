# Playbook: ui-test

Prove the real user interface on the real artifact. A screenshot alone is not a result. This playbook covers Web, Mobile / iOS, and Desktop user interface (UI) testing.

## Before you start
Do not start this playbook until `init` has run and a build exists to check, unless the owner asked only to add or repair UI tests. If `init` is missing, run `playbooks/software-engineering/init.md` first. Read `references/core-standards.md`, `references/engineering-guardrails.md`, and the matching stack reference. Load `references/stacks/web.md` for a browser UI, `references/stacks/mobile.md` for a mobile UI, and `ios-testing` when the work is iOS. Run checks in the cloud sandbox unless the owner explicitly asked to use their local computer. Log every phase in `work-ledger`.

## When to use
The owner says "test the UI", "run the browser tests", "check the screens", or `verify` finds a UI change. Also run this playbook when `init` records that the repository has a UI and the UI test runner is not yet wired.

## Inputs
- The locked specification, the built artifact, and the screens or journeys the change touched.
- `env.md` UI test runner, UI test command, and repeat-run command.
- The matching stack reference.

## Platforms and runners
Pick the runner the repository already uses. Record it in `env.md`. Do not invent a second runner beside an existing one.

| Platform | Typical runners | Notes |
|---|---|---|
| Web | Playwright, Cypress | Drive a real browser against the real app. |
| Mobile / iOS | XCUITest, Maestro, Detox, or Appium with the XCUITest driver | Follow `ios-testing` for iOS decision logic and critical screens. Use the project's Android or cross-platform commands from `env.md` when those targets are in scope. |
| Desktop | The project's desktop UI runner recorded in `env.md` | Drive the real windowed app. Do not substitute a unit test for a windowed flow. |

## User-facing selectors only
Locate elements by accessible roles, labels, visible text, or explicit `data-testid` / accessibility identifiers. Ban brittle Cascading Style Sheets (CSS) layout classes, deep XML Path Language (XPath), and fragile Document Object Model (DOM) indexes.

## Hard anti-flakiness guardrails
Continuous integration (CI) and the guardrail script must fail when these break.

- Ban arbitrary `sleep()`, `time.sleep()`, `page.waitForTimeout()`, and `cy.wait(<ms>)` calls. Use deterministic auto-waiting, state or network assertions, or explicit readiness checks.
- Isolate test state and seed data per test run. Never depend on test execution order or shared mutable state.
- Capture failure artifacts automatically: traces, screenshots, console logs, network logs, and video on first retry.
- **Repeat-run stability gate:** any new or modified UI test must pass 3 consecutive times (`--repeat-each=3` in Playwright, or the equivalent flag recorded in `env.md`) before merge.

## Full UI verification matrix
Cover every row that the changed screens or journeys can reach. A row that cannot run is listed as not run, with the reason.

- **Critical user journeys (end-to-end):** happy path plus unhappy paths: form validation errors, server `5xx` errors, empty states, loading states, offline or timeout recovery, and double-click / idempotent submit.
- **Zero runtime errors gate:** automatically fail the UI test on any uncaught browser `console.error`, unhandled promise rejection, or unexpected `5xx` network response, and on an unexpected `4xx` unless the test explicitly expects that status.
- **Responsive layout and visual integrity:** test desktop and mobile viewports (for example `1280×800` and `390×844`). Assert zero horizontal overflow and no clipped or overlapping interactive controls. Include optional visual regression snapshots for key screens.
- **Automated accessibility gate:** run automated accessibility checks such as `axe-core` / `@axe-core/playwright`. Fail on Critical or Serious violations, including keyboard navigation, focus traps, missing accessible names, and contrast.

## Test-structure traceability parity
Name UI specs after the screen, route, or user journey, for example `tests/e2e/checkout.spec.ts`. Never use `test_0001.spec.ts` or another numbered, generic, or ticket-named file. Consolidate UI regression tests into the matching screen or journey spec. When the repository has a UI, wire UI tests into GitHub Actions CI as a required check.

## Steps
1. **Write the `step-by-step` plan before executing.** Show the big picture first: goal, definition of done, main parts, and limits. Then list the small numbered steps, each with one action, one observable check, and what it depends on. Record the plan in the work ledger.
2. **Confirm the runner and the CI wiring.** Read the UI test runner and commands from `env.md`. If the repository has a UI and the runner or the required CI check is missing, add them through the Execution Adapter, then record the commands. Follow `references/engineering-guardrails.md` for selector, sleep, and naming bans.
3. **Write or update the specs.** Put each spec in `tests/e2e/` or `tests/ui/` (or the project's existing UI test folder). Name the file after the screen, route, or user journey. Use user-facing selectors only. Cover the verification matrix for the changed journeys. Append a regression case to the matching spec. Do not create a numbered or generic spec file.
4. **Run the UI suite on the real artifact.** Exercise the changed flow the way a user would: click, type, submit, navigate. Check every page and route that shares the state, data, or components the change touched. Record each command, its date, and its real output.
5. **Run the repeat-run stability gate** on every new or modified UI test. Three consecutive passes are required.
6. **Run the zero runtime errors gate, the responsive layout checks, and the automated accessibility gate.** Record the viewports, the accessibility command, and the real output.
7. **Run the mechanical guardrail script.** Confirm it reports zero banned waits, zero numbered or generic UI spec names, and zero unwaived suppressions.
8. **Do not report done** if any required check failed or was skipped without the owner's say-so. If a check fails, run `playbooks/software-engineering/debug.md`.

Carry out the numbered steps in order. Mark a step done only when its check passes. If a step is wrong or missing, update the written steps before continuing.

## Skills used
- `delusion-engineer` references: `core-standards.md`, `engineering-guardrails.md`, and the matching stack file
- `work-ledger`
- `step-by-step`
- `ios-testing`, when the work is iOS
- `write-clean-codes`
- The stack skills named in the matching stack reference

## Verification gate
- The `step-by-step` big picture and numbered checkable step list were written before execution, and each step's check was recorded.
- UI specs use user-facing selectors only. No brittle CSS layout class, deep XPath, or fragile DOM index remains in a new or modified spec.
- No arbitrary `sleep()`, `time.sleep()`, `page.waitForTimeout()`, or `cy.wait(<ms>)` remains in a UI spec.
- Test state and seed data are isolated per run. Failure artifacts are captured automatically.
- Every new or modified UI test passed 3 consecutive times.
- Critical journeys cover the happy path and the unhappy paths named in the verification matrix, or a skipped path is listed with a reason.
- The zero runtime errors gate, the desktop and mobile viewport checks, and the automated accessibility gate ran, with commands and output recorded.
- UI specs are named after the screen, route, or user journey. Regression cases live in the matching spec. UI tests are a required CI check when the repository has a UI.
- The mechanical guardrail script passed.
- No invented number appears. Every figure has a source, a date, and the command that produced it.

## Output
A UI test report: the artifact and commit, the runner, each journey and its result, the repeat-run result, runtime-error, viewport, and accessibility results, the guardrail result, open issues, and the next playbook (`verify` if this run was part of full proof, `ship` if `verify` already passed, or `debug` if a check failed).

## Legend

- **CI:** continuous integration, automated checks that run when code changes.
- **CSS:** Cascading Style Sheets, the rules that style a page.
- **DOM:** Document Object Model, the tree of elements a browser or UI toolkit exposes.
- **UI:** user interface, the screens a person uses.
- **XPath:** XML Path Language, a path query over a document tree.
- **XCUITest:** Apple's user-interface testing framework for iOS.
