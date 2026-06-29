# Layout Failure Bible

Use this reference whenever a screen has AdMob ads, bottom navigation, sticky bottom actions, chat/message input, forms, IME behavior, edge-to-edge, top app bars, or status bar handling. These failures are release blockers because they make the final UI look broken even when the components are individually well designed.

For SDK setup, adaptive banner code, interstitial lifecycle, test IDs, and foldable-safe show checks, also read `admob-ads.md`. This file covers layout ownership; `admob-ads.md` covers correct AdMob implementation.

## Contents

- Purpose
- Layout Ownership Model
- Bottom Stack Order
- Common Failures And Fixes: infinite padding, AdMob overlap, chat input/keyboard, header gaps, status bar overlap, phantom gaps, neighboring regressions
- Compose Rules
- XML/View Rules
- Mandatory Test Matrix
- Final Checklist

## Purpose

Prevent the recurring broken layouts produced during vibe coding:

- AdMob banner overlaps bottom navigation or content.
- Bottom navigation overlaps scroll content, snackbars, or bottom CTAs.
- Soft keyboard covers text fields, submit buttons, or chat input.
- Chat input and IME fight each other, creating overlap or excess bottom gap.
- Header has an unexplained top blank band.
- Top app bar or content draws under the status bar without contrast protection.
- Multiple Scaffolds apply the same inset twice.
- Removing an ad leaves permanent empty space.
- The agent adds padding repeatedly without deciding who owns top, bottom, and IME insets.
- A fix for one screen changes shared Scaffold behavior and breaks neighboring screens.

## Layout Ownership Model

Every screen must define owners for:

- Status bar/top inset.
- Top app bar height.
- Content scroll padding.
- Bottom navigation.
- Ad banner.
- Sticky bottom action or chat input.
- Snackbar/toast position.
- IME/keyboard inset.
- Gesture navigation or three-button navigation safe area.

If ownership is unclear, do not implement. First write the stacking order.

## Bottom Stack Order

For screens with multiple bottom elements, define a single bottom stack from top to bottom:

```text
Scrollable content
Sticky action or chat input, if any
AdMob banner, if any
Bottom navigation, if any
System navigation inset
```

Use a different order only with a product reason. Do not let each child independently add bottom padding.

## Common Failures And Fixes

### Infinite Padding Patch Loop

Why it happens:

- The layout has no ownership model.
- The agent keeps adding `padding`, `Spacer`, `navigationBarsPadding`, or `imePadding` at different levels.

Rules:

- After two failed padding fixes, stop and redraw the layout stack.
- Remove duplicate inset modifiers before adding another one.
- Do not use magic dp values to compensate for unknown bars, ads, or keyboard height.

### AdMob + Bottom Navigation Overlap

Why it happens:

- Banner is placed as an overlay.
- Bottom navigation owns system inset, but content only accounts for navigation bar.
- Banner height is unknown or changes after load.

Rules:

- Use `AdSize.getLargeAnchoredAdaptiveBannerAdSize(context, widthDp)` with the measured available container width for bottom anchored banners.
- Ad banner must be part of the measured bottom stack or reserve its own measured height.
- Content bottom padding must include the full bottom stack height, not only navigation bars.
- When ads are hidden or removed, collapse the reserved ad space.
- Never hard-code banner height as the only source of truth; adaptive banners can vary.

### Chat Input + Keyboard

Why it happens:

- Chat input is fixed to the screen bottom while IME also resizes or pads the root.
- Both parent and input apply IME padding.
- Message list does not reserve input height.

Rules:

- Chat input should sit above IME, not behind it.
- Message list bottom padding must include input height plus safe area.
- Apply IME padding at one boundary only.
- Send button, attachments, and text field must remain reachable with keyboard open.

### Header Top Gap

Why it happens:

- Outer Scaffold passes top padding to inner Scaffold.
- TopAppBar applies status bar inset, then content adds statusBarsPadding again.
- `safeDrawingPadding`, `systemBarsPadding`, and Scaffold padding are stacked.

Rules:

- Top inset owner must be either outer scaffold, top app bar, or screen content, not all three.
- If a screen has a TopAppBar, the app bar usually owns the status bar/top inset.
- Pass only needed padding sides to nested content.
- Never apply full `innerPadding` blindly to a child Scaffold.

### Status Bar Overlap

Why it happens:

- Edge-to-edge is enabled but the top surface has no contrast protection.
- Transparent app bar overlays scrolling content without scrim or pinned surface.

Rules:

- Text/icons under status bar must remain readable in light and dark mode.
- Use a surface, scrim, pinned app bar, or content offset.
- Media/immersive screens may draw behind bars, but controls need safe placement.

### Phantom Bottom Gap

Why it happens:

- Ad slot remains after ads are disabled.
- `navigationBarsPadding` and Scaffold bottom padding are both applied.
- IME padding remains when keyboard closes due to stateful spacer.

Rules:

- Bottom spacers must be tied to visible elements and current insets.
- No permanent spacer for optional ads.
- Inspect both gesture and three-button navigation.

### Neighboring Screen Regression

Why it happens:

- Shared Scaffold, bottom bar, top bar, or theme changes are made to fix one screen.

Rules:

- Local overlap bugs should usually be fixed in local layout ownership.
- If a shared scaffold changes, inspect at least one screen with bottom navigation, one screen with a top app bar, and one form/input screen.

## Compose Rules

- Prefer one screen-level `Scaffold` that owns top bar, bottom bar, snackbar, and content padding.
- If nested Scaffolds are unavoidable, pass only selected padding sides.
- Use `WindowInsets` deliberately; do not stack `systemBarsPadding`, `safeDrawingPadding`, `imePadding`, and Scaffold padding without a reason.
- Use `Modifier.imePadding()` at the boundary that should move above keyboard, not on every child.
- For lazy lists with bottom bars or chat inputs, set `contentPadding` to include the measured bottom stack.
- Use `BringIntoViewRequester` or focus relocation for forms when necessary.
- Test with keyboard open, ad visible, ad hidden, bottom nav visible, and bottom nav hidden when those states exist.
- Avoid using fixed dp spacers as a substitute for measured bottom bars, adaptive banners, or IME insets.

## XML/View Rules

- Do not mix `fitsSystemWindows=true`, manual padding, and inset listeners casually.
- Assign one root inset listener when possible and distribute calculated padding intentionally.
- CoordinatorLayout/AppBarLayout should not also be wrapped in arbitrary status bar spacers unless required.
- RecyclerView bottom padding should account for persistent bottom stack and `clipToPadding=false` when scrolling behind padding is needed.
- Chat input containers need explicit IME behavior through WindowInsetsCompat or the project's established pattern.

## Mandatory Test Matrix

For affected screens, verify by code/static reasoning first. Run emulator/device checks or capture screenshots only with explicit user approval:

- Gesture navigation, keyboard closed.
- Gesture navigation, keyboard open.
- Three-button navigation, keyboard closed.
- Three-button navigation, keyboard open.
- Ad visible.
- Ad hidden or failed to load.
- Bottom navigation visible.
- Snackbar shown.
- Rotation or landscape if supported.
- Large text.

If approval is not granted, list the matrix items as unverified visual risks instead of claiming completion.

## Final Checklist

- One owner for top inset.
- One owner for IME movement.
- One measured bottom stack.
- Scroll content has enough bottom padding for visible bottom elements.
- No content hidden behind ad, nav bar, bottom nav, chat input, snackbar, or keyboard.
- No unexplained header top gap.
- No permanent ad gap when ad is absent.
- Status bar content is readable in light and dark mode.
