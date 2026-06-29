# Reference App Archetypes

Use this reference to learn from strong apps without copying them. These apps are pattern sources, not templates.

## Purpose

Extract reusable Android UX decisions:

- Why a screen structure works.
- When a component pattern fits.
- How density, hierarchy, navigation, and state design are handled.
- What to avoid when adapting the idea to another product.

## Pattern Sources

Use these as archetypes when relevant:

- Google Photos: media grid density, search, selection, bottom sheets, memory/detail transitions.
- Google Maps: layered controls, bottom sheets, map-plus-detail interaction, progressive disclosure.
- Google Calendar: time hierarchy, compact event density, adaptive navigation, creation flows.
- Google Keep: lightweight capture, color as organization, grid/list switching, empty states.
- Now in Android: Compose architecture, Material 3 theming, adaptive patterns, state-driven UI.
- Todoist: task lists, quick capture, priority, filters, calm productivity density.
- Toss: financial hierarchy, confident spacing, status clarity, progressive disclosure.
- Pocket Casts: media lists, playback controls, tabs, persistent player behavior.
- Gmail/Drive: search, lists, multi-select, adaptive navigation, dense information.
- Bitwarden: secure forms, grouped settings, low-drama utility UI.
- Notion/Obsidian/Joplin: document hierarchy, creation flows, navigation depth, offline-first state.
- ChatGPT/Claude/Gemini/Perplexity: conversational surfaces, input bars, source/result hierarchy.

## Rules

- Use references by task type, not by visual style.
- Borrow interaction architecture before visual styling.
- Prefer patterns that match the app's domain, frequency of use, and data density.
- Do not copy brand color, iconography, copy tone, layout signature, or distinctive visual identity.
- When a reference app conflicts with the current project, preserve the project.

## Examples

- A settings screen should learn from Bitwarden or Google apps: grouped rows, clear state, restrained surfaces.
- A photo picker should learn from Google Photos: dense grid, selection affordances, clear bottom action.
- A task app should learn from Todoist: quick capture, list density, filters, and visible completion state.
- A dashboard should learn from finance/productivity apps: units, time range, deltas, and semantic status color.

## Anti-Patterns

- "Make it like Toss" without defining the pattern being borrowed.
- Applying a media app layout to a utility tool.
- Copying Google app white space while ignoring its information architecture.
- Copying a modern AI chat input bar into screens that are not conversations.

## Checklist

- Did you name the pattern borrowed, not just the app?
- Did you explain why that pattern fits this product?
- Did you preserve the current app's tokens and components?
- Did you avoid copying brand identity?
