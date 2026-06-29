---
name: android-ui-design
description: Android UI and UX design guidance for building, reviewing, or polishing modern Android app screens in Jetpack Compose or XML Views. Use when Codex is asked to create, redesign, critique, or refine Android UI; preserve an existing project's visual language; avoid generic AI-looking layouts; apply current Android patterns such as adaptive layouts, edge-to-edge, predictive back, disciplined Material 3, controlled brand color systems, expressive motion, foldable/tablet support, accessibility, screen states, component behavior, spacing, typography, color, navigation, or perform a UI quality audit before or after implementation.
---

# Android UI Design

## Core Rule

Treat Android UI work as a design engine, not a style guide. First inherit the existing app's design language, then improve it with native Android patterns, adaptive layouts, edge-to-edge-safe structure, restrained visual hierarchy, complete states, and realistic density. Generate the screen, check it against rules, revise weak parts, then report the final review.

Read `instructions.md` first for the shared Codex/Claude operating rules. Then load only the reference files relevant to the task.

## Workflow

1. Inspect the existing project before proposing UI.
   - Identify Compose vs XML Views, design system wrappers, theme files, typography, colors, dimensions, navigation, and existing screens near the requested feature.
   - If the user provides screenshots or Figma exports, use them as primary style evidence.
   - Prefer project-local components and tokens over new styling.
   - For app-wide modernization, first build an app UI audit: screen inventory, design-system maturity, repeated components, broken layout risks, and highest-impact surfaces.
   - If the app is far below the quality bar, recommend staged or full UI/UX refactor instead of cosmetic polish.

2. Establish the style inheritance target.
   - Name the existing screen, component, or app family the new work should follow.
   - Preserve density, corner radius, elevation, icon style, typography scale, navigation placement, and state treatment unless there is a clear product reason to change them.
   - Use reference apps only as pattern sources; never copy a specific brand, layout, or visual identity.
   - Classify any UI drift by root cause: missing token, one-off implementation, conceptual mismatch, or broken layout contract.

3. Design the UX surface completely.
   - Cover normal, loading, empty, error, offline, permission, disabled, long-content, and small-screen states when applicable.
   - Define primary and secondary actions, destructive actions, back behavior, keyboard behavior, scrolling behavior, and accessibility labels.
   - Account for edge-to-edge, system bars, IME, predictive back, tablets, foldables, and landscape when the surface can be affected.

4. Implement narrowly.
   - Use the existing stack and conventions.
   - Avoid introducing new UI libraries, global themes, fonts, or color systems unless explicitly requested or already established.
   - Keep code changes scoped to the requested screens/components and nearby design-system additions.
   - For modernization work, improve in passes: layout correctness, hierarchy, density, components, states, then expressive polish.
   - Do not polish a screen that is not functionally complete or still has broken layout/state behavior.
   - When refactor is warranted, plan by layers: IA/navigation, theme/tokens, scaffold/insets, core components, state components, screen templates, then screen migration.

5. Review before finalizing.
   - Run the visual quality checklist.
   - Run the screen review engine and revise any category below the pass threshold.
   - Check dark mode, dynamic text, long localized strings, and mobile dimensions where feasible.
   - Do not launch Android emulators/devices or capture screenshots without explicit user approval. If approval is not available, reason through the state matrix and report visual verification as unverified risk.

## Reference Routing

- Generic anti-patterns: read `references/anti-ai-slop.md`.
- Reference app pattern extraction: read `references/reference-app-archetypes.md`.
- Rule writing model and rule database: read `references/rule-system.md` and relevant `rules/*.yaml`.
- Screen scoring and final review: read `references/screen-review-engine.md`.
- Current Android UI direction: read `references/modern-android-ui-trends.md`.
- Adaptive layouts, edge-to-edge, insets, and predictive back: read `references/adaptive-edge-to-edge.md`.
- AdMob implementation, adaptive bottom banners, interstitial placement, test IDs, lifecycle cleanup, and foldable-safe display checks: read `references/admob-ads.md` and `rules/admob.yaml`.
- Repeated layout failures such as AdMob/bottom navigation/IME/chat input overlap, header gaps, status bar overlap, or double insets: read `references/layout-failure-bible.md`, `references/admob-ads.md`, `rules/insets.yaml`, and `rules/admob.yaml`.
- Community-observed vibe-coding UI failures and visual verification gates: read `references/community-failure-patterns.md`.
- Existing app style inheritance: read `references/project-style-inheritance.md`.
- App-wide UI analysis, modernization, and polishing: read `references/app-ui-modernization.md`.
- Android polish workflow and drift triage: read `references/android-polish-playbook.md`.
- Technical UI audit scorecard and P0-P3 severity reporting: read `references/android-ui-audit-scorecard.md`.
- App color strategy, palette restraint, semantic colors, and tag/category color rules: read `references/color-system.md` and `rules/theming.yaml`.
- Curated starter palettes for restrained Android themes: read `references/palette-examples.md`.
- Final UI review: read `references/visual-quality-checklist.md`.
- Layout rhythm and density: read `references/spacing-and-density.md`.
- Android components: read `references/components.md`.
- Material 3 and expressive design: read `references/material3-expressive.md`.
- Navigation and UX flows: read `references/android-ux-patterns.md`.
- Jetpack Compose implementation: read `references/jetpack-compose.md`.
- XML Views implementation: read `references/xml-views.md`.
- Server or Claude injection: read `references/server-injection.md`.

## Reusable Assets

- `assets/ui-audit-template.md`: use for structured audits of an existing screen.
- `assets/app-modernization-plan-template.md`: use for app-wide UI modernization plans.
- `assets/screen-spec-template.md`: use for concrete screen specs before implementation.
- `assets/injection-manifest.json`: use as a server-side loading map for Claude/Codex style injection.
- `rules/*.yaml`: use as atomic rules when a task needs stricter consistency or automated checks.

## Helper Script

Use `scripts/scan_android_ui.py <project-root>` to quickly summarize Android UI files, themes, Compose usage, XML layouts, colors, dimensions, and likely component wrappers. Treat the output as a starting point, then inspect relevant files manually.

## Output Expectations

When designing, provide concrete screen structure, component choices, state handling, and implementation notes. When coding, make the UI feel native to the existing app and mention which local patterns were followed. When reviewing, lead with actionable issues and file or screen references.
