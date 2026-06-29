# Material 3 And Expressive Design

Use this reference when applying Material 3, controlled color systems, motion, typography, or a more modern visual style.

## Principle

Material 3 is a system, not a preset. Use its roles and components to make the app feel native, then tune density and expression to the product.

## Color

- Prefer semantic color roles over ad hoc hex values.
- Keep app chrome restrained: neutral surfaces, one brand/accent hue, and semantic colors only when they carry meaning.
- Prefer a deliberate project/brand palette over dynamic color. Dynamic color is usually not recommended for polished utility, productivity, finance, analytics, or brand-sensitive apps because it often produces muddy, off-brand, or inconsistent surfaces.
- Allow dynamic color only when the user explicitly asks for it or personalization is a core product value. Even then, keep brand/status tokens primary and constrain dynamic color to low-risk surfaces.
- Maintain status color semantics: success, warning, error, selected, disabled, and destructive colors must remain distinct in light and dark mode.
- Avoid one-note palettes. A "modern" UI is not a screen filled with one accent hue at different opacities.
- Keep tag/category/chart palettes separate from the theme chrome and use them only for comprehension.

## Shape And Elevation

- Shape communicates grouping and affordance. Do not increase radius globally for a premium feel.
- Use contrasting shapes sparingly for important containers or expressive moments.
- Prefer tonal surfaces, dividers, spacing, and type before shadows.
- Avoid nested cards and decorative elevation.

## Typography

- Use typography roles consistently: display/headline for rare high-level identity, title for sections, body for content, label for controls and metadata.
- App screens rarely need hero-scale type. Reserve large type for onboarding, empty states, or media/content experiences where it carries product meaning.
- Support dynamic text and long localized strings.

## Motion

- Motion should explain state, destination, hierarchy, or gesture feedback.
- Prefer component-native motion for sheets, search, drawers, navigation, and predictive back.
- Use expressive motion to reinforce a key product moment, not on every list item.
- Respect reduced motion. Avoid motion that delays task completion.

## Component Updates

- Search can be a first-class destination or expandable component; its collapsed, focused, results, empty, and back behavior need design.
- Bottom sheets and drawers should feel connected to gesture navigation and predictive back.
- Progress indicators should match task duration and preserve context.
- Badges, chips, and segmented controls should clarify filtering and status, not decorate.

## Anti-Patterns

- Using dynamic color as an excuse to skip brand decisions.
- Enabling dynamic color by default because it seems "modern Android."
- Mixing custom colors with Material roles until states become inconsistent.
- Applying expressive shape to every container.
- Treating "expressive" as loud, playful, or bubbly regardless of product domain.
- Adding motion that looks polished in isolation but slows repeated workflows.
