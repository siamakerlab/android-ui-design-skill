# Screen Review Engine

Use this reference before finalizing a new or redesigned Android screen. The review should identify weak categories, revise the design when possible, and report final scores.

## Purpose

Force a screen through the same quality loop every time:

1. Reference patterns.
2. Project style inheritance.
3. Screen design or implementation.
4. AI anti-pattern check.
5. Android UX check.
6. Accessibility check.
7. Adaptive and edge-to-edge check.
8. Final scored review.

## Scoring

Score each category from 0 to 10:

- 10: production-ready and consistent with the project.
- 8-9: good, with small known tradeoffs.
- 6-7: usable but visibly weak; revise if time permits.
- 0-5: not acceptable for release; revise before finalizing.

Required categories:

- Hierarchy
- Android Feel
- Project Consistency
- Spacing And Density
- Typography
- Color And Contrast
- Component Fit
- State Coverage
- Accessibility
- Adaptive Layout
- Edge-To-Edge And Insets
- Persistent Bottom Stack
- Header And Status Bar Safety
- Visual Verification
- Regression Risk
- AI Slop, scored inversely: `0` is best, `10` is worst.

## Pass Threshold

- All normal categories should be 8 or higher.
- Accessibility, edge-to-edge/insets, and state coverage should be 9 or higher for production work.
- Persistent bottom stack and header/status bar safety should be 10 for screens with ads, bottom navigation, chat input, forms, or sticky actions.
- Visual verification should be 9 or higher only when user-provided screenshots, previews, or user-approved emulator/device inspection are available. If emulator/device approval is not granted, do not run it; state the unverified risk.
- AI Slop should be 0-1. If AI Slop is 2 or higher, revise the screen structure before final output.

## Review Format

Use this concise format:

```text
Screen Review
- Hierarchy: 9/10
- Android Feel: 9/10
- Project Consistency: 8/10
- Spacing And Density: 8/10
- Typography: 9/10
- Color And Contrast: 9/10
- Component Fit: 9/10
- State Coverage: 8/10
- Accessibility: 9/10
- Adaptive Layout: 8/10
- Edge-To-Edge And Insets: 9/10
- Persistent Bottom Stack: 10/10
- Header And Status Bar Safety: 10/10
- Visual Verification: 8/10
- Regression Risk: 8/10
- AI Slop: 0/10

Required revisions:
- ...
```

## Revision Rules

- If hierarchy is weak, remove decorative emphasis before adding new emphasis.
- If Android Feel is weak, replace web/dashboard patterns with native Android navigation, lists, sheets, and app bars.
- If Project Consistency is weak, inspect and reuse nearby screens, theme tokens, and component wrappers.
- If Spacing And Density is weak, reduce arbitrary gaps and align repeated rows.
- If State Coverage is weak, add missing loading, empty, error, offline, permission, disabled, selected, and long-content states.
- If Visual Verification is weak because emulator/device approval was not granted, report the exact states that still need approval-based verification.
- If AI Slop is high, read `anti-ai-slop.md` and rewrite the structure.
