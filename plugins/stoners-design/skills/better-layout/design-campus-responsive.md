# Design Campus: responsive behavior

Reviewed 12 November 2026 through full Hindi automatic captions, sampled long-video frames and official documentation. Sources: [Auto Layout](https://www.youtube.com/watch?v=Ukyii8w8xUI), [Constraints](https://www.youtube.com/watch?v=Djmn0se17mQ), [Breakpoints](https://www.youtube.com/watch?v=pkx2_CeFa4k), [minimum width](https://www.youtube.com/shorts/sdDFcFED-os), and [minimum/maximum width](https://www.youtube.com/shorts/TGVjBI6voHg). The following is an application workflow, not a reproduction of the tutorials.

## Diagnose the kind of behavior

Ask separately:

1. Should content determine this dimension, consume available space, or keep a deliberate size?
2. Must the layer preserve a relationship to a parent edge or center?
3. Is available space so restricted that the composition must change?

Use Auto Layout sizing for the first, constraints for the second where applicable, and an explicit responsive layout decision for the third. Do not stretch the desktop composition indefinitely. In nested layouts, write a reason for each wrapper: for example, a vertical card containing a horizontal identity row and a vertical text stack. Remove wrappers without a layout responsibility.

Gap changes sibling separation; padding changes clearance from the container; alignment changes position. Diagnose which is wrong before altering values. Preserve project spacing tokens and judge alignment optically.

## Find the actual failure boundary

The [breakpoint lesson, 3:35–9:00](https://www.youtube.com/watch?v=pkx2_CeFa4k&t=215s) covers oversized desktop chrome, sidebar pressure, tables, grids, navigation, forms and overly wide content. Use its viewport numbers as sample probes, not universal breakpoints or validated audience statistics. Choose supported widths from product evidence and include available height, browser chrome and zoom.

Resize continuously, then test just above and below each structural transition. Use realistic long names, amounts, translations and optional content. Record whether each region wraps, collapses, moves, becomes scrollable or gains a detail panel. Any hidden content still needs a discoverable route.

For tables, rank columns by the task and retain access to complete values. Hover alone is insufficient for touch and keyboard users. For compact navigation, hiding search or labels needs a discoverability check. For forms, field widths should reflect input needs without making editing or validation messages unusable.

## Prevent misleading fixes

- A minimum width can prevent internal collapse but overflow a narrower parent. Test the parent below that minimum; choose a smaller layout, bounded fallback or intentional scrolling. Neither `450` nor `645` from a demonstration is a reusable default.
- Maximum widths restrain reading measure; extra space can support more task-relevant content where justified.
- In Figma Design, a manually selected variable mode is not proof of automatic breakpoint switching in shipped code.
- Use auto-width text where the design system calls for it. If a reusable text role needs responsive wrapping that conflicts with it, surface the conflict rather than silently changing text sizing or claiming a manually broken line is responsive.

[Figma's current Auto Layout guide](https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma) allows an overlapping child to **Ignore auto layout**, with constraints. Therefore, overlapping heroes do not categorically prohibit Auto Layout. The guide also distinguishes grid from wrapping flow and notes that Fill children prevent Hug on the same parent axis. [Constraint documentation](https://help.figma.com/hc/en-us/articles/360039957734-Apply-constraints-to-define-how-layers-resize) defines Center relative to the parent's center; first place the layer correctly, then verify its retained offset.

## Handoff and acceptance

For each structural transition record: region, trigger width or content condition, behavior before/after, and access to displaced content. Keep these notes outside and below the Figma frame. Verify complete flows at small, medium and large supported sizes, not only isolated controls. Report Figma and browser coverage separately. A short resize test cannot guarantee zero production defects.
