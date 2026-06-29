# Adaptive And Edge-To-Edge

Use this reference for modern Android screens, especially apps targeting Android 15+, tablets, foldables, landscape, immersive surfaces, and gesture navigation.

## Adaptive Layout

- Identify the compact, medium, and expanded width behavior before implementation.
- Do not stretch phone UI. Add structure when width increases: list-detail, supporting pane, navigation rail, two-column forms, persistent side panels, or wider content with meaningful secondary information.
- Use canonical layouts when they fit the task:
  - List-detail: inbox, notes, settings detail, files, reports.
  - Supporting pane: editor plus tools, map plus details, chart plus filters.
  - Feed: content streams with cards/rows that maintain readable width.
- Adapt navigation:
  - Compact: bottom navigation or tabs when appropriate.
  - Medium/expanded: navigation rail or drawer when destinations need persistent access.
- Foldables need hinge/posture awareness. Avoid placing primary content or critical controls across hinges.

## Edge-To-Edge And Insets

- Assume Android 15 target SDK 35+ makes edge-to-edge behavior unavoidable in practice.
- Call or preserve the project's edge-to-edge setup rather than fighting it with fixed status/navigation bar colors.
- Assign inset ownership clearly. Avoid double-applying status bar or navigation bar padding.
- Top app bars should own top system bar protection when they visually occupy the top edge.
- Bottom bars, bottom sheets, snackbars, and floating actions must account for gesture navigation and three-button navigation.
- Text and icons over transparent system bars need contrast protection through scrims, surfaces, or content placement.
- IME handling must be designed: fields, validation, and submit actions should remain reachable when the keyboard opens.

## Predictive Back

- Back should reveal the destination or close the current transient UI predictably.
- Search bars, modal bottom sheets, navigation drawers, and dialogs should dismiss through platform-consistent back behavior.
- Avoid custom back stacks that the platform cannot reason about.
- Do not add a visible back button just because Android has back; use app bar navigation only when it clarifies hierarchy.
- Custom back animations should communicate destination, not just add motion.

## Review Checks

- Test compact phone, landscape, tablet-like width, and large text when feasible.
- Check status bar and navigation bar contrast in light and dark mode.
- Check gesture navigation and three-button navigation bottom safety.
- Check keyboard overlap for forms and search.
- Check that a sheet/drawer/search state exits correctly with back.
- For AdMob, bottom navigation, chat inputs, or persistent bottom actions, also read `layout-failure-bible.md`.
