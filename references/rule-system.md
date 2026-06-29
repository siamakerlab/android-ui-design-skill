# Rule System

Use this reference when writing new guidance, reviewing a screen deeply, or extending the skill. The goal is to make Android UI decisions explainable and repeatable, not just tasteful.

## Rule Shape

Use this order for durable rules:

1. `WHY`: the user or product reason.
2. `WHY NOT`: the failure mode when the rule is ignored.
3. `MUST`: non-negotiable requirements.
4. `SHOULD`: strong defaults that can be overridden with a reason.
5. `AVOID`: patterns that are usually wrong.
6. `NEVER`: patterns that should be rejected.
7. `COMPOSE`: implementation guidance for Jetpack Compose.
8. `EXAMPLES`: short examples of correct use.
9. `CHECKLIST`: final verification items.

Do not write rules as taste statements. Tie every rule to scan speed, hierarchy, accessibility, platform fit, implementation stability, or project consistency.

## Atomic Rules

Use `rules/*.yaml` as the durable rule database. Keep each rule small enough to test mentally:

- One decision per rule.
- One category per rule.
- Include severity: `must`, `should`, `avoid`, or `never`.
- Include a short rationale.
- Include Compose notes only when implementation details matter.

## Conflict Resolution

Apply rules in this order:

1. User's explicit product requirement.
2. Existing project design system and shipped screens.
3. Android platform behavior and accessibility.
4. This skill's rule database.
5. General visual taste.

If rules conflict, preserve the user's workflow and existing app consistency first.

## Documentation Pattern

New reference documents should follow this structure when practical:

- Purpose
- References
- Rules
- Compose
- Examples
- Anti-patterns
- Checklist

Existing shorter documents do not need to be rewritten only for structure; use this pattern for new substantial additions.
