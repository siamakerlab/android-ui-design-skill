# Android UI Audit Scorecard

Use this reference for technical UI audits. This is stricter than a design critique: it scores measurable or inspectable implementation quality and reports prioritized findings.

## Contents

- Audit Dimensions
- Health Score
- Severity
- Report Shape
- Rules

## Audit Dimensions

Score each dimension from 0 to 4.

### 1. Accessibility

Check text/icon contrast, content descriptions, decorative semantics, touch targets, focus order, keyboard/IME behavior, dynamic text, and localization resilience.

### 2. Layout Correctness

Check status bar/top inset, bottom navigation/ad/sticky action/chat input stack, keyboard open/closed behavior, scroll reachability, state layout stability, and adaptive behavior.

### 3. Theming

Check token usage, dark mode, restrained brand palette, color role clarity, dynamic color avoidance/safety, semantic status colors, functional tag/chart colors, and shape/elevation consistency.

### 4. Component Consistency

Check shared component reuse, consistent button/text field/row/card/sheet/dialog vocabulary, interaction states, and justified one-off implementations.

### 5. Performance And Jank Risk

Check expensive recomposition, layout churn, missing lazy-list keys, image/media layout jumps, and motion that animates layout-heavy properties.

### 6. Adaptive Readiness

Check compact, medium, expanded, tablet, foldable, and landscape behavior. The UI should not merely stretch phone layouts.

### 7. AI Anti-Patterns

Check card overuse, hero sections inside app workflows, gradient/glass/neon decoration, over-rounding, generic SaaS/dashboard drift, and low-density utility screens.

## Health Score

Report:

```text
Android UI Audit Health
- Accessibility: ?/4
- Layout Correctness: ?/4
- Theming: ?/4
- Component Consistency: ?/4
- Performance/Jank Risk: ?/4
- Adaptive Readiness: ?/4
- AI Anti-Patterns: ?/4
- Total: ??/28
```

Rating bands:

- 25-28: excellent.
- 21-24: good.
- 16-20: acceptable with significant work.
- 9-15: poor; prioritize stabilization.
- 0-8: critical.

Refactor guidance:

- 21-28: targeted polish or focused modernization is usually enough.
- 16-20: staged modernization; refactor weak systems only.
- 9-15: recommend app-wide UI/UX refactor plan unless the scope is intentionally MVP.
- 0-8: full stabilization and UI/UX refactor plan; do not present cosmetic polish as sufficient.

## Severity

Tag every finding:

- P0 Blocking: prevents task completion, hides content/actions, crashes, or makes a screen unusable.
- P1 Major: serious usability, accessibility, layout, or consistency issue before release.
- P2 Minor: visible defect or friction with workaround.
- P3 Polish: detail improvement that does not block use.

## Report Shape

Lead with findings:

```text
Findings
- [P0] Issue:
  Location:
  Impact:
  Fix:

Audit Health:
...

Positive Findings:
...

Recommended Pass Order:
1. Stabilize layout.
2. Normalize components/tokens.
3. Polish hierarchy/states.
```

If the score is below 16/28, include:

```text
Refactor Recommendation:
- Decision: Full UI/UX refactor recommended
- Reason:
- Preserve:
- Replace:
- First migration slice:
- Verification gates:
```

## Rules

- Do not report generic issues without impact.
- Do not bury P0/P1 findings under polish suggestions.
- Mention positive findings so good patterns can be reused.
- If the score is below the refactor threshold, clearly say that polish alone is insufficient.
- If emulator/device visual verification was not approved, mark layout scores as code/static-review based.
