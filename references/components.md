# Components

Prefer project-local components. Use this file to choose behavior and polish when local guidance is missing.

## App Bars

- Use top app bars for screen identity, navigation, and high-value actions.
- Avoid cramming many actions into the app bar; move secondary actions to overflow or the content area.
- Keep title length resilient and avoid layout jumps.
- In edge-to-edge screens, app bars should own top inset handling or clearly defer it to the screen scaffold.

## Buttons

- Primary button: one per task region.
- Secondary button: lower emphasis, usually outline/text depending on project style.
- Destructive button: explicit color or placement separation.
- Loading button: preserve dimensions and disable repeated submission.
- Disabled button: make the reason discoverable if not obvious.

## Text Fields

- Use correct keyboard type, capitalization, IME action, and focus order.
- Validate after interaction or on submit unless immediate validation is useful.
- Keep labels stable; do not rely only on placeholder text.
- Helper and error text should not cause severe layout jumps.
- Ensure focused fields, helper text, errors, and submit actions remain reachable with the IME open.

## Lists

- Use compact rows for repeated data.
- Establish leading visual, primary text, secondary text, metadata, and trailing action.
- Make row click areas obvious.
- Use dividers, grouping headers, or surfaces consistently.

## Cards

- Use cards for grouped objects, not for every section.
- Keep radius and elevation consistent with the app.
- Do not nest cards inside cards.
- Make the whole card clickable only when that matches user expectation.

## Dialogs And Sheets

- Dialogs are for focused decisions or blocking confirmation.
- Bottom sheets are for contextual choices, forms, or expanded detail.
- Keep destructive confirmations explicit.
- Provide cancellation and back behavior.
- Support predictive back and gesture dismissal consistently with the component and task risk.

## Navigation Surfaces

- Use bottom navigation for compact top-level destinations.
- Use navigation rail or drawer on wider screens when persistent destination access improves the workflow.
- Do not leave expanded layouts as a stretched compact bottom bar if a rail or supporting pane would be clearer.

## Search

- Define collapsed, focused, loading, results, no-results, recent query, filtered, and back behavior.
- Search results should preserve enough context for users to refine or clear the query.
- On wider screens, consider persistent filters or a supporting pane instead of stacking all controls vertically.

## Empty, Loading, Error

- Empty: concise reason plus next action.
- Loading: skeleton or progress that preserves expected layout.
- Error: explain what happened and how to retry or recover.
