# Stack: mobile

Load this file when the work is a mobile app. Do not copy the skills named here. Load them and follow them.

## Skills to wire in

- `ios-development` when the project is iOS, or when the iOS target of a cross-platform app is in scope.
- `ios-testing` when iOS decision logic or critical screens need unit tests or Appium flows.
- When the project uses Android or a cross-platform toolkit, follow that project's own test and device commands from `env.md`. This repository does not ship a separate Android skill. Do not invent one.

## Checks this stack requires

- **Simulator or device user-interface flow verification.** Drive the critical screens. A screenshot alone is not verification.
- **Cold-start and frame-drop budgets.** Use the targets locked in the specification. Measure with a recorded command. If no budget is locked, say so. Do not invent a number.
- **Offline and network-drop handling.** Exercise a lost network and a restored network.
- **State persistence.** Kill and relaunch the app. Confirm the required state survived.
- **Memory and battery.** Check the changed flow for leaks or runaway work when the specification names those limits.
- **Secure local storage.** Secrets and personal details stay out of plain local storage, logs and the ledger.

## Legend

- **UI:** user interface, the screens a person uses.
