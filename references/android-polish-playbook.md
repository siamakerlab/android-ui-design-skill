# Android Polish Playbook

Use this reference when the user asks to polish, modernize, refine, make premium, make current, clean up, or improve an existing Android UI.

## Contents

- Purpose
- Pre-Polish Gate
- When Polish Is Not Enough
- Design System Discovery
- Polish Dimensions
- Polish Order
- Refactor Plan Shape
- Never

## Purpose

Polish is the final quality pass after the screen works. It should remove drift, improve trust, and make the app feel coherent. It is not a license to add decoration.

## Pre-Polish Gate

Do not polish until these are true:

- The screen is functionally complete.
- Layout correctness is acceptable: no overlap, phantom gaps, or broken insets.
- Critical states exist or are planned: loading, empty, error, offline, permission, disabled.
- The project style has been inspected.
- Shared components and tokens have been identified.

If any item fails, stabilize before polishing.

## When Polish Is Not Enough

Recommend a broader UI/UX refactor instead of polish when:

- The same visual/layout issue appears across many screens.
- Shared components do not exist or are ignored.
- Navigation and information architecture are inconsistent.
- The app has systemic AI-slop patterns.
- Layout correctness is broken in core flows.
- State coverage is missing across most screens.
- Color, typography, spacing, and shape are mostly one-off values.

In that situation, produce a staged refactor plan. Do not spend time making one screen beautiful while the system remains broken.

## Design System Discovery

Before polish, find:

- Theme files and token sources.
- Typography roles.
- Spacing scale.
- Shape and elevation defaults.
- Shared scaffolds, app bars, bottom bars, rows, cards, buttons, text fields, sheets, dialogs.
- Existing state components.
- Neighboring screens with similar workflows.

For every visual deviation, classify the root cause:

- Missing token.
- One-off implementation.
- Conceptual mismatch.
- Broken layout contract.

Fix the root cause, not just the symptom.

## Polish Dimensions

### Visual Alignment And Spacing

- Align repeated rows, icons, labels, values, and actions.
- Use the project spacing scale.
- Prefer optical alignment for icons and text.
- Remove arbitrary gaps before adding new ones.

### Information Architecture And Flow

- Match how neighboring screens reveal complexity.
- Keep the same nouns and verbs across the app.
- Prefer inline or progressive disclosure before modal interruption.
- Preserve the same save/cancel/apply pattern across similar forms.

### Typography

- Use one coherent Android type system unless the app already has a stronger brand type system.
- Keep type hierarchy tight in app UI; avoid hero-scale headings inside routine workflows.
- Use labels, body, title, and metadata roles consistently.
- Check long strings and dynamic text.

### Color And Contrast

- Use theme roles and semantic colors.
- Keep accent color for primary action, selection, brand, or status.
- Avoid low-contrast muted gray text.
- Dark mode must preserve semantic meaning.

### Interaction States

Every interactive component should define default, pressed, focused, disabled, loading, error where applicable, and selected where applicable.

### Motion

- Use motion to communicate state, destination, or feedback.
- Keep routine transitions short and unobtrusive.
- Avoid page-load choreography and decorative bounce.
- Respect reduced motion where the platform or project supports it.

### Content And Copy

- Use consistent terminology.
- Prefer concrete task language over marketing copy.
- Empty and error states should explain recovery.
- Labels should be short, stable, and localizable.

## Polish Order

1. Fix layout correctness.
2. Remove AI slop and unnecessary decoration.
3. Align with tokens and shared components.
4. Normalize spacing and typography.
5. Complete interaction and state coverage.
6. Improve copy and icon consistency.
7. Add restrained motion or expressive details only when justified.

## Refactor Plan Shape

When the app is below the quality bar, return:

- Why polish is insufficient.
- Refactor goals.
- Screens to redesign first.
- Design-system layer to build or repair.
- Migration order.
- Risks and regression checks.
- What can be safely preserved.

## Never

- Polish before function is complete.
- Add cards, gradients, radius, or motion to hide weak hierarchy.
- Create one-off components when local equivalents exist.
- Change global theme for one screen without checking affected screens.
- Perfect one screen while leaving shared components inconsistent.
