# Stack: web

Load this file when the work is a browser user interface. Do not copy the skills named here. Load them and follow them.

## Skills to wire in

- `nextjs-frontend` when the project uses Next.js.
- `react-frontend` when the project uses React without Next.js.
- `vue-frontend` when the project uses Vue.
- `vanilla-frontend` when the project uses HTML, CSS and plain JavaScript.
- `ui-prototyper` when a clickable prototype is needed before the full build.

Read `env.md` for the framework. Load only the matching frontend skill, plus `ui-prototyper` when a prototype is in scope.

## Checks this stack requires

- **Real browser end-to-end user-flow checks.** Open the app and exercise the changed flow the way a user would: click, type, submit, navigate. A single screenshot is not verification.
- **Shared state.** Check every page and route that shares the state, data or components the change touched.
- **Error, empty and loading states.** Exercise those paths, not only the happy path.
- **Responsive layouts.** Check representative desktop and mobile viewports when layout or styling changed.
- **Accessibility.** Keyboard use, labels, contrast and focus order on the changed screens.
- **Load, bundle and rendering performance budgets.** Use the targets locked in the specification. Measure with a recorded command. If no budget is locked, say so. Do not invent a number.

## Legend

- **UI:** user interface, the screens a person uses.
