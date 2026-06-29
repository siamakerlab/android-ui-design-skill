# App UI Modernization

Use this reference when the user asks to analyze an existing Android app UI, modernize the design, polish the app, make it feel premium/current, or improve UI/UX consistency across screens.

## Contents

- Purpose
- Workflow: inventory, classification, strategy, prioritization, implementation passes, refactor layers
- Refactor Decision
- Modernization Decisions
- Output Shape
- Checklist

## Purpose

Modernization is not a restyle. It is a controlled upgrade that preserves product identity while improving:

- Layout correctness.
- Android platform fit.
- Visual hierarchy.
- Density and scan speed.
- Component consistency.
- State coverage.
- Accessibility.
- Adaptive layout behavior.
- AI-slop removal.

If the current app is far below the quality bar, modernization may become a full UI/UX refactor plan. In that case, do not pretend small polish is enough.

## Workflow

### 1. Build A UI Inventory

Inspect:

- Navigation graph and top-level destinations.
- Theme, color, typography, shape, spacing, elevation, and icon sources.
- Shared scaffolds, app bars, bottom bars, list rows, cards, settings rows, dialogs, sheets, empty/error/loading states.
- Screens with high user frequency: home, settings, main tool, creation flow, search, detail, onboarding, paywall/ad surfaces.
- Screens with high breakage risk: ads, bottom navigation, chat/input, forms, keyboard, edge-to-edge, long lists.

### 2. Classify The Current UI

Record:

- Stack: Compose, XML, or mixed.
- Design-system maturity: none, token-only, component wrappers, mature system.
- Visual maturity: rough, inconsistent, usable, polished, distinctive.
- Layout risk: low, medium, high.
- AI-slop risk: low, medium, high.
- Adaptive readiness: phone-only, partial, strong.

### 3. Define Modernization Strategy

Choose one strategy:

- **Stabilize**: fix overlaps, insets, broken states, contrast, and accessibility first.
- **Normalize**: align spacing, typography, components, and repeated patterns.
- **Polish**: improve hierarchy, density, empty/error/loading states, and motion.
- **Elevate**: introduce selective Material 3 Expressive, adaptive layouts, richer state design, and brand refinement.
- **Refactor**: redesign the app-wide UI/UX system because local polishing would preserve broken structure, inconsistent components, or poor workflows.

Do not jump to Elevate while Stabilize problems remain.

## Refactor Decision

Recommend app-wide UI/UX refactoring when several of these are true:

- Audit health is below 16/28 or multiple P0/P1 UI findings exist.
- Navigation, screen hierarchy, or information architecture is inconsistent across core flows.
- The app lacks reusable theme tokens and shared UI components.
- Most screens use one-off colors, spacing, cards, buttons, or app bars.
- Broken layout patterns repeat across screens: ad overlap, keyboard overlap, header gaps, bottom stack issues.
- Main workflows feel web/dashboard-like instead of native Android.
- AI-slop patterns are systemic: hero sections, card grids, excessive radius, gradients, generic copy.
- State coverage is missing across the app: loading, empty, error, offline, permission, disabled.
- Adaptive behavior is absent for screens that should support landscape/tablet/foldable.

If only one or two screens are weak and the system is otherwise coherent, recommend targeted modernization instead of full refactor.

### 4. Prioritize Surfaces

Prioritize by impact:

1. Broken layout or release blocker.
2. Main user workflow.
3. High-frequency navigation and settings.
4. Monetization/ad surfaces.
5. Onboarding and first-run.
6. Low-frequency detail screens.

### 5. Implement In Passes

Use this pass order:

1. Layout correctness: insets, bottom stack, IME, scroll reachability.
2. Structure: navigation, grouping, list/detail, forms, state placement.
3. Component consistency: local wrappers, row/card/button/text field patterns.
4. Visual hierarchy: type roles, contrast, primary action, metadata.
5. State design: loading, empty, error, offline, permission, disabled.
6. Adaptive behavior: compact, medium, expanded, landscape/foldable.
7. Polish: motion, expressive shape/color, microcopy, icon refinement.

### 6. If Refactoring, Plan By Layers

Do not start with visual restyling. Plan the refactor in layers:

1. Product IA and navigation map.
2. Theme and token system.
3. Shared scaffold and inset/bottom-stack policy.
4. Core components: app bars, bottom nav, rows, buttons, fields, cards, sheets, dialogs.
5. State components: loading, empty, error, offline, permission, disabled.
6. Core screen templates: list, detail, form, settings, dashboard, onboarding.
7. Screen-by-screen migration in priority order.
8. Regression and verification matrix.

## Modernization Decisions

### Keep

- Recognizable product identity.
- Existing tokens that are coherent and accessible.
- Components users already understand.
- Density that supports repeat use.

### Change

- Broken or duplicated inset handling.
- Inconsistent spacing scales.
- One-off colors and hard-coded styles.
- Repeated visual anti-patterns.
- State placeholders that do not support recovery.
- Stretched phone layouts on wider screens.

### Avoid

- Full redesign when targeted polish is enough.
- New color systems without auditing existing tokens.
- Global theme changes for a single screen.
- Making everything larger, rounder, and more spacious.
- Adding "premium" styling before fixing layout correctness.

## Output Shape

For app-wide analysis, return:

- Current UI diagnosis.
- Modernization recommendation: targeted polish, staged modernization, or full UI/UX refactor.
- Design-system inventory.
- Top 5 modernization opportunities.
- Broken layout risks.
- Priority screen list.
- Recommended pass order.
- Refactor plan if the app is below threshold.
- Specific files/components to inspect or change.
- Verification plan, including which checks require user-approved emulator/device screenshots.

## Checklist

- Did the plan preserve the existing app style where it works?
- Did it identify shared components before proposing new ones?
- Did it prioritize broken layout and state coverage before aesthetics?
- Did it separate local fixes from shared design-system changes?
- Did it include regression risks for neighboring screens?
- Did it avoid generic card/gradient/hero modernization?
- If quality is far below threshold, did it honestly recommend refactor instead of cosmetic polish?
