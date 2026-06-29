# Spacing And Density

Use spacing to communicate relationships. Do not fill screens with arbitrary whitespace.

## Practical Scale

Use the project's spacing tokens first. If none exist, infer a compact scale:

- 4dp: tight icon/text or internal micro gaps.
- 8dp: close related controls.
- 12dp: list row inner gap or compact section rhythm.
- 16dp: standard screen padding and form field gap.
- 24dp: section separation.
- 32dp: major screen group separation.

Avoid using 40dp+ gaps inside routine app workflows unless separating major regions.

## Density Rules

- Operational screens should favor scan speed over decorative breathing room.
- Consumer content screens may use more whitespace, but core actions should remain reachable.
- List rows should have stable height and consistent leading/trailing alignment.
- Form fields should align labels, helper text, and errors predictably.
- Preserve bottom safe areas and keyboard avoidance.

## Common Android Defaults

- Minimum touch target: 48dp.
- Standard horizontal screen padding: usually 16dp or 24dp depending on app density.
- Bottom action area: keep clear of gesture navigation and keyboard.
- Use dividers or subtle surfaces when spacing alone does not separate repeated content.

## Layout Smells

- Every section uses the same padding regardless of relationship.
- Large empty space hides important content below the fold.
- Buttons resize or shift when loading text appears.
- Long labels force controls into unreadable widths.
- Icon buttons have unclear hit areas.
