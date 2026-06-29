# Jetpack Compose

Use Compose idiomatically and follow local project patterns.

## Inspection Targets

- Theme: `MaterialTheme`, color scheme, typography, shapes.
- Scaffold wrappers: app bars, snackbars, navigation bars, insets.
- Component wrappers: local buttons, text fields, cards, rows, loading states.
- State holders: ViewModel, UI state data classes, events, one-off effects.
- Adaptive infrastructure: window size classes, Material 3 adaptive components, navigation rail/drawer variants, and foldable posture handling.
- Edge-to-edge setup: `enableEdgeToEdge`, `Scaffold` content padding, `WindowInsets`, IME handling, and system bar protection.

## Implementation Rules

- Keep composables small around real UI boundaries, not arbitrary visual chunks.
- Hoist state to the screen or ViewModel boundary.
- Use stable UI state models for loading, content, empty, and error.
- Use `Modifier` order intentionally: layout, size, background, clickable, padding.
- Use `LazyColumn`/`LazyVerticalGrid` for repeated content.
- Provide stable keys for dynamic lists when identity exists.
- Respect insets through the project's scaffold or `WindowInsets` pattern.
- Assign inset ownership once. Do not pass full Scaffold padding into a child Scaffold that also owns a TopAppBar or bottom bar.
- Do not hard-code colors when theme tokens exist.
- Use adaptive scaffolds or explicit window-size decisions for screens that need more than a stretched phone layout.
- Preserve or add predictive back support for search, sheets, drawers, and custom transitions when the stack supports it.

## Compose Polish

- Avoid recomposition-prone derived work in composable bodies when it can be remembered or moved.
- Use previews if the project supports them, including dark mode and long text variants.
- Add previews or screenshot states for compact and expanded widths when changing adaptive layout.
- Keep click targets at least 48dp when possible.
- Add content descriptions for semantic icons.
- Use `AnimatedVisibility` or state transitions only when motion clarifies state.

## Common Smells

- A new screen defines its own color palette.
- Every block is a `Card` with custom radius and shadow.
- UI state is represented by nullable data plus scattered booleans.
- Loading and error states are centered placeholders unrelated to the final layout.
- Header top gaps from double-applied status bar padding.
- Bottom content hidden behind AdMob, bottom navigation, chat input, IME, or gesture navigation because each layer handled padding independently.
