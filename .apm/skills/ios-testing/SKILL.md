---
name: ios-testing
description: "Test an iOS app before it is called done. Use for unit tests of models and parsers, stubs in place of the network, and a small set of UI tests for critical flows. Run the project's test command and require it to pass."
---

# iOS testing

Version: 1.0 (2026-12-12)

A change to app logic is not done until the tests for that logic pass. Follow the test style already in the repository. Use Swift Testing (`import Testing`, `@Test`, `#expect`) when that is what the test target uses. Use XCTest when that is what the test target uses. Do not mix the two styles in one file, and do not rewrite the existing suite into the other style as part of a feature.

## What must have a test

- A new or changed function that decides a value: formatting, parsing, validation, mapping, or a state transition.
- The empty, error, and one-item cases, not only the happy path.
- A bug fix gets a test that fails on the old behavior and passes on the fix.

Views that only display a model's state do not each need a logic test. Test the model. Add a UI test only for a flow the user can lose data in or cannot finish: sign-in, the primary purchase or submit path, and a navigation path the product names as critical.

## Unit tests

- A unit test does not open the network, the camera, or a push prompt. Pass a stub that conforms to the same protocol the production type uses.
- One test checks one behavior. Name it for the situation and the expected result.
- Build the input in the test. Do not depend on a simulator setting or on today's date unless the test injects the clock.
- Assert the output the caller sees. Do not assert private call order unless the order is the behavior.

```swift
@Test("Blank email is rejected")
func blankEmailIsRejected() {
    let result = EmailValidator().validate("  ")
    #expect(result == .invalid)
}
```

The XCTest form of the same check uses `XCTestCase` and `XCTAssertEqual`.

## UI tests

- Launch the app with a launch argument or a test configuration that selects stub data. Do not point a UI test at production servers.
- Find controls by accessibility identifier. Do not query by a localized sentence that will change with copy.
- Keep the count small. A UI test that repeats a unit test is the unit test, not a second UI test.
- Reset the signed-in state in the test so the next test does not inherit it.

## Run them

Use the scheme and simulator destination the project already documents. When it does not name one, pick one installed iPhone simulator and write that destination into the pull request.

```bash
xcodebuild test -scheme <App> -destination 'platform=iOS Simulator,name=<Simulator>' -only-testing:<AppTests>
```

Run the unit-test target on every change. Run the UI-test target when the change touches a critical flow or UI-test code. A failing test is fixed before the commit. Do not skip the test action with a comment.

On a continuous-integration Mac, use the same scheme and a pinned simulator runtime. Do not leave the destination as "generic iOS device".

## Before commit

- [ ] New decision logic has a unit test, including an edge case.
- [ ] Tests use the framework the target already uses.
- [ ] Network and device prompts are stubbed in unit tests.
- [ ] The documented `xcodebuild test` command, or the project's equivalent, passed.
- [ ] A new critical flow has one UI test, or the pull request says why it does not.

## Change log

- 1.0 (2026-12-12): First version. Unit tests for decisions, stubs instead of the network, and a short list of UI tests.
