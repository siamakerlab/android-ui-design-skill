# Palette Examples

Use these as starter palettes for Android app themes. Do not apply them blindly. First inherit project colors; use a palette only when creating a new visual system or replacing a clearly weak color system.

## Contents

- Basis
- Roles
- 10 Starter Palettes
- Usage Rules

## Basis

These palettes follow:

- Role-based color systems: primary, accent, text, surface, semantic status colors.
- Restrained app chrome: mostly neutral surfaces, one main brand/accent hue, small amounts of status/functional color.
- Contrast-first selection: primary-on-surface and text-on-surface should be readable before polish.
- Dynamic color is not the default; these are stable project palettes.

## Roles

Each palette uses:

- `primary`: main brand, primary action, selected state.
- `accent`: small highlights, focus, low-risk emphasis.
- `text`: primary text on light surface.
- `surface`: main background.
- `error`, `warning`, `success`, `info`: semantic colors.

Use tinted containers derived from these colors only when needed. Avoid making every card a tinted surface.

## 10 Starter Palettes

### 1. Deep Teal Graphite

Good for utility, analytics, privacy, productivity.

```text
primary: #0F766E
accent:  #14B8A6
text:    #111827
surface: #F8FAFC
error:   #EF4444
warning: #F59E0B
success: #10B981
info:    #2563EB
```

### 2. Indigo Slate

Good for productivity, notes, AI tools, developer utilities.

```text
primary: #4F46E5
accent:  #818CF8
text:    #111827
surface: #F9FAFB
error:   #DC2626
warning: #D97706
success: #059669
info:    #0284C7
```

### 3. Forest Sage

Good for health, habit, nature, calm personal tools.

```text
primary: #2F6F4E
accent:  #7BAE7F
text:    #172016
surface: #F7FAF6
error:   #B91C1C
warning: #B45309
success: #15803D
info:    #2563EB
```

### 4. Ocean Steel

Good for monitoring, weather, navigation, technical dashboards.

```text
primary: #0E7490
accent:  #38BDF8
text:    #0F172A
surface: #F8FAFC
error:   #E11D48
warning: #EA580C
success: #16A34A
info:    #2563EB
```

### 5. Plum Graphite

Good for creative tools, premium consumer apps, writing tools.

```text
primary: #7C3AED
accent:  #A78BFA
text:    #18181B
surface: #FAFAFA
error:   #DC2626
warning: #D97706
success: #059669
info:    #0284C7
```

### 6. Clay Neutral

Good for lifestyle, journaling, recipe, family, local utility apps. Use carefully; avoid beige-heavy AI default screens.

```text
primary: #B45309
accent:  #D97706
text:    #1C1917
surface: #FFFBF7
error:   #DC2626
warning: #CA8A04
success: #15803D
info:    #2563EB
```

### 7. Midnight Mint

Good for dark-first tools, security, terminal-like utilities, focused work.

```text
primary: #14B8A6
accent:  #5EEAD4
text:    #F8FAFC
surface: #020617
error:   #F43F5E
warning: #F59E0B
success: #22C55E
info:    #38BDF8
```

Use dark on-primary text such as `#020617` on bright mint buttons.

### 8. Rosewood Slate

Good for personal finance, period/health, focused consumer apps. Use accent sparingly.

```text
primary: #BE123C
accent:  #FB7185
text:    #1F2937
surface: #FFF7F9
error:   #DC2626
warning: #D97706
success: #059669
info:    #2563EB
```

### 9. Moss Charcoal

Good for outdoor, focus, reading, battery/device utilities.

```text
primary: #4D7C0F
accent:  #84CC16
text:    #1A2E05
surface: #FAFAF7
error:   #B91C1C
warning: #B45309
success: #15803D
info:    #2563EB
```

### 10. Cobalt Neutral

Good for broad utility, document, scanner, calculator, and business apps.

```text
primary: #2563EB
accent:  #60A5FA
text:    #111827
surface: #F8FAFC
error:   #DC2626
warning: #D97706
success: #059669
info:    #0891B2
```

## Usage Rules

- Pick one palette and adapt it to existing project tokens.
- Do not mix colors from several palettes unless building charts/tags.
- Use `primary` for primary action and selected state, not every icon.
- Use `accent` sparingly for focus or small emphasis.
- Use semantic colors only for their semantic meaning.
- Derive containers as subtle tints; keep main surfaces neutral.
- Test light/dark contrast before implementation.
- For tag/category colors, create a separate functional palette and avoid conflicting with primary/error colors.
