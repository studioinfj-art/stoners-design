# Instagram design fieldnotes

Reviewed 2026-09-19; evidence updated 2026-09-21 in Safari. Sources: Rajat Patel (@designwithrajatpatel) and Rajan Dube (@rajanthedube).

Evidence boundary: these notes paraphrase readable captions, including profile-grid excerpts. The font-selection full caption and all six visual slides were reviewed on 2026-09-21. A video player was exposed on its cover; its temporal content and audio remain unreviewed. Other sources below retain grid-caption-only depth. Reel audio and comment-to-DM resources are not claimed as reviewed. Treat the creator's advice as a contextual heuristic, not causal evidence or a universal rule. The application checks below are our synthesis. Preserve user intent, accessibility, and existing task constraints.

## Optimistic updates need a recovery model

[Rajat: optimistic UI](https://www.instagram.com/designwithrajatpatel/reel/DcNtszPqERn/) describes immediate local feedback for actions likely to succeed with low failure risk.

Application: distinguish local acknowledgement from confirmed server success. Define pending, confirmed, failed, retry, and rollback behavior before implementing the optimistic transition. Preserve the user's input when recovery is possible. Use confirmed completion for irreversible or high-consequence actions rather than implying success early. This recovery specification is our application of the caption's risk condition.

## Evaluate typography in the actual product

[Rajan: alternatives to Inter](https://www.instagram.com/rajanthedube/p/Dcyo3jxmOvU/) lists small-size readability, weight range, product personality, numbers and controls, long text, and language support.

Application: compare candidate fonts on the product's real text and states, including dense numbers and required scripts. A specimen or attractive hero screen is insufficient. Do not replace the existing font merely for novelty. The six visual slides were read through the final slide, where the Next control disappeared. The font lists add candidates, not new selection criteria, so they are not adopted wholesale. Exact family names, availability and license rights were not verified. The cover's video/audio remains pending.

## Do not encode meaning only in color

[Rajat: visual accessibility](https://www.instagram.com/designwithrajatpatel/reel/Dcfl7WIKO1Q/) warns that color-only meaning can exclude people with different visual abilities.

Application: pair state color with text, shape, iconography, and accessible semantics as appropriate. Check comprehension without color, and use current platform and accessibility guidance for exact requirements. A creator's caption is not a compliance test.

## Specify layout behavior

[Rajat: responsive reasoning](https://www.instagram.com/designwithrajatpatel/reel/DbnAgbaKrjj/) treats responsiveness as layout logic and constraints.

Application: define what wraps, reorders, grows, collapses, and overflows. Check intermediate widths and long/localized content, not only two polished breakpoint screenshots.
