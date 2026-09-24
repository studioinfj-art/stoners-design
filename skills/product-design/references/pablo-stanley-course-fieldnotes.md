# Pablo Stanley course fieldnotes

Source: Pablo Stanley, *Master Gorgeous UI Design Course* (Gumroad; refreshed page title: *Gorgeous UI General Course*), written material, full narration, sampled video visuals, and supporting resources reviewed on 2026-09-23 and 2026-09-24.

Evidence boundary: all 65 written lesson pages and full narration for all 54 videos were reviewed: 28 supplied English subtitle tracks and 26 local automatic transcripts. Timestamped visual samples spanning every video were inspected, 1,508 frames at 10, 20, or 30-second intervals. This is transcript-assisted review with sampled visuals, not uninterrupted playback or every-frame verification. All 93 pages of four PDFs were read and visually inspected. Seven Figma attachments reduce to two unique files: the typography workbook was inspected for lesson text, exercise structure, and its final reference image; the separate UI guide was imported and its seven colour pages read, with 69 colour lesson/example frames visually inspected. Typography coverage comes from the separate workbook; miscellaneous canvas objects and every duplicate typography frame were not exhaustively audited. External linked resources were not exhaustively reviewed. Automatic transcripts can mishear names and technical terms. The notes distinguish course observations from production synthesis; they do not claim complete mastery or compliance certification.

Review and continuation record: `/Users/ashish/Documents/Codex/2026-09-23/go-x20/outputs/course-review.md`. Keep private receipt URLs and temporary signed media URLs out of project deliverables and shared documentation.

Apply only the relevant guidance below. Preserve the project's existing system and explicit user requirements. Course examples illustrate choices; they do not establish universal sizes, component counts, regulatory compliance, or measured business outcomes.

## Use the process to resolve uncertainty

Written sources: 1.2, 1.5, and 8.1 through 8.3.

Select research, ideation, prototyping, or testing according to the uncertainty that blocks the product decision. A screen-level visual exploration may be appropriate when the job and content are already known; unresolved audience or task needs call for discovery. Returning to an earlier phase is normal, rather than a process failure.

Keep product intent, interaction flow, and visual expression connected. Start an exploration with the intended user, job, product promise, actual copy, and primary action. Preserve those constraints while comparing compositions so the comparison teaches something beyond decorative preference.

## Translate principles into task-specific checks

Written sources: 2.1 through 2.10. The course attaches UX-law names to practical advice; use the observed problem and appropriate remedy as the basis for a decision. Do not treat a law name as proof that a change will improve outcomes.

| Situation | Reusable question |
| :--- | :--- |
| Instructions feel difficult | Can the user predict the action and its consequence from clear, specific language? |
| Choice feels overwhelming | Can grouping, prioritization, or progressive disclosure improve the decision without hiding needed alternatives? |
| A control feels unfamiliar | Does an established convention already solve the task, and what evidence supports departing from it? |
| Users provide varied input | Which variations can be safely normalized, and which constraints need an explicit explanation? |
| An action has consequences | Would reversibility, a review step, a safe default, or a targeted confirmation best support informed intent? |
| Success or failure is ambiguous | Does feedback state what happened and provide a useful next step or recovery action? |

Implementation synthesis: retain essential complexity where it gives people meaningful control. Do not interpret simplicity as removing all decisions, Hick's Law as an instruction to delete all but a few options, or grouping as a universal fixed item-count limit.

Do not substitute switches for checkboxes merely to make a target larger. Preserve the interaction's meaning and improve the hit area and label association as appropriate. Reachability is one aspect of usability and does not establish complete accessibility.

Treat memorable feedback as reinforcement of truthful status, with restraint appropriate to the task. The written lesson's first-and-last explanation of the Peak-End Rule is oversimplified; do not propagate that definition or use it to promise user happiness or retention. Validate outcomes instead of inferring them from styling.

Choose safeguards proportional to consequence and reversibility. The course's confirmation examples should not add permission gates to routine project work or produce a confirmation dialog for every low-risk interaction. In a designed flow, use explicit action labels and a clear account of the consequence when confirmation is warranted.

## Turn practice into reusable evidence

Written sources: 3.10, 7.1 through 7.4, and 8.1 through 8.9.

After a relevant exercise or exploration, record the design decision, the constraint it addresses, and what would validate it. Examples from eyewear grids, dashboards, or photo-management landing pages are practice contexts; their screen counts, content requirements, and visual styles do not become requirements for another product.

Keep those records outside the design frame, below it. Distinguish written lesson guidance, verified video demonstrations, and project-specific synthesis when adding further course learning.

## Lessons from the supplied exercise narration

Narration sources: 1.2 through 1.6 and 8.2 through 8.9. These observations combine the full subtitle files and timestamped visual samples.

Start the hero exploration from the audience, requirements, copy, and action. Compare genuinely different compositions, then explain the effect of the crop, reading order, spacing, and image choice. When shortening copy, preserve the product promise and essential conditions; check those edits with the relevant owner when needed. A claimed attraction to a photograph or button remains a hypothesis until tested.

Build only enough reusable structure for the stage of work. The form exercise creates shared fields and a form component so spacing and styling changes propagate, without building an entire system before the direction is known. Preserve the production library while exploring, and consolidate a successful direction deliberately instead of importing every experimental component.

Treat breakpoint decisions as part of the design deliverable. The bento narration explicitly struggles with nested fill, hug, minimum width, and height behavior and concludes that different widths can require different arrangements. Specify intended order, constraints, and overflow behavior, then validate in the implementation. A resizable Figma frame alone does not prove a usable responsive product.

Use the course's iteration habit as evidence of a process, not evidence of an outcome. The instructor changes padding, crop, and type after judging them in context; retain the reason for the final choice and what remains to test. Do not transfer speculative conversion claims, tutorial placeholder password rules, or old asset-license statements into project requirements without checking the actual product and current source.

## Reasoning from the live practice session

Source: the full 78-minute live-session automatic transcript and visual samples throughout it, plus the short principles lessons. The law names are explanatory lenses, not evidence that a particular redesign improves a metric.

**Move complexity thoughtfully.** The creative-toolbar exercise groups advanced shape choices under a recognizable category and adds labels to ambiguous icons. Preserve discoverability of the core task. A shorter visible toolbar can be useful, but hiding essential capability behind an unexplained overflow menu merely moves the problem.

**Shorten the task before splitting the form.** First challenge whether every question is necessary now. Then group related questions, preserve entered data, explain progress accurately, and support returning to edit. A one-question-per-step flow is a hypothesis to test against the task, interruptions, and total effort. Ask optional or contextual questions when their purpose becomes clear. Do not use a user's prior effort as a reason to trap them into continuing.

**Preserve meaning while improving targets.** Larger, well-spaced targets may make pointing easier, but screen-edge behavior for a mouse does not automatically apply to a container edge or a touch screen. Keep control semantics appropriate to the task and validate on the intended input methods. The live session initially mixes names of laws before correcting itself; retain the underlying mechanism rather than repeating the slip.

**Be tolerant without losing validity.** Normalize harmless input variation, explain required constraints, and preserve user-entered work on error. Do not turn the tutorial's password simplification or broad acceptance language into a security policy. Input acceptance still needs validation appropriate to the product.

**Use emphasis honestly.** A distinctive pricing tier or primary action should help the user understand a recommendation. Preserve access to alternatives and explain the basis when useful. Never fabricate a popularity badge or imply measured conversion benefit from visual prominence alone.

## From wireframe to a working screen

Source: 7.1 Dashboard Wireframe narration and visual samples. Inventory the actual regions and tasks before polishing components. The course groups primary navigation, account/help controls, page heading/actions, and task/event content, then sketches their relationships in FigJam. Its welcome message, three cards, and upgrade prompts are requirements of that exercise, not a universal dashboard template. Prioritize the user's real job and test what the first screen lets them understand and do.

Keep a decision record with the observed issue, principle, expected task effect, smallest useful change, and validation. Reuse an approach because it addresses a matching constraint, not because a course layout looks attractive. Preserve the user's Figma conventions, with design rationale outside and below the frame.


**Workbook exercises as practice prompts.** The imported typography workbook asks for a pricing card/page, a four-question FAQ with a CTA, and an eyewear grid with at least eight products, category, price, material, size, breadcrumbs, promotional content, and footer. Use these to exercise hierarchy and spacing with realistic content, not as mandatory project features. Its sample security claims, pricing, refund terms, and popularity badges are placeholder content, never facts about our projects. The final eyewear example is a reference image rather than a completed interactive storefront; it does not prove responsive or purchasing behavior.

## Colour decisions need a task and evidence

Source: the Create Gorgeous UI Guide colour hierarchy, brand, and practice pages. Use a small palette exercise to test what users should notice, what looks interactive, and how they distinguish status. Compare alternatives on the same content and task. The guide's annotated screenshots illustrate possible hierarchy; its heatmap has no supplied study methodology and does not prove measured attention or conversion. Treat claims of clarity and speed as design hypotheses until evaluated.

Review teaching material critically before turning it into project policy. This guide contains inconsistent palette labels, a mistaken APCA sign explanation, and imprecise large-text units. Preserve the useful practice process, verify normative claims against primary sources, and record corrections in the relevant UI and system reference. A visually polished course example is neither a complete interaction specification nor an accessibility certification.
