# Android UI Design Shared Instructions

Use these instructions for Codex, Claude, and server-injected agents working on Android UI/UX.

## Non-Negotiables

- Inherit before inventing. Existing project UI, tokens, components, and navigation patterns outrank generic design advice.
- Design for real app states, not a static Dribbble-style mockup.
- Prefer native Android interaction patterns and Material-informed behavior, but do not blindly apply oversized Material defaults when the app's density differs.
- Treat Android 15+ edge-to-edge as a default constraint, not a decorative option. Design around status bars, navigation bars, display cutouts, IME, and system gestures.
- Design adaptive surfaces that can scale from phone to foldable, tablet, Chromebook, and landscape when the app category or screen workflow makes that realistic.
- Use Material 3 Expressive ideas with discipline: stronger shape, motion, typography, and color are allowed only when they clarify hierarchy, brand, or interaction feedback.
- Avoid generic AI-looking UI: excessive gradients, decorative cards, random emoji, ornamental illustrations, huge empty spacing, inflated corner radii, and one-note purple/blue palettes.
- Keep information density appropriate for the product. Operational tools need scannable, quiet, repeatable surfaces; consumer apps can be warmer, but still must be useful.
- Use stable dimensions and responsive constraints so text, controls, and dynamic content do not overlap or shift unexpectedly.
- Include accessibility, dark mode, long text, and small-screen considerations when they can affect the design.
- Explain important design decisions through `WHY`, `WHY NOT`, `MUST`, `SHOULD`, `AVOID`, and `NEVER` when the task involves planning, review, or reusable guidance.
- Do not run Android emulators/devices or take app screenshots for visual verification unless the user explicitly approves that action. Without approval, perform static/code/state reasoning and clearly mark visual verification as not executed.

## Required Process

1. Identify the UI stack: Jetpack Compose, XML Views, or mixed.
2. Locate theme and design system sources: colors, typography, dimensions, shape, elevation, reusable components, and navigation.
3. Inspect nearby screens and infer the app's existing visual language.
4. Check target SDK and UI constraints that affect the design: edge-to-edge, insets, predictive back, window size classes, foldable posture, IME, and dynamic text.
5. Define the target screen's user workflow and states.
6. Design or implement using local conventions.
7. Run AI anti-pattern, Android UX, accessibility, adaptive layout, and screen review checks before final output.

## Good Android UI Looks Like

- Clear hierarchy: one primary action per task area, visible but restrained secondary actions, no competing decorative emphasis.
- Predictable structure: app bars, navigation, sheets, dialogs, tabs, lists, and forms behave as Android users expect.
- Adaptive structure: navigation and content layout change intentionally across compact, medium, and expanded widths instead of merely stretching phone UI.
- Consistent rhythm: spacing follows a small scale, list rows align, section gaps are intentional, and controls have stable touch targets.
- Strong state design: loading, empty, error, disabled, selected, pressed, focused, and offline states feel designed, not bolted on.
- System-aware polish: content is not hidden under system bars, bottom actions avoid gesture navigation and IME, and back gestures preview or transition predictably.
- Project continuity: new screens look like they belong in the same app release as existing screens.

## Reference App Policy

Use strong Android apps as pattern references, not as skins. Extract why a pattern works, when to use it, and what to avoid. Never clone another app's brand, composition, icons, copy, or distinctive visual identity.

## When Context Is Missing

If the project cannot be inspected, state the assumption and provide a conservative Android-native spec. Avoid pretending to know brand tokens or established components. Use neutral colors, modest radius, restrained elevation, and standard Android layout patterns.
