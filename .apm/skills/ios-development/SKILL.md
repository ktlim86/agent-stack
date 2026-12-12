---
name: ios-development
description: "Build and change an iOS app with Swift and SwiftUI. Use for features, screens, navigation, networking, and persistence. Keep UIKit only where SwiftUI cannot do the job. Follow ios-testing before the work is done."
---

# iOS development

Version: 1.0 (2026-12-12)

Use the language, deployment target, and folder layout the repository already has. Follow `write-clean-codes` for single-purpose types and for not copying logic. Follow `ios-testing` for the tests that must pass before a commit. Follow `git` for one feature per branch.

## Layout

- One app target and one unit-test target. Critical screens are driven with Appium, as `ios-testing` describes, not with a second XCUITest target.
- Group by feature (`Features/Profile/`), not by type (`Views/`, `Models/` dumped at the root).
- Shared types that two features use live in one shared module or folder. Do not copy them into each feature. A second copy is a `code-refactor` extraction, on its own branch.
- The view draws state. A model owns the state and the calls to services. A service talks to the network, the database, or the keychain. Views do not call `URLSession` directly.

## Swift

- Prefer structs and enums. Use a class when the type has a lifecycle or is a reference the UI must observe.
- No force unwrap (`!`) and no `try!` except in a test that is proving a fixture is valid.
- No magic numbers for layout limits, timeouts, or copy. Name them, or read them from configuration.
- Public functions take and return explicit types. `Any` and untyped dictionaries stop at the network boundary. Decode with `Codable`.
- `async`/`await` for new asynchronous work. Do not add a new completion-handler pyramid.
- UI updates run on the main actor. Mark UI-bound types `@MainActor`.
- Errors are typed enums the caller can handle. Do not swallow an error with an empty `catch`.

## SwiftUI

SwiftUI is the default UI.

- Keep a view small enough to read in one screen. Extract a child when it has its own state or is reused.
- Own source-of-truth state in one place. Pass data down. Send actions up. Do not duplicate the same `@State` in a parent and a child.
- Use `NavigationStack` and typed routes for new navigation. Do not build a parallel navigation system beside the one the app already uses.
- A preview shows the important states (loaded, empty, error). A preview is not a test.
- Support Dynamic Type and a labelled control for every icon-only button. VoiceOver should hear the same action a sighted user sees.

## UIKit

Use UIKit only for a system API that SwiftUI does not wrap, or to extend a screen the app already built in UIKit. Wrap that piece in one SwiftUI representable or one view controller. Do not rewrite a working UIKit screen into SwiftUI inside an unrelated change.

## Data and secrets

- Tokens and passwords go in the Keychain. They do not go in `UserDefaults`, source, or a committed plist.
- Decode server payloads at the boundary into app types. The view never reads raw JSON.
- Cancel work when the screen goes away. A view model task must not update state after the screen is gone.

## Before commit

- [ ] The change follows the app's existing folders and naming.
- [ ] New logic lives in one type with one job, and a second feature would call that type instead of copying it.
- [ ] Views do not perform networking or database work.
- [ ] No force unwraps, secrets, or hardcoded credentials.
- [ ] `ios-testing` is satisfied for the code that changed.

## Change log

- 1.0 (2026-12-12): First version. Swift and SwiftUI feature work, with UIKit only at the boundary.
