# Project Style Inheritance

Use this reference whenever an existing Android project is available.

## Inspection Order

1. Build stack
   - Compose: search for `@Composable`, `MaterialTheme`, `Scaffold`, `NavHost`, `remember`.
   - XML: search for `res/layout`, `res/values`, `styles.xml`, `themes.xml`, Data Binding, View Binding.

2. Design tokens
   - Colors: `Color.kt`, `colors.xml`, theme files.
   - Typography: `Type.kt`, font resources, text appearances.
   - Shape: `Shape.kt`, styles, dimens, component defaults.
   - Spacing: `dimens.xml`, local spacing objects, hard-coded dp patterns.

3. Reusable UI
   - Buttons, text fields, app bars, list rows, cards, chips, dialogs, bottom sheets, loading/error components.
   - Prefer wrappers such as `AppButton`, `PrimaryButton`, `BaseTextField`, `ScreenScaffold`, or `Toolbar`.

4. Nearby screens
   - Screens in the same feature area matter more than global examples.
   - Match density, section structure, navigation depth, and action placement.

5. Drift root cause
   - Missing token: the app lacks a reusable color, spacing, shape, typography, or state role that should exist.
   - One-off implementation: a shared component exists but the screen reimplemented it.
   - Conceptual mismatch: the flow, information architecture, or hierarchy does not match neighboring features.
   - Broken layout contract: inset, bottom stack, IME, ad, or scaffold ownership is unclear.

## Style Inheritance Record

Before major UI changes, record:

- Stack:
- Theme files:
- Token sources:
- Reusable components:
- Closest existing screen:
- Patterns to preserve:
- Patterns to improve:
- Risks:

## Decision Rules

- If a local component exists, use it unless it blocks required behavior.
- Fix drift by root cause: add or reuse a token for missing token, swap to shared component for one-off implementation, redesign flow for conceptual mismatch, and rewrite ownership for broken layout contract.
- If a local component is visually weak, improve it only when the change benefits all usages or the user requested polish.
- If spacing is inconsistent, normalize within the touched screen without global churn.
- If tokens are missing, introduce the smallest local constant or component-level default; do not invent a full design system.
- If screenshots conflict with code, ask which source is authoritative or follow the currently shipped UI if clear.
