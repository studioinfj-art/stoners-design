# Matt D. Smith: interface craft and reusable systems

Use for product UI, visual hierarchy, forms, component design and system consistency.

## What the public material establishes

**Principles.** Smith's published IIDS framework connects typographic and grid discipline to digital behavior, inclusion and responsibility. It treats hierarchy and color as communication, motion as orientation, and precision as a property of repeated decisions. The useful inference is to diagnose the mechanism behind a weak screen before applying a style. [IIDS](https://www.shiftnudge.com/iids)

**Learning and critique.** Shift Nudge's public curriculum covers typography, layout, color, style, imagery, interface elements and tactics. It explicitly includes optical versus mathematical alignment, density, affordance, design systems, responsive work and review. Its published teaching structure connects an explanation, a principle and practice. This is evidence of the teaching framework, not access to the full lesson contents. [Public curriculum](https://www.shiftnudge.com/ui)

**Float Label.** In Smith's original project description, mobile forms create competing demands: permanently visible labels consume space, but placeholders disappear once a person types. His proposed interaction moves the field name above entered text, preserving identification in a compact form. This shows a concrete process: recognize a state-dependent problem, compare existing patterns, combine useful properties and demonstrate the transition. It does not establish that floating labels outperform persistent labels for every form. [Original project](https://dribbble.com/shots/1254439--GIF-Float-Label-Form-Interaction)

**Contrast.** The product presents color-pair contrast results directly and credits Smith for design alongside separate Figma and macOS developers. Its focused interaction is an example of putting a check near the work that requires it. A ratio alone does not validate an entire interface. [Use Contrast](https://usecontrast.com/)

**Flowkit.** The site exposes a vocabulary of connections, blocks, glyphs and annotations for Figma. It is a useful example of making recurring design communication reusable. As inspected on 17 September 2026, it is no longer sold; this skill does not depend on acquiring it. [Flowkit](https://useflowkit.com/)

## Applied workflow: our adaptation

1. State the screen's decision and successful next step. Arrange real content in that order before adjusting visual treatment.
2. Inspect four layers separately: information relationships, type hierarchy, layout relationships and interaction states. Find the layer causing the problem rather than changing all of them at once.
3. Establish a small set of useful type roles. Test the longest title, a realistic paragraph, numeric values and supporting labels. Distinguish prominence through a deliberate combination of size, weight, spacing and contrast.
4. Compare within-group spacing to between-group spacing. Check shared edges, baseline relationships and optical balance. An icon can need visual correction even when its bounding box is mathematically centered.
5. Give color semantic jobs. Separate emphasis, interaction, status and background roles. Verify actual color pairs with the relevant checker and target standard; do not trust appearance alone.
6. Resolve the component's relevant states before reusing it. Include focus, pressed, disabled, loading and error where the control requires them. Preserve useful labels through typing, autofill and validation.
7. Extract recurring choices into existing tokens and variants. Add a new token or variant only when it represents a recurring relationship or meaningful behavior. Avoid building a large speculative library for one screen.
8. Inspect the result at its intended size with realistic content, alternate viewport widths and longer strings. Record meaningful deviations rather than smoothing every screen into the same density.

## Design-system application

Use a component record containing purpose, anatomy, semantic token references, permitted variants, state behavior, content constraints and usage examples. For an existing library, map the requested pattern to the nearest existing component first. For a new library, prove the component on representative screens before promoting it.

Example: a material-selection dashboard needs scan-friendly comparison. Align numeric columns, distinguish selected rows from warnings, and preserve visible filter state. A larger card and extra shadow do not solve unclear comparison criteria. Show that the same tokens work for both the list and detail states.

## Critique questions and failure modes

- Can a viewer identify the main action without reading every label?
- Does the visual grouping match the meaning of the content?
- Are interactive elements recognizable without relying only on color?
- Does the empty or failed state retain enough context to continue?
- Does the component stay useful with long content and realistic data?

Avoid treating an arbitrary spacing increment, a particular neutral palette or a floating label as Smith's universal rule. Avoid polishing the default state while the input, error or responsive state remains unresolved. Record the actual defect, the principle, the proposed change and how it will be checked.
