# Visual craft

These are operational heuristics unless a cited standard is identified. Start with the user's format and brand system. Apply only relevant sections.

## Composition and perceptual grouping

Map dominant masses before polishing details. Decide where attention enters, what holds it, and how it moves. Use size, value contrast, isolation, position, direction, and repetition together. Making every surrounding object louder will not strengthen a weak headline.

Use proximity to group related content, similarity to connect equivalent elements, and enclosure where a boundary contributes meaning. Check figure and ground: can the subject separate from its surroundings? See [Stephen Few's perception discussion](https://assets.interaction-design.org/literature/book/the-encyclopedia-of-human-computer-interaction-2nd-ed/data-visualization-for-human-perception). These principles help predict grouping; they do not establish one ideal composition.

Choose a column, modular, baseline, radial, or loose grid for the content. Establish alignments before making exceptions. Asymmetry needs counterweight through mass, contrast, distance, or empty space. Symmetry can communicate ceremony or stability. Neither is inherently superior.

Use Ashish's golden-ratio preference across initial composition, hierarchy, typography, and spacing. Seeds include a 1:1.618 division or approximate spacing values 8, 13, 21, 34, 55. Start type from a readable body size and try φ for major levels. These are candidates, not mandatory exact pixels. Interpolate intermediate roles and respect existing tokens. Do not force every margin or line height to grow by φ, shrink essential text to satisfy it, or claim a scientifically universal aesthetic advantage.

Resolve accidental tangencies: a contour almost touching a border, a line terminating against a letter, an uncertain crop. Separate clearly or overlap deliberately. Keep sufficient quiet area to distinguish important masses, even in dense work.

## Typography

Choose type by function and anatomy: width, x-height, contrast, terminals, counters, weight range, script coverage, and optical sizes. Verify actual availability and distribution rights where needed. Never assume a commercial font is installed.

Build hierarchy through clear differences in size, weight, position, spacing, or case. Another typeface is rarely the first fix for weak roles. Multiple families can work in intentional typographic collage; this is a contextual choice.

Preserve meaningful phrases in display line breaks. Judge line shape and rhythm rather than imposing one line-count limit on every heading. For Latin body text, roughly 45 to 75 characters per line is a useful trial, not a standard for every script or format. Read at the intended size and distance.

Inspect headline kerning, word spaces, widows, collisions, clipped accents, punctuation, missing glyphs, and fallback fonts. Do not apply Latin tracking or casing assumptions indiscriminately to other scripts. Match mixed-script text by perceived size and density. Use tabular figures for aligned numbers where supported.

Optical-size variants change construction for the intended scale. Hoefler&Co.'s [Didot guidance](https://www.typography.com/fonts/didot/how-to-use) illustrates why a delicate display cut should not simply be shrunk into body text. This is a principle, not a font purchase requirement.

In Figma, preserve Auto width text and intentional line breaks as requested. Center pill labels relative to the visible silhouette, accounting for icons. Preview long labels and all target frames. Responsive implementations should still wrap and support text enlargement.

## Colour

Assign roles before selecting swatches: ground, main foreground, support, accent, and semantic states. Establish value separation before tuning hue and saturation. Reserve the strongest chromatic contrast for a reason.

Inspect colour in its actual surroundings. Albers's [Interaction of Color](https://www.albersfoundation.org/alberses/teaching/interaction-of-color) supports contextual observation. Compare actual pairings instead of trusting isolated swatches or harmony formulas. Check saturation distribution, warm-cool relationships, and light-dark anchors.

Grayscale and colour-vision simulations are diagnostic tools, not proof of accessibility. For applicable digital content, calculate contrast using actual colours, including compositing and gradients:

- WCAG 2.2 AA: normal text at least 4.5:1; large text at least 3:1. Large means at least 18 pt regular or 14 pt bold, commonly 24 CSS px or about 18.67 CSS px. Consult the exceptions for logos, incidental content, and inactive controls. [W3C SC 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
- Necessary visual information for identifying controls and states, and meaningful graphics, generally needs 3:1 against adjacent colours, with specified exceptions. Every decorative border does not need this contrast. [W3C SC 1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)

Do not declare conformance from a screenshot alone or treat these two checks as a complete accessibility audit. For print, inspect a proof or disclose screen-only review. Do not promise ordinary process inks will reproduce luminous RGB colour.

## Imagery and material

Decide whether imagery explains, evokes, demonstrates, or interrupts. Crop around the subject's action and silhouette. Inspect relevant anatomy, product geometry, perspective, reflections, and generated text.

Make material behaviour coherent: similar surfaces should respond consistently to lighting; collage edges and depth should be intentional. Avoid accidental 3D shading in flat illustration or contradictory light in photography.

Texture should suggest material, process, age, or atmosphere. Check it at final size: halftones and fine lines may alias, disappear, or muddy text. Grain on every layer can flatten hierarchy. Controlled misregistration belongs to the concept, not accidentally to exact brand marks or essential copy.

Use supplied logos when available. Preserve required geometry, colours, and clear space. Do not regenerate exact identity assets merely to fit a style.

## Optical balance

Compare visible ink, silhouettes, and negative space rather than bounding boxes alone. Triangles, chevrons, rounded letters, and asymmetrical icons may need small optical adjustments. Position the entire icon-label group inside a pill.

Check apparent stroke weight, corner character, icon scale, nested corners, text padding, and gaps between unlike shapes. Equal dimensions do not guarantee equal perceived size. Fix local exceptions without weakening the whole component system.

## Finish for the medium

| Medium | Check |
|---|---|
| Poster or social | Thumbnail recognition, reading distance, crop, safe areas |
| Editorial or slides | Reading order, rhythm, tables, page transitions, captions, delivery conditions |
| Packaging or merchandise | Supplier dimensions or dieline, seams, substrate, print area, vector needs, available proof |
| Interface | Narrow/wide layouts, long content, zoom, states, focus, interactions through appropriate tools |
| Illustration | Silhouette, line weight, intentional perspective or distortion, clean edges |
| Motion | Key poses, legible holds, intentional timing, applicable reduced-motion treatment |

Inspect the actual export. A correct source can still produce clipping, font substitution, blur, or a wrong crop.
