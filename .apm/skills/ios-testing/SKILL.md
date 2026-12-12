---
name: ios-testing
description: "Test an iOS app before it is called done. Unit-test decision logic in-process. Drive critical screens with Appium from a config file, and let a person take the session when a step needs a human. Require the unit tests and the Appium flow to pass."
---

# iOS testing

Version: 1.0 (2026-12-12)

A change to app logic is not done until the tests for that logic pass. Follow the test style already in the repository. Use Swift Testing (`import Testing`, `@Test`, `#expect`) when that is what the test target uses. Use XCTest when that is what the test target uses. Do not mix the two styles in one file, and do not rewrite the existing suite into the other style as part of a feature.

## What must have a test

- A new or changed function that decides a value: formatting, parsing, validation, mapping, or a state transition.
- The empty, error, and one-item cases, not only the happy path.
- A bug fix gets a test that fails on the old behavior and passes on the fix.

Views that only display a model's state do not each need a logic test. Test the model. Drive a screen with Appium only for a flow the user can lose data in or cannot finish: sign-in, the primary purchase or submit path, and a navigation path the product names as critical.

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

## UI tests with Appium

Appium is the UI runner. The server and the XCUITest driver are free. A Mac with Xcode is required. A rented device farm is optional and is not part of this skill.

Put the device and the app in a config file, not in the test steps. One capabilities file per environment:

```json
{
  "platformName": "iOS",
  "appium:automationName": "XCUITest",
  "appium:deviceName": "iPhone 16",
  "appium:platformVersion": "18.0",
  "appium:app": "/absolute/path/to/App.app",
  "appium:noReset": false
}
```

Use the simulator or iPhone the project already names. Point `appium:app` at a build that uses stub data. Do not point a flow at production servers.

Write the steps so a person can read them. Robot Framework is the default file shape:

```robot
*** Settings ***
Library    AppiumLibrary

*** Test Cases ***
Sign In Reaches Home
    Open Application    http://127.0.0.1:4723    &{CAPS}
    Wait Until Page Contains Element    accessibility_id=signIn    timeout=15s
    Input Text    accessibility_id=email    ada@example.com
    Click Element    accessibility_id=continue
    Page Should Contain Element    accessibility_id=home
    Close Application
```

`&{CAPS}` comes from the config file. Find controls by accessibility identifier. Do not query by a sentence that will change with copy. Keep the count small. A flow that repeats a unit test is the unit test. Reset signed-in state so the next case does not inherit it.

### When a person has to step in

Use this for Face ID, an SMS code, a permission prompt, or a screen the flow did not predict. Do not invent a tap for it.

1. Start the Appium server and run the flow up to the human step.
2. Leave that session open. Do not start a second session. A new XCUITest session resets the app.
3. Attach Appium Inspector to the running session id (Attach to Session).
4. The person finishes that step on the simulator or device.
5. The flow continues from the next command. The following command waits for the screen the person was supposed to reach, and fails if it never appears.

Record in the flow, in one line, which step is human and what screen must appear afterward.

## Run them

```bash
xcodebuild test -scheme <App> -destination 'platform=iOS Simulator,name=<Simulator>' -only-testing:<AppTests>
```

Run that unit-test command on every change. Use the scheme and simulator the project already documents.

Start Appium, then run the Robot file when the change touches a critical flow or an Appium case:

```bash
appium
robot --variablefile capabilities.json tests/appium
```

A failing unit test or a failing Appium case is fixed before the commit. Do not skip either with a comment.

On a continuous-integration Mac, pin the same simulator runtime. Do not leave the destination as "generic iOS device". A flow with a human step does not run unattended. Mark that case so CI skips it, and run it when a person is at the machine.

## Before commit

- [ ] New decision logic has a unit test, including an edge case.
- [ ] Unit tests use the framework the target already uses.
- [ ] Network and device prompts are stubbed in unit tests.
- [ ] The capabilities file names the app, the device, and the platform. The steps do not hardcode those.
- [ ] Controls are found by accessibility identifier.
- [ ] A human step names the screen that must appear after the person finishes.
- [ ] The unit-test command passed.
- [ ] The Appium flow passed, or the pull request says it needs a person and CI skips that case.
- [ ] A new critical flow has one Appium case, or the pull request says why it does not.

## Change log

- 1.0 (2026-12-12): First version. Unit tests for decisions. Appium, from a capabilities file, drives critical screens and can hand the open session to a person.
