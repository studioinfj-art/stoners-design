# Visual audit and critique

An audit requires the actual render. Code, prompts, or layer names cannot establish visual quality. Use an appropriate preview, screenshot, export, or native inspection. If none is available, report visual inspection as unverified.

## Audit loop

1. Identify the version, dimensions, pages or frames, relevant states, and available inspection methods in working notes.
2. At thumbnail scale, assess masses, style, and focal order. At intended size, read content and judge usability. At detail scale, inspect typography, joins, crops, edges, and artifacts.
3. Log each issue's location, visible evidence, consequence, and correction. Distinguish defects from stylistic preferences and unanswered questions.
4. Fix the largest cause first: message and composition, hierarchy, typography, spacing, colour, imagery, finish.
5. Re-render and inspect the change and dependent layouts. Fix regressions as well as the original problem.
6. Continue until there are zero detected issues in the inspected scope. If a missing font, asset, permission, renderer, or physical proof prevents a check, record the limitation instead of asserting a pass. If a problem survives repeated changes, reconsider the method or root cause rather than making endless cosmetic edits.

## Checks

| Area | Evidence to inspect |
|---|---|
| Brief | Correct message, required copy, assets, and brand invariants |
| Direction | Visual grammar beyond its most obvious motif |
| Hierarchy | Intended entry point; decoration does not obscure necessary content |
| Composition | Deliberate mass, spacing, alignments, crop, tension; no accidental tangencies |
| Type | Delivery-size readability, spelling, glyphs, line breaks, kerning, script handling |
| Colour | Actual text/control pairs checked where applicable; meaning not solely colour-dependent |
| Imagery | Clean edges, appropriate detail, coherent anatomy or intentional stylisation |
| Components | Optical centering, perceived icon size, balanced padding, clear states |
| Adaptation | Each requested format works independently, including narrow/dense cases |
| Export | Size, crop, fonts, transparency, resolution, file type, accurate editability claim |

For Figma, verify Auto width text, centering inside pills, and notes outside and below frames. Check that Ashish's proportional scaffold has been applied and optically resolved. Mathematical neatness does not excuse poor reading.

## Taste critique

Judge intent, coherence, distinctiveness, hierarchy/rhythm, craft, and fit. Explain the visible evidence instead of compressing these into an invented objective score.

Useful critique:

> The dotted background has similar contrast to the headline, so the title loses separation at thumbnail size. Reduce pattern contrast behind the title and retain the strongest dots around the image.

Avoid “too busy” without identifying competing focal points, weak grouping, excessive contrast changes, or insufficient reading space. Do not mistake intentional roughness, ornament, ambiguity, or asymmetry for defects merely because they differ from clean UI aesthetics.

If a score is requested, identify it as a qualitative rubric judgment and provide reasons. Do not infer conversion lift, accessibility certification, or user approval from aesthetic confidence.

## Delivery evidence

State what actually happened, for example: “Inspected the final 1080 × 1350 export at full size and thumbnail size; corrected headline spacing and image-edge artifacts; zero detected issues in those checks. Print proof not assessed.” This is an example, never a pre-filled claim. Keep it proportionate to the task.
