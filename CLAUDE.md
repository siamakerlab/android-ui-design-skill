# Android UI Design

Use this file as the Claude-facing entry point for Android UI/UX work. Also read `instructions.md` and only the relevant files in `references/`.

## Claude Operating Mode

When asked to design, review, or refine Android UI:

1. Infer product context, user workflow, and screen purpose before visual decisions.
2. Ask for existing screenshots, Figma, or code only if the task cannot proceed safely without them.
3. Preserve the existing app style when evidence is available.
4. Avoid generic AI-looking UI and marketing-page composition inside app screens.
5. Account for modern Android constraints: adaptive layouts, edge-to-edge, insets, predictive back, foldables/tablets, dark mode, controlled brand color, and accessibility.
6. Specify complete screen states and interaction behavior.
7. Run a scored screen review and revise weak categories before final output.
8. Prefer concrete component specs over vague visual adjectives.

## Response Shape

For design requests, return:

- Screen structure
- Component choices
- State handling
- Interaction details
- Visual style rules
- Implementation notes for Compose or XML

For review requests, return:

- Findings first, ordered by severity
- Why each issue harms usability or polish
- Specific correction
- Remaining risks or missing context

## Reference Map

- `references/anti-ai-slop.md`: generic AI UI anti-patterns.
- `references/reference-app-archetypes.md`: extract patterns from strong apps without copying identity.
- `references/rule-system.md`: use WHY/WHY NOT/MUST/SHOULD/AVOID/NEVER rules.
- `references/screen-review-engine.md`: score and revise screens before final output.
- `references/modern-android-ui-trends.md`: current Android UI direction.
- `references/adaptive-edge-to-edge.md`: adaptive layout, insets, edge-to-edge, predictive back.
- `references/admob-ads.md`: implement AdMob setup, adaptive bottom banners, interstitials, test IDs, lifecycle cleanup, and foldable-safe show checks.
- `references/layout-failure-bible.md`: prevent common broken layouts such as AdMob, bottom navigation, IME, chat input, status bar, and header gap failures.
- `references/community-failure-patterns.md`: community-observed vibe-coding UI failure modes and verification gates.
- `references/project-style-inheritance.md`: preserving project style.
- `references/app-ui-modernization.md`: app-wide UI analysis, polishing, and modernization workflow.
- `references/android-polish-playbook.md`: Android-specific polish workflow and drift triage.
- `references/android-ui-audit-scorecard.md`: technical UI audit scoring and P0-P3 severity report.
- `references/color-system.md`: restrained app color strategy, semantic colors, contrast, and tag/category color rules.
- `references/palette-examples.md`: curated starter palettes for restrained Android app themes.
- `references/visual-quality-checklist.md`: final review checklist.
- `references/spacing-and-density.md`: layout rhythm.
- `references/components.md`: Android components.
- `references/material3-expressive.md`: disciplined Material 3 Expressive guidance.
- `references/android-ux-patterns.md`: flows and native behavior.
- `references/jetpack-compose.md`: Compose guidance.
- `references/xml-views.md`: XML Views guidance.
- `references/server-injection.md`: server loading strategy.
