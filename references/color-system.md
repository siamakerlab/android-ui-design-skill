# Color System

Use this reference when choosing, reviewing, or polishing Android app colors. The goal is a calm, coherent app palette with enough contrast and semantic clarity, not a colorful screen.

## Contents

- Purpose
- Palette Model
- Color Ratio Guidance
- Theme Colors
- Text Colors
- Semantic Colors
- Tag, Category, Chart, And Calendar Colors
- Color Harmony
- Compose Guidance
- Checklist

## Purpose

Color should do a job:

- Brand recognition.
- Primary action and selection.
- Status and feedback.
- Data/category distinction.
- Text readability.
- Surface hierarchy.

If a color does not serve one of these jobs, remove it.

## Palette Model

Prefer a small role-based palette:

- Neutral surfaces: background, surface, elevated surface, subtle container.
- Text colors: primary text, secondary text, disabled text, inverse text.
- One brand/accent color: primary action, selected state, focused state.
- Semantic colors: error, warning, success, info when needed.
- Optional functional colors: tags, categories, charts, calendars, labels.

For most apps, the theme should feel restrained:

- 1 brand/accent hue.
- Neutral surfaces.
- 3-5 semantic colors only when the app uses those states.
- Tag/category colors only for user comprehension, not decoration.

## Color Ratio Guidance

Use restraint:

- 70-85% neutral surfaces and text.
- 10-20% structural/tonal surfaces.
- 5-10% accent, status, and functional color combined.

Dashboards, calendars, tags, and charts may need more functional color, but the surrounding UI should become quieter to compensate.

## Theme Colors

Theme colors should be stable and harmonious:

- Choose colors by role, not by taste.
- Primary color should work for selected state, focused state, and key actions.
- Secondary/accent colors should complement the primary, not compete with it.
- Avoid multiple saturated hues in the app chrome.
- Avoid using status colors as brand colors.
- Avoid dynamic color by default; use deliberate brand/project tokens.

## Text Colors

- Primary text must be high contrast.
- Secondary text should be visibly secondary, not disabled-looking.
- Placeholder text must remain readable.
- Gray text on colored surfaces often looks washed out; use an on-color text role or a darker shade of the surface hue.
- Do not use low-contrast gray to create a premium feel.

## Semantic Colors

Semantic colors must be consistent:

- Error means error/destructive only.
- Warning means caution or risk.
- Success means completion or healthy status.
- Info means neutral guidance.
- Disabled state should not reuse secondary text in a way that makes normal metadata look disabled.

Semantic colors need light and dark variants and must preserve meaning in both.

## Tag, Category, Chart, And Calendar Colors

Functional colors are allowed when users need recognition or comparison.

Rules:

- Use functional color for user comprehension, not decoration.
- Keep tag/category colors away from primary action and error colors.
- Provide enough separation in hue/lightness for adjacent categories.
- Avoid too many equally saturated chips on one screen.
- In dense lists, use small color marks, leading dots, or subtle tinted backgrounds instead of full-color cards.
- Allow user-defined tag colors only if contrast and dark mode remain safe.
- Charts should use a deliberate data palette and labels; do not rely on color alone.

## Color Harmony

Prefer:

- One primary hue plus neutral surfaces.
- Adjacent or analogous support colors for low-risk accents.
- Complementary color only when contrast or semantic separation is needed.
- Tints for containers, saturated color for small interactive/status elements.

Avoid:

- Several unrelated saturated colors in app chrome.
- Random rainbow palettes outside charts/tags.
- One-note screens where every surface is the same accent at different opacity.
- Warm beige/cream defaults unless they are a deliberate brand decision.
- Purple/blue default palettes just because they feel "tech."

## Compose Guidance

- Put durable roles in the theme or project design system.
- Prefer `MaterialTheme.colorScheme` and project semantic tokens.
- Add app-specific roles when Material roles are too generic: `success`, `warning`, `info`, `chartColors`, `tagPalette`.
- Keep functional palettes separate from chrome colors.
- Do not scatter `Color(...)` literals inside screens.

## Checklist

- Does every color have a named role?
- Are there more hues than the workflow needs?
- Are primary, status, and tag colors clearly distinct?
- Does dark mode preserve contrast and meaning?
- Are tag/category colors functional rather than decorative?
- Would removing one accent color make the screen calmer without hurting comprehension?
