# Anti AI Slop

Use this reference to remove patterns that make Android UI look generic, amateur, or obviously AI-generated. This file is intentionally strict: when one of these patterns appears, redesign the structure instead of polishing the same mistake.

## Contents

- Core Test
- Absolute Bans
- Android-Specific AI Smells
- Screen-Type Rules: settings, tools, lists, onboarding, dashboards
- Replacement Heuristics
- Rewrite Patterns
- Red Flags Before Final Output

## Core Test

Before finalizing, ask:

- Could this screen belong to any random Android app if the logo were removed?
- Did the design add cards, gradients, icons, or motion before solving the workflow?
- Is the UI trying to look premium instead of helping the user finish the task?
- Would a real Android app ship this density, hierarchy, and state behavior?

If the answer is yes, simplify the structure and inherit more from the project.

## Absolute Bans

- App screens built like landing pages: giant title, marketing subtitle, feature cards, and decorative empty space.
- Settings screens redesigned as dashboards with hero headers, metric cards, or promotional feature tiles.
- Every section wrapped in a rounded card.
- Nested cards.
- Gradients used as the main proof of design quality.
- Glassmorphism, neon glow, abstract blobs, or ornamental backgrounds in routine app workflows.
- One-note purple, blue, teal, or indigo palettes unrelated to the app brand.
- Global 24-32dp radius applied to buttons, cards, sheets, chips, and containers.
- Heavy shadows on flat mobile surfaces.
- Decorative emoji or random illustrations in serious utility, finance, productivity, or settings screens.
- Placeholder copy such as "beautiful", "seamless", "powerful", "unlock your potential", or "all in one place" inside app workflows.
- All buttons styled as primary.
- Muted gray body text that fails contrast or makes important information feel disabled.

## Android-Specific AI Smells

- `TopAppBar + BottomNavigation + large Card sections` copied into every app regardless of task.
- A simple utility app screen starts with a hero block instead of the actual tool.
- A list screen becomes a grid of oversized cards with low information density.
- A form uses decorative icons and large spacing but misses keyboard type, IME action, validation, and error behavior.
- Onboarding uses abstract gradient backgrounds and vague benefit statements instead of concrete setup decisions.
- Empty states use cute copy but no useful recovery action.
- Error states say only "Something went wrong" without retry, detail, or next step.
- Loading states are centered spinners that discard the final layout context.
- Charts and metrics use colorful cards before defining comparison, time range, unit, and status semantics.
- Wider screens simply center the phone layout with huge side gutters.
- Bottom CTAs ignore gesture navigation or keyboard insets.
- Dynamic color is used to avoid choosing a brand system.
- Material 3 Expressive is interpreted as "make everything round, bouncy, colorful, and oversized."

## Screen-Type Rules

### Settings

Avoid:

- Hero headers.
- Promotional cards.
- Large icon tiles for routine preferences.
- Random grouping cards with heavy surfaces.

Prefer:

- Grouped lists with clear section labels.
- Compact rows with leading icon only when recognition improves.
- Right-side value, switch, chevron, or status.
- Destructive/account actions visually separated.

### Tools And Utilities

Avoid:

- Marketing copy above the tool.
- Decorative feature summaries before the main control.
- Oversized empty space that pushes the tool below the fold.

Prefer:

- Put the primary tool first.
- Keep controls close to their result.
- Show recent history, presets, or examples only when they speed up repeat use.
- Make error, permission, and offline states practical.

### Lists And Data

Avoid:

- Converting every row into a tall card.
- Using icons as decoration for every row.
- Hiding metadata in low-contrast captions.

Prefer:

- Compact rows with aligned primary text, secondary text, metadata, and trailing action.
- Dividers, grouped headers, or subtle surfaces.
- Clear sort, filter, search, and empty-result behavior.

### Onboarding

Avoid:

- Three generic pages: "fast", "simple", "beautiful".
- Abstract illustrations that do not explain the setup.
- Asking for permissions before the user understands the benefit.

Prefer:

- One or a few concrete setup decisions.
- Permission rationale tied to the next action.
- Skip/continue behavior that respects user intent.
- Compact benefit copy based on what the app actually does.

### Dashboards

Avoid:

- Hero metric templates: one giant number, gradient card, three mini stats.
- Status colors without semantic rules.
- Decorative charts without readable axes, units, or time range.

Prefer:

- A clear primary metric only when it drives the workflow.
- Compact metric rows or cards with units, deltas, and time range.
- Filters and date ranges that are easy to inspect and change.
- Charts that support comparison rather than decoration.

## Replacement Heuristics

- Start with plain structure, then add emphasis only where the workflow needs it.
- Use surface, divider, type weight, alignment, and spacing before using shadows.
- Use one primary action per screen or task section.
- Prefer lists for repeated operational data; use cards only for genuinely grouped objects.
- Use icons only when they improve recognition, clarify state, or save space.
- Keep empty states short: reason, consequence, next action.
- Let typography carry hierarchy: title, supporting text, metadata, action.
- Use color sparingly for status, selection, brand, and destructive actions.
- Preserve the app's existing density unless there is a specific usability problem.
- When improving polish, remove one unnecessary visual device before adding a new one.

## Rewrite Patterns

- Hero settings page -> grouped settings list with account/status header only if needed.
- Card grid list -> compact list rows with optional detail screen.
- Gradient CTA panel -> normal primary action plus contextual helper text.
- Cute empty state -> concise empty reason plus create/import/retry action.
- Center spinner -> skeleton rows or layout-preserving progress.
- Oversized dashboard card -> metric row/card with unit, timeframe, and comparison.
- Vague onboarding -> concrete setup step or permission rationale.

## Red Flags Before Final Output

- The screen would look plausible in any unrelated app.
- The UI depends on a gradient to feel designed.
- There are more cards than actual user decisions.
- Important data is lower contrast than decorative elements.
- The largest text is not the most important thing.
- A user cannot tell what changed after loading, failure, selection, filtering, or sync.
- The UI looks better in a screenshot than it would feel after 20 repeated uses.
