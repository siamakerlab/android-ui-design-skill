# Visual Quality Checklist

Run this checklist before finalizing Android UI.

## Hierarchy

- The screen has one obvious purpose.
- Primary action is visually clear and placed where the user expects it.
- Secondary actions do not compete with the primary action.
- Titles, labels, values, metadata, and helper text have distinct roles.

## Layout

- Spacing follows a consistent scale.
- Related elements are closer than unrelated elements.
- Lists align vertically and horizontally.
- Cards are used only for grouped objects or repeated entities.
- Scroll behavior is clear and important actions remain reachable.

## Android Fit

- Back behavior is predictable.
- Predictive back, sheet dismissal, drawer dismissal, and search collapse reveal or preserve destination context.
- App bars, tabs, bottom navigation, sheets, dialogs, snackbars, and permissions follow Android norms.
- Touch targets are at least 48dp where practical.
- Keyboard type, IME action, focus order, and validation behavior match the input task.
- Edge-to-edge, status bar, navigation bar, display cutout, and IME insets are handled without double padding.
- Persistent bottom elements do not overlap: AdMob banner, bottom navigation, bottom action bar, snackbar, chat input, mini-player, and IME each have a defined stacking order.
- Header and top app bar have no unexplained top gap and do not draw unreadable content under the status bar.
- Compact, medium, expanded, landscape, and foldable behavior is intentionally defined when relevant.

## States

- Loading state preserves layout when possible.
- Empty state explains what is missing and provides the next useful action.
- Error state explains recovery, not just failure.
- Disabled states explain why action is unavailable when unclear.
- Selected, pressed, focused, and expanded states are visible.

## Polish

- No decorative gradients, blobs, or shadows are doing the work of hierarchy.
- Colors are not one-note or randomly saturated.
- Theme colors are restrained: neutral surfaces, one main brand/accent hue, semantic colors by role, and functional tag/chart colors only when needed.
- Every color has a role: brand, action, selection, status, text, surface, or functional category.
- Dynamic color is not enabled by default. If used, it is explicitly justified and preserves brand intent, semantic status colors, and contrast.
- Material 3 Expressive choices are purposeful, not a blanket increase in radius, color, motion, or playful shapes.
- Corner radius and elevation match the app.
- Text fits in small screens and with longer strings.
- Dark mode has enough contrast and does not invert semantic color meaning.
- Icons are recognizable and stylistically consistent.

## Accessibility

- Text contrast is acceptable.
- Content descriptions exist for meaningful icons.
- Decorative icons are hidden from screen readers.
- Dynamic text does not break key layouts.
- Status and errors are available to assistive technology.
