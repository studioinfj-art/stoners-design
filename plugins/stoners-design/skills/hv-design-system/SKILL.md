---
name: hv-design-system
description: HVDesignSystem guidance for designing, reviewing, documenting, or updating the HV vet clinic patient dashboard design system, SOAP note entry, AI Summary, vitals, quick actions, patient records, or customization controls. Use when the user says HVDesignSystem, HV design system, vet clinic dashboard, patient dashboard UX/UI, SOAP note flow, low cognitive load for vets, liquid glass UI, or asks to keep new Figma work consistent with the locked HV Patient Dashboard DS v1.
---

# HVDesignSystem

Use this skill to keep HV patient-dashboard work consistent with the locked Figma design system. The system is vet-first: show only what moves the visit forward, while keeping client/admin customization powerful but lower on the page.

Source of truth:
- Figma file: `JgehQkIMb5zaMljVWcx4KY`
- Locked design-system page: `Locked HV Patient Dashboard DS v1`, root node `194:3`
- Current dashboard reference screen: node `127:547`
- Full token and component reference: read `references/hv-patient-dashboard-v1.md` when making design decisions or writing Figma updates.

## Core Rules

1. Keep the vet's main view simple.
   Show patient, owner, today's priority, SOAP, AI Summary, vitals, and five quick actions first.

2. Put deeper information lower on the page.
   Alerts, timeline, records, files, billing, and customization can be available, but should not compete with the main exam flow.

3. Give admins control without adding cognitive load for vets.
   Customization controls belong below the clinical view or behind a clear Customize action.

4. Use the premium visual language carefully.
   Use liquid glass for CTAs, active focus areas, and important panels. Do not apply it to every section.

5. Use calm clinic colors.
   Default to soft page blue, white/glass surfaces, clinical blue for primary actions, teal for AI/healthy support, amber for missing information, red only for true alerts.

6. Use Material-style icons.
   Prefer Material Symbols Rounded or Material 3-style vector icons. Do not use text labels as icon substitutes in final UI.

## Figma Workflow

When editing Figma:
- Load the Figma write skill before any `use_figma` call.
- Inspect the existing file first, especially node `194:3` and node `127:547`.
- Do not edit the locked v1 page unless the user explicitly asks to update the design system itself.
- If the product direction changes, duplicate the v1 page and create a v2 instead of silently rewriting the locked source.
- Keep generated frames named clearly with the `HV DS v1` or `HV` prefix.
- After writing, verify with a screenshot and fix clipping, overlap, crowded copy, or broken icon rendering.

## Review Checklist

Use this before finalizing any HV dashboard work:

- Is SOAP clearly primary without being oversized?
- Is AI Summary prominent but secondary to SOAP?
- Are only five quick actions visible by default?
- Can the vet understand the next action in under 5 seconds?
- Are customization controls present but visually separated from the exam flow?
- Are status states shown with icon, text, and color, not color alone?
- Is the page scrollable when needed instead of forcing everything into one cramped viewport?
- Are typography levels limited to primary, secondary, tertiary, body, label, and button?
- Are glass effects used selectively and with enough contrast?
- Are all icon samples real icons or clean vectors?
