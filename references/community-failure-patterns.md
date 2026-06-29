# Community Failure Patterns

Use this reference when vibe-coding, iterating with AI tools, or reviewing UI produced by an agent. These patterns are distilled from recurring community complaints and Android developer discussions; treat them as risk checks, not as universal truths.

## Contents

- Purpose
- Community-Observed Failure Modes
- Visual Verification Gate
- Fix Strategy
- Anti-Patterns

## Purpose

Prevent the failures that happen after the first "looks okay" generation:

- The AI fixes one layout bug and breaks another screen.
- The UI looks acceptable in one screenshot but fails with keyboard, ads, navigation, or long text.
- The app keeps drifting toward generic SaaS/card UI.
- The model claims a fix without verifying the actual visual state.
- Prompt loops accumulate patches instead of simplifying the layout contract.

## Community-Observed Failure Modes

### 1. One-Shot UI Looks Okay, Real States Break

Why it happens:

- The agent validates only the default state.
- Keyboard-open, ad-hidden, snackbar, empty, error, and long-list states are not rendered.

Rules:

- Do not call UI done until the risky states are checked.
- If a screen contains input, verify keyboard-open behavior.
- If a screen contains ads, verify ad visible and ad absent.
- If a screen contains bottom navigation, verify the last scroll item is reachable.

### 2. Infinite Patch Loop

Why it happens:

- The agent keeps adding padding, spacers, or modifiers without identifying inset ownership.
- Each fix masks the previous issue and creates another gap or overlap.

Rules:

- After two failed visual fixes, stop patching and rewrite the layout ownership model.
- Remove redundant padding before adding new padding.
- Prefer one measured bottom stack over scattered spacers.

### 3. Context Drift Breaks Existing UI

Why it happens:

- The agent edits global theme, Scaffold, navigation, or shared components to fix a single screen.
- The agent forgets the original project style after several iterations.

Rules:

- For local UI bugs, prefer local layout fixes over global design-system changes.
- Before touching shared components, list all likely affected screens.
- Re-check one neighboring screen after changing a shared scaffold, bottom bar, app bar, or theme token.

### 4. Keyboard Handling By Guesswork

Why it happens:

- Agents mix `adjustResize`, `imePadding`, manual keyboard detection, fixed spacers, and nested Scaffolds.
- Chat inputs and LazyColumn content padding are handled separately.

Rules:

- Prefer platform insets over keyboard visibility hacks.
- Assign one IME owner.
- For chat screens, the message list reserves input height; the input moves above IME.
- Avoid "detect keyboard open" unless the product truly needs state-specific behavior beyond layout.

### 5. Generic SaaS/Card Drift

Why it happens:

- The agent reaches for dashboard cards, gradients, large radius, and marketing copy as a default polish move.

Rules:

- Re-read `anti-ai-slop.md` after any redesign request.
- For utility apps, put the actual tool or list first.
- For settings, use grouped rows.
- For dashboards, prove each card carries a decision, unit, and time range.

### 6. Mobile Reality Not Tested

Why it happens:

- The generated UI is judged from code or desktop preview.
- Gesture navigation, three-button navigation, font scale, and rotation are ignored.

Rules:

- Android emulator/device execution and agent-captured app screenshots require explicit user approval. User-provided screenshots may be inspected without additional approval.
- When approval is granted and tooling is available, inspect at least one real emulator/device screenshot for risky layout work.
- When approval is not granted, perform static/code/state reasoning and state that visual verification was not executed.
- For layout fixes, check both top and bottom edges of the screenshot.
- For scroll screens, verify the first and last meaningful content are visible/reachable.

## Visual Verification Gate

For any UI task involving layout, navigation, ads, forms, or chat, final review must answer:

- What is the top inset owner?
- What is the bottom stack order?
- What moves when the keyboard opens?
- What happens when an ad is absent?
- What happens to the last list item?
- What neighboring screen might be affected?
- Was the actual rendered UI inspected through user-provided screenshots, user-approved emulator/device screenshot verification, or only the code?

If any answer is unknown, report it as a remaining risk and do not claim the layout is visually verified. If user approval for emulator/device/screenshot verification is missing, explicitly say so.

## Fix Strategy

Use this order:

1. Reproduce or reason through the exact state that breaks.
2. Identify layout owners: top inset, bottom stack, IME, scroll content, snackbar.
3. Remove duplicate padding/spacers.
4. Implement the smallest layout-contract fix.
5. Verify risky states by static reasoning, previews, or user-approved emulator/device screenshots.
6. Only then polish visual style.

## Anti-Patterns

- "Add more bottom padding" without identifying which element caused the overlap.
- "Use a fixed 50dp banner spacer" for adaptive ads.
- "Detect keyboard open" for layout that should be inset-driven.
- Changing global theme or shared Scaffold for one screen without checking other screens.
- Claiming the UI is visually verified without user-approved screenshot/emulator evidence or explicit state reasoning.
