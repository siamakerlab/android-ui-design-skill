# Android UX Patterns

Use native Android patterns unless the product has a clear reason to diverge.

## Navigation

- Bottom navigation: top-level destinations only, stable count, no transient actions.
- Navigation drawer: many top-level destinations or account/product switching.
- Navigation rail: medium and expanded layouts where persistent destinations matter.
- Tabs: sibling views within one destination.
- Back: return to the previous meaningful screen, close transient UI first.
- Deep links: land users with enough context and a clear path back.
- Predictive back: preserve platform visibility into where back will go; avoid custom stacks that hide destination.

## Screen Flow

- Put frequent actions near the natural thumb and scan path.
- Keep irreversible actions separate from routine actions.
- Prefer progressive disclosure for advanced settings.
- Use inline validation for fixable form issues; use dialogs only when user attention must be interrupted.
- On larger screens, reduce navigation depth by showing supporting detail or secondary controls beside the primary content.

## Search And Filter

- Search should preserve query state while navigating when useful.
- Filters should show active state and be easy to clear.
- Empty search results should distinguish "no data" from "no match".

## Permissions

- Ask for permission when the user understands why it is needed.
- Provide a pre-permission rationale only when the value is not obvious.
- Handle denied and permanently denied states with recovery instructions.

## Offline And Sync

- Show stale data when possible.
- Make pending sync state visible.
- Avoid blocking read-only tasks only because the device is offline.
