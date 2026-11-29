# Design Campus: safe theme changes

Reviewed 12 November 2026 through full Hindi automatic captions. The short-video demonstrations were not visually reviewed during this pass. Current Figma documentation was checked independently. Treat narratives about minutes saved and zero bugs as illustrative anecdotes.

## Separate identical values with different jobs

In [Primitive versus Semantic](https://www.youtube.com/shorts/6FMpKWvSk0E), a brand replacement unintentionally changes a failure banner. [Semantic colors](https://www.youtube.com/shorts/hOc_lpX3X1E) extends the example to seasonal theming. Their practical lesson is to map by role before bulk replacement, even when brand, success and warning currently share a hue.

Rebrand exercise: change only the brand alias; inspect primary actions, links, selected navigation, success, warning, failure, disabled content and focus indicators. Verify that status meaning remains correct, labels/icons still communicate it, and foreground/background pairs still pass their applicable contrast requirements. Restore the base theme and compare again. A passing alias graph alone is insufficient.

## A variable must be bound to matter

[Variables setup](https://www.youtube.com/shorts/zimPNuBZmp0) and [light/dark mode](https://www.youtube.com/shorts/BkZUac3c00w) distinguish creating named values from applying them to layers. Trace a rendered property through its semantic token, primitive and resolved mode. Check fills, strokes, text and effects, including nested instances with explicit mode overrides. Reuse a semantic role across layers; do not interpret the narration as requiring one new variable per layer.

Scoping declutters pickers. It does not enforce all bindings through APIs, as [Figma's variable types documentation](https://developers.figma.com/docs/rest-api/variables-types/) explains. Audit actual bindings rather than treating a hidden primitive as impossible to use.

Figma variables do not by themselves update production web, Android or iOS apps. Confirm the project's token export/sync, consumers, build and release path before claiming cross-platform propagation. [Figma's variables guide](https://help.figma.com/hc/en-us/articles/15339657135383-Guide-to-variables-in-Figma) describes API-based sync workflows; their existence does not prove that a project has configured one.

## Palette and opacity cautions

[Color-system lesson](https://www.youtube.com/shorts/cJh0Z6n5hIk) uses numbered ramps. Keep the project's own convention; a step called `500` has no guaranteed luminance or contrast. Generate only useful roles, not a mandatory ten-step ramp. Measure each relevant pair rather than assuming the next darker step fixes it.

[Opacity aliases](https://www.youtube.com/shorts/nD2REVs7caE) demonstrate deriving translucent colors from a shared base. [Figma confirms](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes) that aliases can retain separate opacity and number variables can control it. Use this when transparency is intended. A transparent ramp is background-dependent and does not replace opaque semantic colors by default. Recheck composited colors on every intended surface and mode.
