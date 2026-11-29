---
name: email-design
description: "Design or audit marketing emails for inbox readability, mobile adaptation, image blocking, dark mode and implementation handoff. Use for email layouts or templates, not for sending campaigns or general website design."
---

# Email design

Build the email around one primary recipient action and the existing brand system. Read [source lessons and validation limits](references/design-campus-email.md) when applying the inbox checks. Prefer the user's existing builder or design medium.

## Design the message and its structure

- Define the main action, offer, audience and destination. Write subject and preview text as a pair; put the important meaning early because inboxes truncate differently.
- Establish a clear path from the main message to supporting evidence and the action. Supporting links may exist, but should not compete with the main task.
- Use a bounded desktop container and a narrow mobile layout. If no template exists, about 600 px is a starting point to test, not a fixed compatibility requirement. Choose type, spacing and proportions from the signed-off system; golden-ratio hierarchy must remain legible and fit its containers.
- Separate header, hero, supporting content and footer so content changes do not require manual repositioning. Specify how multi-column content stacks and how reading order is preserved.
- Keep meaningful copy and calls to action as live text/HTML in the eventual email. Choose fallback fonts and verify the resulting line breaks.

## Design for failure states

Hide images in the mockup: the offer, meaning and primary action should still be understandable. Specify useful alternative text for informative images and empty alternative text for decoration. Check logos against both light and dark surfaces. A background plate is an option, not proof against every client's color transformation.

Make the main action easy to identify and tap; use the project's accessible target sizing and measured text contrast. Do not treat a visually plausible foreground/background pair as verified.

In Figma, keep text auto width, center pill labels optically and put implementation notes outside and below the frame. Preview text meant only for inbox metadata belongs in the handoff notes, not as an unexplained design annotation inside the email. If auto-width text conflicts with responsive wrapping, surface that conflict before changing the user's convention.

## Handoff and verification

Deliver the subject, preview text, link destinations, alt text, asset manifest, desktop/mobile behavior and fallback-font choice. Reuse the sender platform's approved footer and unsubscribe mechanism. Do not invent company addresses or claim a layout alone establishes legal compliance.

Export photos and logos in formats supported by the actual recipient-client mix. Optimize image bytes separately from HTML message size. Keep text out of flattened image exports.

Inspect the rendered design, fix known visual-hygiene issues and recheck changed areas. For implementation acceptance, test the built email in relevant clients at narrow/wide widths, images blocked, light/dark appearance and fallback fonts. Inspect link destinations and whether content or the footer is clipped. Report design review and actual inbox testing separately. A Figma dark-mode copy is only a design probe.

Creating a design or template does not authorize sending an email, publishing a campaign, uploading private assets or subscribing the user to a testing service.
