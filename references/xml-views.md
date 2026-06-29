# XML Views

Use XML Views according to the existing app architecture.

## Inspection Targets

- `res/values/themes.xml`, `styles.xml`, `colors.xml`, `dimens.xml`, `type.xml` if present.
- Layout conventions: ConstraintLayout, LinearLayout, CoordinatorLayout, include tags, merge tags.
- Binding approach: View Binding, Data Binding, synthetic legacy access, or manual findViewById.
- Custom views and style overlays.
- Edge-to-edge setup: `WindowCompat`, inset listeners, CoordinatorLayout/AppBarLayout behavior, fitsSystemWindows usage, and bottom bar padding.
- Resource qualifiers: `layout-sw*dp`, `values-sw*dp`, `layout-land`, and tablet/foldable variants.

## Implementation Rules

- Use existing styles and dimens before adding new literals.
- Prefer ConstraintLayout for complex responsive layouts.
- Avoid deep nested LinearLayouts when constraints are clearer.
- Use text appearances and style resources for repeated text treatments.
- Keep state drawables, selectors, and ripple behavior consistent.
- Use RecyclerView/ListAdapter for repeated rows.
- Preserve accessibility attributes and content descriptions.
- Use resource qualifiers or runtime constraints for tablet, landscape, and expanded layouts instead of only scaling margins.
- Ensure custom back handling uses platform APIs and does not hide predictive back behavior where supported.
- Assign inset handling to one owner. Avoid mixing `fitsSystemWindows`, manual padding, CoordinatorLayout behavior, and custom inset listeners without a clear contract.

## Polish

- Check small widths and long strings.
- Check expanded widths, landscape, and system bar overlap.
- Check AdMob banners, bottom navigation, sticky action bars, and chat inputs with gesture navigation, three-button navigation, and IME open.
- Use proper input types and IME options.
- Keep loading, empty, and error containers in the same layout family.
- Avoid one-off drawable backgrounds when a reusable shape/style already exists.
