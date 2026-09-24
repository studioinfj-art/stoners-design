# Pablo Stanley course fieldnotes

Source: Pablo Stanley, *Master Gorgeous UI Design Course* (Gumroad; refreshed page title: *Gorgeous UI General Course*), written material, full narration, sampled video visuals, and supporting resources reviewed on 2026-09-23 and 2026-09-24.

Evidence boundary: all 65 written lesson pages and full narration for all 54 videos were reviewed: 28 supplied English subtitle tracks and 26 local automatic transcripts. Timestamped visual samples spanning every video were inspected, 1,508 frames at 10, 20, or 30-second intervals. This is transcript-assisted review with sampled visuals, not uninterrupted playback or every-frame verification. All 93 pages of four PDFs were read and visually inspected. Seven Figma attachments reduce to two unique files: the typography workbook was inspected for lesson text, exercise structure, and its final reference image; the separate UI guide was imported and its seven colour pages read, with 69 colour lesson/example frames visually inspected. Typography coverage comes from the separate workbook; miscellaneous canvas objects and every duplicate typography frame were not exhaustively audited. External linked resources were not exhaustively reviewed. Automatic transcripts can mishear names and technical terms. The notes distinguish course observations from production synthesis; they do not claim complete mastery or compliance certification.

Review and continuation record: `/Users/ashish/Documents/Codex/2026-09-23/go-x20/outputs/course-review.md`. Keep private receipt URLs and temporary signed media URLs out of project deliverables and shared documentation.

Apply only the relevant guidance below. Preserve the project's existing system and explicit user requirements. Course examples illustrate choices; they do not establish universal sizes, component counts, regulatory compliance, or measured business outcomes.

## Build a vocabulary before multiplying variants

Written sources: 3.3, 3.9, 4.6, and 6.0 through 7.4.

Agree on role names with the implementer. Distinguish reusable scalar values from composed styles: a size or color value can be reused independently, while a text style bundles a deliberate combination. Keep visual type roles distinct from document heading semantics. Inspect the current tool's capabilities rather than assuming that the course's older Figma controls are unchanged.

Build a small palette for actual foregrounds, surfaces, borders, brand actions, and semantic states. Verify it in a real screen before expanding it. A palette swatch sheet does not expose the same collisions as a disabled field, secondary action, selected tab, or error message.

## Component contract map

This table is informed by the written descriptions, full narration, and timestamped visual samples of all nine component lessons. Production behavior still requires the checks below.

| Written lesson | Useful contract to define |
| :--- | :--- |
| 6.1 Buttons | Separate emphasis from interaction state; define primary/secondary/outline treatments and icon placement using shared text and color roles. |
| 6.2 Checkboxes | Represent checked, unchecked, indeterminate, and disabled conditions; give labels and descriptions deliberate spacing and alignment. |
| 6.3 Inputs | Keep value versus placeholder distinct from default, error, and disabled state; expose label, supporting text, and error content. |
| 6.4 Switches | Model on/off and disabled separately; make label and supporting description configurable; prototype the state transition. |
| 6.5 Tabs | Distinguish selected status from hover; evaluate underline and contained selection styles with consistent label/icon spacing. |
| 6.6 Dialogs | Compose existing buttons and icons; define title/body, optional media, secondary action, and dismissal availability explicitly. |
| 6.7 Cards | Define orientation, surface, media, and optional actions without duplicating the whole card for every content difference. |
| 6.8 Selects | Reuse an option-row primitive; distinguish closed, open, disabled, and error states and their supporting text. |
| 6.9 Sidebar | Reuse compatible option-row structure and tokens, adding navigation-specific active state, grouping, and optional trailing information. |

Implementation synthesis: shared row styling does not make selection and navigation semantics interchangeable. Preserve the correct roles and behavior when reusing primitives.

Keep independent properties independent when the tool permits it: content, icon visibility, emphasis, selection, and interaction state should not become an unmanageable Cartesian product of copied components. Define only combinations that are valid for the product.

The lesson's six input variants are a teaching subset, not a complete production contract. Extend for relevant focus, loading, validation, read-only, empty, long-content, and recovery conditions already required by the project. Prototype motion is not proof of keyboard support, focus behavior, or successful data persistence.

## Prove components in composed screens

Written sources: 7.1 through 7.4 and 8.9.

Use a real dashboard, login form, or settings view to reveal gaps in the system. Move from a structural sketch to reusable components, then revise those components where actual content reveals a weakness. Avoid polishing the library in isolation and discovering later that it cannot fit the screen.

Test a representative long label, optional description, error message, absent image, and narrower layout. Verify that changes propagate through shared primitives without altering unrelated state semantics. Use content-bearing layout frames rather than rectangles that only resemble containers.

Respect explicit Figma conventions: auto-width text, centered pill labels, and design notes outside and below the frame. Do not let generic examples override user instructions.

## Details from the supplied component narration

Narration sources: 3.3, 4.6, and 6.1 through 6.4. Timestamped visual samples were also inspected.

**Keep semantic roles independently addressable.** In 4.6 around 08:10, the border initially reuses a faint foreground color but retains its own role so it can diverge later. Foreground naming can cover both icons and text. Test these roles on actual surfaces in both themes; the lesson adjusts borders and muted text separately instead of relying on a straight inversion. Opacity changes appearance with the underlying surface. In scrolling prototypes, an otherwise transparent sticky header can let content collide with its text.

**Test property preservation, not only appearance.** The button narration ends by switching size and emphasis while keeping icon and state choices (around 22:54). Use that as a reusable library check. Keep matching layer structure and names where the authoring tool relies on them. Expose text, visibility, and instance swapping as properties where appropriate; order related properties together, such as show description followed by description text.

**Hide the whole optional region.** In 6.2, the checkbox description visibility belongs on its container so hiding the description also removes its layout space. Verify on/off with a long description, and preserve the selected or indeterminate state independently of disabled. Respect the user's requested auto-width text convention when implementing the surrounding layout.

**Exercise the actual interaction trigger.** In 6.1 around 11:02, a click trigger is corrected to while-hovering. Check the event as well as the target variant. The switch lesson uses an approximately 200ms transition as an example and leaves disabled variants without toggle interactions. Test that an inherited interaction does not make a disabled instance active.

**Treat dimensions as coordinated examples.** The lessons choose common heights for buttons and inputs to avoid accidental mismatches caused by line-height, then resize icons and gaps with the control. Their 24px small button, 40px default control, and 50% disabled opacity are examples, not universal accessibility rules. Implementation synthesis: select dimensions for the platform and input method, accommodate enlarged text and localization, and define focus, pressed, loading, read-only, and recovery behavior where the product needs it. A disabled look must correspond to disabled behavior.

**Keep errors identifiable.** The input lesson combines a field outline with an explanatory message and exposes separate value, label, description, and error properties. Implementation synthesis: an optional visibility control in a design component must not suppress necessary error explanation in the shipped flow. A visually hidden label also needs a deliberate accessible naming strategy.

## Detailed component construction and its limits

Sources: full local automatic transcripts and timestamped visual samples of 6.5 through 6.9, plus the supplied narration of 6.1 through 6.4. Automatic transcription occasionally confuses terms such as auto layout, text style, caret, and filled; use the visible demonstration to resolve them.

**Tabs.** Keep selected status separate from hover, with optional icons and a deliberate underline or contained treatment. The lesson demonstrates individual variant toggles. It does not establish coordinated selection or switching an associated panel. Production synthesis: define one active tab in a single-selection group, panel association, focus and keyboard behavior, long-label handling, and whether activation follows focus. Do not copy independent toggle behavior into navigation.

**Dialogs.** Use separate content and action containers so body text can retain its reading edge while actions align appropriately. Expose optional close and secondary-action regions as properties; hiding them must remove unwanted space. Separate the overlay wrapper from the dialog surface. The demonstrated width and two-shadow treatment are examples of readable measure and elevation, not fixed requirements. Define dismissal, focus entry and return, keyboard operation, background interaction, and tall-content scrolling for the actual product. A prototype overlay is not proof of these behaviors.

**Cards.** Group media separately from content and actions before making horizontal and vertical variants. The instructor repairs that structure mid-demo so changing direction does not scramble the text and button. Keep orientation, surface treatment, media type, optional action, and content independently configurable where valid. Let the content region absorb available height when aligned actions are useful. Verify small and large amounts of content. The demonstrated four-line truncation is appropriate only when the omitted content is accessible elsewhere and is not necessary for the immediate decision. Define whether the card navigates, contains separate actions, or is informational; avoid ambiguous nested click targets. Nested radii and minimum widths are optical and contextual examples, not universal formulas.

**Selects.** Use a field shell with value space and a trailing caret, a distinct label/supporting-text region, and reusable option rows. The demonstrated absolute-positioned option list avoids reflow, and disabling clipping makes it visible. This does not solve viewport collision, scrolling, selection persistence, keyboard traversal, Escape, typeahead, or focus management. The demo mainly opens, closes, and hovers. Specify whether the control selects a value or invokes an action before choosing its production semantics and implementation.

**Sidebar.** Extend a compatible row primitive with selected styling, optional trailing information, and section headings. Keep section spacing distinct from item spacing. Check that icon swaps and foreground colors survive state changes; the lesson exposes an icon override changing unexpectedly during activation. A navigation item should reflect the active route rather than independently toggle itself off. The tutorial compares a flexible spacer and absolute positioning for bottom controls. Choose layout behavior deliberately and test a short viewport, a long navigation list, localization, and enlarged text so the footer cannot cover items.

## A small reusable contract for every component

Record purpose, valid properties, content ownership, visual states, interaction behavior, responsive constraints, and how a user recovers. Validate an instance after changing size, state, icon, and optional content. Changes should retain intentional overrides and remove hidden-region spacing. Keep related tokens independently named even when their current values match, so a border can diverge from muted text without breaking an unrelated role.

**Let composed screens expose missing variants (7.2).** The dashboard requires a smaller card and an intermediate button size that the initial library lacks. Add a variant for a demonstrated need, then verify existing instances; do not generate every possible combination preemptively. The account row gains an optional avatar, which initially misaligns with the icon rows. Give interchangeable leading media a compatible outer slot while preserving each graphic's internal size. Test foreground bindings in both themes; the instructor finds an unbound foreground during the dark-mode check.

**Put each constraint on the container that owns it (7.2).** Separate the application shell, top bar, outer content padding, centered content maximum, and wrapping rows. Otherwise removing a shell gap also removes the spacing the cards need. The dashboard moves bottom navigation from absolute positioning into a separate group distributed against the top group. Its 1024px content maximum, 200px sidebar, and 320px list minimum are example choices. The shrink test still exposes awkward content and does not establish complete mobile behavior, overflow, or keyboard usability. Record the breakpoint composition and scroll ownership explicitly for implementation.


**Login composition (7.3).** Separate a flexible page column from the bounded form nested inside it. The demonstration compares a bare form with a raised surface on a faint background, then notices that the checkbox needs a different visible boundary on that surface. Judge components against actual adjacent surfaces. The example's roughly 420px form maximum is contextual. Keep recovery and account-creation routes clear; a decorative illustration is optional. Implementation synthesis: include submitting, invalid credentials, network failure, password visibility, and recovery states appropriate to the product.

**Settings composition (7.4).** Promote reused navigation and the top bar into components, then adjust the content region for a narrower form. In the demo, selected sidebar foreground and alignment need repair, and selects need borders to remain visible on the same surface as text inputs. Check every affected state after changing a primitive. Group related timezone and language fields, but stack them when width or content requires it. Implementation synthesis: define unsaved edits, saving, success, failure, and tab-navigation behavior; a visible Save Changes button alone does not establish persistence.

## Colour guide: turn examples into verified roles

Source: the Create Gorgeous UI Guide colour pages and Routina practice screen. Begin with a small useful palette, bind roles through variables, and test those roles on real components before adding more shades. Separate brand, primary/secondary content, borders, surfaces, and status where they serve different purposes. Several roles may initially share a value while retaining separate names so later changes remain local. A plugin can accelerate palette generation but cannot establish that the resulting pairs are readable or suitable for the product.

**Validate values, not only labels.** In the guide's Color Example frame, Text Faint is drawn as a blue-grey swatch but labelled HEX #D40881; Stroke is drawn grey but labelled #D40808. Their printed HSL values also disagree with those HEX labels. Do not import this table as a token specification. Inspect actual fills or variable values, reconcile representations, and validate each intended foreground/surface pair before saving project tokens. Do not assume that the swatches, headings, or accompanying prose are the authoritative source when they conflict.

**Record contrast in context.** Store or test a colour pair with its text role, font size/weight, state, theme, background, and measurement method. Opacity requires the actual composited background. The guide's Lc sign explanation is incorrect: negative APCA values describe light-on-dark polarity, not automatic failure. The [APCA documentation](https://github.com/Myndex/apca-w3#string-theory) distinguishes polarity and offers font-dependent guidance. For WCAG 2.2 AA text checks, use the [current W3C criterion](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), including the 18pt regular / 14pt bold large-text definition. These sources were checked on 2026-09-24; recheck when applying a different standard or tool version.

Keep prototype examples and production acceptance criteria separate. The guide's eight-row palette is a learning scaffold, not a complete status, focus, disabled, theme, or data-visualisation system. Add roles because composed product screens demonstrate the need, then check state combinations and existing instances.
