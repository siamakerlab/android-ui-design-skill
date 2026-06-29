# Server Injection

Use this reference when injecting the skill into Claude, Codex, or another model through an operating server.

## Loading Strategy

Always inject a compact core:

- `instructions.md`
- `references/anti-ai-slop.md` summary or full file
- `references/modern-android-ui-trends.md` summary or full file
- `references/project-style-inheritance.md` summary or full file
- `references/visual-quality-checklist.md` summary or full file
- `references/screen-review-engine.md` summary or full file

Conditionally inject:

- Pattern extraction task: `references/reference-app-archetypes.md`
- App-wide UI analysis, modernization, polishing, or "make it premium/current" task: `references/app-ui-modernization.md`, `assets/app-modernization-plan-template.md`
- Polish task: `references/android-polish-playbook.md`
- Technical UI audit task: `references/android-ui-audit-scorecard.md`, `assets/ui-audit-template.md`
- Color, theme, palette, tag colors, chart colors, or dynamic color task: `references/color-system.md`, `references/palette-examples.md`, `rules/theming.yaml`
- Rule-heavy review or automation task: `references/rule-system.md`, relevant `rules/*.yaml`
- Final screen scoring task: `references/screen-review-engine.md`, `assets/ui-audit-template.md`
- Compose task: `references/jetpack-compose.md`
- XML task: `references/xml-views.md`
- Current UI modernization task: `references/modern-android-ui-trends.md`, `references/material3-expressive.md`
- Android 15+, tablet, foldable, navigation, or layout task: `references/adaptive-edge-to-edge.md`
- AdMob implementation, adaptive banner, interstitial, ad ID, or ad lifecycle task: `references/admob-ads.md`, `rules/admob.yaml`, `references/layout-failure-bible.md`, `rules/insets.yaml`
- AdMob overlap, bottom navigation, sticky bottom actions, chat input, soft keyboard, header gap, status bar overlap, or unexplained bottom gap task: `references/layout-failure-bible.md`, `references/admob-ads.md`, `rules/insets.yaml`, `rules/admob.yaml`
- Vibe-coding UI iteration, repeated failed fixes, or "AI broke the UI" task: `references/community-failure-patterns.md`
- Component or visual polish task: `references/components.md`, `references/spacing-and-density.md`
- Flow or navigation task: `references/android-ux-patterns.md`
- Review task: `assets/ui-audit-template.md`
- New screen spec task: `assets/screen-spec-template.md`

## Prompt Contract

The server should pass the model:

- User request.
- Available project evidence: file tree, relevant UI files, screenshots, or Figma summaries.
- The compact core instructions.
- Only relevant detailed references.

Avoid injecting every reference for every request. Long always-on prompts reduce adherence and make project-specific evidence easier to miss.

## Runtime Notes

- For Codex, emphasize file inspection, local components, and narrow code edits.
- For Claude, emphasize design critique, screen specs, state coverage, and concise implementation guidance.
- For both, require explicit mention of inherited project patterns when evidence exists.
