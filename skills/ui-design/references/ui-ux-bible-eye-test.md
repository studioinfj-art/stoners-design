# UI/UX Bible: task-based eye test

## Source and scope

Adapted from the user-provided `UI_UX_Bible.pdf` (9 pages), reviewed as extracted text and rendered pages on 2026-09-20. Original source: `/Users/ashish/Downloads/UI_UX_Bible.pdf`. These notes are self-contained; the original file is not required at runtime.

The PDF uses simplified paired diagrams and illustrative product names. They are teaching examples, not live product audits, user research, or measured conversion results. Its practice prompts are optional exercises, not permission to change project files. Apply the relevant principles within the requested scope and the existing design system.

## Review method (pages 2 and 9)

First identify the screen's user, immediate task, primary action, and necessary information. Inspect the rendered screen at its intended size, then verify apparent problems against layout measurements and component tokens where available. Explain the mechanism behind a judgment rather than calling a screen clean, premium, or cheap.

For each material finding, record:

`Observed element -> principle -> likely task consequence -> smallest correction -> validation`

Distinguish visible facts from inferred effects. A screenshot can show competing emphasis; proving slower decisions or higher conversion needs behavioral evidence. Prefer a few consequential findings to an exhaustive list of aesthetic preferences. Keep review notes outside and below Figma frames.

## Seven visual checks (pages 3 to 6 and 9)

| Check | Inspect | Decision criterion |
| :--- | :--- | :--- |
| Hierarchy | Where attention lands first; competing search, banners, actions, and content | Establish priority from the task. Reduce competing emphasis before making the primary element larger. A dashboard may need multiple deliberate attention levels. |
| Spacing | Gaps within and between meaningful groups | Use smaller gaps for related content and larger gaps between groups. A consistent scale alone does not ensure meaningful grouping. Follow existing tokens instead of imposing an 8px grid. |
| Typography | Distinct roles and differences in size, weight, contrast, and line treatment | Make the role hierarchy legible. Remove unexplained near-duplicate styles without forcing an arbitrary font-size count. Keep necessary metadata readable. |
| Alignment | Shared label edges, text baselines, icon centers, trailing controls, and repeated rows | Check guides or bounds before correcting drift. Distinguish geometric alignment from optical alignment; differently shaped icons can need a small intentional offset. |
| Density | Information visible at once, scan paths, user expertise, and comparison needs | Preserve compact rows for repeated scanning or comparison when useful. Add space where it improves grouping or reading. More whitespace and larger cards are not automatically better. |
| Colour | Action emphasis, brand, status, warnings, and links competing for attention | Use colour for understandable roles. Restrain unnecessary competition while preserving meaningful status differences and non-colour cues. One accent is an option, not a universal rule. |
| Consistency | Relationships among button heights, radii, padding, icon sizes, type, and interaction states | Compare components with the same role and size variant. Reuse tokens and defined variants; do not normalize intentional destructive, secondary, compact, or icon-only treatments merely because they differ. |

The PDF's pixel values illustrate relationships, not prescribed tokens or accessibility thresholds. Validate readability, contrast, focus, and interaction targets against the actual platform requirements rather than using its diagrams as compliance evidence.

## Forms and process states (pages 6 and 7)

- Give fields persistent labels. Use spacing to reveal semantic groups; an evenly spaced vertical stack can hide the relationship between fields. Keep error guidance near the affected input and make the recovery action clear.
- For order tracking and other progress views, distinguish completed, current, and upcoming steps. Emphasize the current status enough to answer where the user is and what happens next. Keep completed and future information readable; fading is not a reason to hide necessary content or reduce contrast below requirements.
- Status emphasis is contextual. A critical error or necessary action may deserve greater prominence than a progress indicator. Do not apply the PDF's strongest-status rule to every screen unconditionally.
- Judge a sparse form against task completion: removing labels, estimates, help, or useful secondary information can harm usability even when the result looks simpler. Record the expected effect as a hypothesis until validated.

## Controlled comparisons (pages 2 to 7)

When a critique or teaching task benefits from a visual demonstration, compare the same screen and content with only one or two principles changed. State the changed variables and expected mechanism. Keep the original intact and place any intentionally degraded version in a separate exploratory copy. Do not create broken variants or screenshot collections as mandatory deliverables for ordinary design work.

This is a diagnostic comparison, not a randomized A/B experiment. Comparing unrelated apps cannot isolate the cause of a visual difference. The PDF's optional timed screenshot exercise trains recognition; it does not replace measurements, accessibility checks, or usability testing.

## Briefing and reviewing generated UI (page 8)

Before generation, specify the audience, device, realistic information volume, highest-priority information and actions, intended density, semantic colour roles, spacing system, and reusable component behavior. Use the project's existing tokens and constraints where available. If a decision is unknown, state the assumption rather than silently choosing a generic dashboard style.

After generation, apply the same seven checks plus relevant form and status checks. Translate each problem into a concrete design decision before prompting another revision. Technically correct output can still have poor hierarchy or inconsistent relationships; a more detailed prompt does not prove usability.

Example brief structure:

`For [user] on [device], support [task] with [realistic volume]. Prioritize [information/action]. Use [density] because [scan or comparison need], and follow [existing tokens/components]. Include [relevant states].`
