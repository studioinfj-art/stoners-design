# Pablo Stanley course fieldnotes

Source: Pablo Stanley, *Master Gorgeous UI Design Course* (Gumroad; refreshed page title: *Gorgeous UI General Course*), written material, full narration, sampled video visuals, and supporting resources reviewed on 2026-09-23 and 2026-09-24.

Evidence boundary: all 65 written lesson pages and full narration for all 54 videos were reviewed: 28 supplied English subtitle tracks and 26 local automatic transcripts. Timestamped visual samples spanning every video were inspected, 1,508 frames at 10, 20, or 30-second intervals. This is transcript-assisted review with sampled visuals, not uninterrupted playback or every-frame verification. All 93 pages of four PDFs were read and visually inspected. Seven Figma attachments reduce to two unique files: the typography workbook was inspected for lesson text, exercise structure, and its final reference image; the separate UI guide was imported and its seven colour pages read, with 69 colour lesson/example frames visually inspected. Typography coverage comes from the separate workbook; miscellaneous canvas objects and every duplicate typography frame were not exhaustively audited. External linked resources were not exhaustively reviewed. Automatic transcripts can mishear names and technical terms. The notes distinguish course observations from production synthesis; they do not claim complete mastery or compliance certification.

Review and continuation record: `/Users/ashish/Documents/Codex/2026-09-23/go-x20/outputs/course-review.md`. Keep private receipt URLs and temporary signed media URLs out of project deliverables and shared documentation.

Apply only the relevant guidance below. Preserve the project's existing system and explicit user requirements. Course examples illustrate choices; they do not establish universal sizes, component counts, regulatory compliance, or measured business outcomes.

## Typography as a relationship, not a size list

Written sources: lessons 3.1 through 3.8, with the eyewear exercise in 3.10.

When selecting type, compare real content at its intended rendered size. Inspect x-height, apertures, counters, stroke contrast, and glyph differentiation alongside the desired tone. A type classification or a large x-height alone does not prove legibility. Use more expressive display type where appropriate and test body text separately.

Start with a readable body role, derive a modest scale, then make optical adjustments in real components. The course demonstrates ratios such as 1.2, 1.25, and 1.333; choose a ratio to support information hierarchy, rather than making every size a compulsory mathematical result. Do not automatically shrink body text to 14px on mobile because the lesson uses that example.

For paragraph text, the course suggests roughly 1.4 to 1.6 line-height and 50 to 70 characters per line as starting experiments. Display headings may need tighter leading, around 1.1 to 1.3. These are contextual examples, not pass/fail criteria. Test actual font metrics, language, content, viewport, and enlargement. Avoid making a paragraph as wide as a nearby photograph merely to align their outer bounds.

Establish hierarchy with weight, spacing, placement, and contrast before adding more font sizes. Keep secondary text readable. A pricing card should let people identify the plan, cost, relevant benefits, and action in a sensible order; highlighting a recommendation must preserve clear access to alternatives.

Use a consistent reading edge within each group. The course favors left alignment for longer left-to-right passages and centered alignment for short focal copy. Explicit user Figma instructions take precedence: retain requested auto-width text and center pill labels within their containers. Do not silently override those requirements while applying general typography advice.

## Text and photography must survive content changes

Written sources: 3.7, 3.8, 8.4, and 8.9.

Choose images with usable negative space where text will appear. Preserve faces and meaningful subjects when cropping. Check the actual responsive crop, not only the full source image.

When text sits on images, compare a local gradient, a tint, an opaque surface, or relocating the text. Blur alone can leave insufficient contrast; a fixed tint percentage is not a readability guarantee. For changing imagery, validate bright, dark, and busy examples. If the treatment cannot work reliably, separate the text from the image.

Implementation synthesis: keep essential information readable before hover and with touch or keyboard input. Do not adopt the lesson's hover overlay example as the only route to readable content.

## Color is an allocation of attention

Written sources: 4.2 through 4.6.

Distinguish brand expression from semantic state. Spend strong saturation and contrast where the user needs to identify an important action; preserve quieter surfaces for content. A brand with several logo colors does not require every color in every product screen.

If a brand color does not work on a UI surface, derive a suitable UI tone and document the mapping. Assess foreground/background pairs in the actual component and state. Palette harmony alone does not establish readable contrast. The course's 60/30/10 balance and eight-color example are optional compositional starting points, not required quotas.

Reuse the existing non-color cue guidance for status, errors, links, and selection. Treat APCA discussion in lesson 4.1 as an invitation to investigate perceptual readability; verify current official accessibility requirements before making compliance claims. Do not replace required checks with a course claim or repeat its unsupported abandonment percentages.

## Composition and controlled exploration

Written sources: 5.2 through 5.6 and the written summaries of 8.2 through 8.9.

Make spacing express relationships: close within a meaningful group, more separation between groups. Similar styling should imply related behavior. Reserve stronger isolation for the focal item instead of making every item exceptional. Preserve task-appropriate information density.

For visual exploration, preserve the same product promise, content, and primary action while varying a meaningful dimension such as text/image placement, crop, grid rhythm, or overlap. Compare whether the intended reading order and action remain clear at smaller widths. The course's photo grid, overlapping containers, and bento examples are alternatives to evaluate, not defaults to inject into unrelated work.

Prefer content-bearing frames and layout containers over decorative rectangles as the structural foundation. Keep notes and rationale outside the design frame, below it, when working in the user's Figma files.

## Details from the full supplied narration

Narration sources: 3.3 through 3.8, 4.2 through 4.4, 4.6, and 8.2 through 8.9. These observations use full narration and timestamped visual samples.

- **Validate type styles on real text.** In 3.3 around 16:35, generated line-height is accidentally 120 pixels instead of the intended percentage. Inspect units as well as values. Separate paragraph spacing from line-height, and put a width constraint on the intended content container rather than duplicating it at every level. The practical lessons sometimes use 100% leading for large display copy; the earlier range is not a universal lower bound.
- **Use the crop and layout together.** The hero iterations change text placement to preserve faces and adjust the crop to rebalance visual weight. Check navigation, supporting copy, and the action as well as the headline. In 8.3 around 12:03, a gradient appears ineffective because the whole fill remains at 20% opacity. Inspect both stop opacity and fill opacity. A pleasing screenshot still needs actual contrast and responsive checks.
- **Make grouping unambiguous.** In 8.8 around 11:59, the label-to-field gap is deliberately smaller than the gap between fields. Preserve that relationship when helper text or errors appear. In the split form layout, a constrained form sits inside a flexible outer column; a wide viewport need not create excessively wide inputs.
- **Treat decorative overlap as a layout decision.** In 8.6 around 02:45, negative layout spacing needs both an opaque foreground surface and the appropriate stacking order before the overlap reads correctly. Verify smaller widths and meaningful content rather than copying a fixed negative gap everywhere.
- **Separate wrapping from responsive design.** In 8.7 around 05:15, minimum card widths prevent fill-sized children from shrinking indefinitely. Later, around 17:14, the lesson changes composition at a breakpoint rather than treating automatic wrap as a complete result. Test nested cards, text measure, height behavior, reading order, and the implemented layout. The photo-grid lesson also exposes fractional dimensions after scaling; recheck dimensions, gaps, and radii against the intended system.

Implementation synthesis: retain existing brand roles when exploring image-derived colors. Keep overlays or blend modes on decorative media when possible; do not recolor functional text or controls indiscriminately. The course's small desktop canvas is not proof of mobile readiness, and its full-height landing-page experiment does not justify clipping overflow or disabling necessary scrolling.

## What the demonstrations add

Sources: full narration of 3.1, 3.2, 3.9, 4.0 and 4.5; timestamped visual samples across typography, color, heroes and forms; all pages of the four composition PDFs. These are observations and project guidance, not validated outcome claims.

**Typography.** Compare glyph anatomy in real words, not just a specimen letter. Shape classification suggests a voice but does not determine suitability. The anatomy lesson and automatic transcripts contain occasional labels or spelling errors; do not turn them into a type glossary. In the hierarchy demonstration, moving a product name next to its description and price makes their relationship clearer without requiring a new font size. Visual H1 to H6 examples do not prescribe HTML heading levels: choose semantic levels from document structure. Alignment is consistent within a meaningful group; a page may deliberately combine a centered section heading with left-aligned cards.

**Separate four spacing decisions.** Container inset, spacing between groups, line-height, and letter-spacing solve different problems. Change the one responsible for the issue. Narrow a text column independently of the image above it when long lines are hard to scan. Large-heading negative tracking is an optical experiment for that typeface and size, not a global token. Typography variables can hold individual values, including family, while text styles bundle deliberate combinations; check the actual mobile mode rather than assuming a mode switch fixes all wrapping.

**Photography and responsive composition.** The photo-grid demonstration replaces a photograph after navigation loses contrast over it. Recheck small navigation labels as carefully as headline text. The bento demonstration shows text breaking badly when nested cells shrink; minimum sizes and a changed composition are required, not just automatic wrap. Preserve reading order and the primary action when rearranging a collage. The overlapping-container exercise needs a foreground surface and correct stacking order for its cutout effect. Check long copy and narrow screens before adopting the effect.

**Brand versus function.** The brand-color examples distinguish expressive marketing surfaces from a working UI. Let content dominate in image-heavy products, and reserve saturated brand treatments for deliberate emphasis. The color-semantics demonstration adds icons, words, and shape changes to clarify states; a palette alone is insufficient. A color-wheel scheme is an exploration tool, not a component contrast test. The color introduction's spoken description of accessibility levels is unreliable; use current official requirements for any compliance claim.

**Composition PDFs.** Similarity, proximity, and common region can reinforce or contradict each other. If a border encloses the wrong controls, fixing a small gap may not resolve the perceived grouping. Hierarchy is relative: reduce competing emphasis while retaining readable secondary content. Links and buttons should look actionable before hover; hover provides additional feedback. Nested Figma frames express content ownership and layout direction. Validate that hierarchy by adding, removing, and lengthening content, rather than treating auto layout as proof of responsiveness.

**Forms.** Keep labels visibly associated with their fields and supporting/error content. The instructional exercise briefly leaves an email placeholder in a password field and uses simplified password copy. Treat these as unfinished tutorial content, not a pattern to ship. Protect the bounded form area while the surrounding image column grows, and make decorative images optional at constrained widths.


**Composition foundation (5.1).** Scale, hierarchy, balance, contrast, and white space act together. Compare an element against its neighbors and the intended task, rather than judging its size in isolation. Consistent card treatment helps comparison; deliberate emphasis can direct attention. The lesson describes balance in terms of equal proportions, but do not turn this into a requirement for symmetry or equal emphasis everywhere. A strong focal point can coexist with an orderly composition. The examples illustrate visual reasoning, not measured ease, trust, or conversion.

## Additional checks from the Figma colour guide

Sources: the imported Create Gorgeous UI Guide, seven colour pages covering intro, contrast, semantics, hierarchy, harmony, brand application, and practice. All lesson text on these pages was read. The review ledger records visual coverage separately. The guidance below combines observed examples and explicit production corrections.

**Allocate colour by purpose.** The examples distinguish brand recognition, attention, status, content, interaction, and surfaces. Start with the roles the product needs, then test them in an actual screen. A restrained palette can keep content prominent, as illustrated by the Stripe, LinkedIn, and Spotify examples. It does not require making every action the same emphasis, withholding status colours, or imposing a fixed count of colours. A strong colour on every card and button weakens relative emphasis. Compare what a person must identify first, then check whether the visual weight supports it.

**Treat decorative and functional colour differently.** The semantics examples pair status colour with words and symbols, and make links visibly distinguishable. Preserve meaning when colour is unavailable. An illustrative heatmap is not measured eye-tracking evidence. A harmony wheel and the 60/30/10 example are exploration aids, not contrast tests or required area ratios. The guide's complementary-colour prose conflicts with its wheel illustration, and its pastel description repeats neon copy; do not reproduce the glossary uncritically.

**Correct the guide's contrast shortcuts.** For WCAG 2.2 AA, ordinary text and images of text generally need 4.5:1, with 3:1 for large text. Large means at least 18pt regular or 14pt bold, equivalent to 24 CSS px or approximately 18.67 CSS px. Do not copy the guide's 18px bold threshold or apply text requirements indiscriminately to every image. Check applicable exceptions and actual adjacent colours using the [W3C criterion](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), verified 2026-09-24. Passing this criterion alone does not establish overall conformance.

**Read APCA polarity correctly.** The guide incorrectly treats negative Lc as insufficient contrast. The sign indicates polarity: negative denotes light text on a dark background. Evaluate the foreground/background pair, magnitude, font size and weight using the chosen method's current guidance. A grey swatch does not have an intrinsic Lc independent of its background. Do not translate the guide's APCA badges into WCAG 2.2 conformance. See the [APCA implementation documentation](https://github.com/Myndex/apca-w3#string-theory), verified 2026-09-24.
