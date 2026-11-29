# Design Campus: email lessons

Source: [Email Design Tutorial](https://www.youtube.com/watch?v=si-Bt07EiNc), linked from the creator's Instagram profile. Reviewed 12 November 2026: full Hindi automatic captions and sampled visual frames. No source Figma file, finished HTML email or actual inbox test was available in this review.

Useful sections: inbox constraints 0:00–1:10; one campaign goal 1:10–2:00; structure 2:00–4:20; subject/preview pair 4:20–5:10; live text and image blocking 5:10–7:00; action design 7:00–7:45; mobile and dark appearance 9:30–10:45; footer/export considerations 10:45–12:25.

The practical lesson is to judge the design under inbox constraints early. A single-column mobile flow, readable fallback font, live CTA and image-blocked view are useful probes. The tutorial's exact grid, type sizes, spacing scale, image-size budget and character counts are example settings. They do not override an approved template or demonstrate compatibility across all email apps.

## Corrections to retain

- Preview metadata should be specified separately unless the email intentionally displays it. Place design notes outside and below the frame.
- Hiding an image in Figma approximates one failure; it does not reproduce a specific email client's rendering engine.
- A manually darkened frame does not simulate forced color inversion. Verify the built email in the target clients.
- Higher-resolution asset exports need byte-size optimization. They are not a reason to export the entire email as one image.
- The automatic caption near 12:00 misstates units. [Mailchimp's clipping documentation](https://mailchimp.com/help/gmail-is-clipping-my-email/) describes Gmail clipping messages larger than **102 KB**, not kilobits. That budget concerns message code, including links and tracking, not the total bytes of externally loaded images. Check the final delivered message after the sender's transformations.
- Sender rules and legal requirements depend on destination and campaign context. Keep approved footer/unsubscribe components and consult current authoritative requirements when actual compliance work is requested. The video is not a legal specification.

## Practice exercise

Given a product-launch email, test desktop and narrow layouts, image blocking, a fallback font and dark appearance. Confirm that the same main action remains clear and reachable. Then distinguish which checks passed in a mockup from those that still require the email platform and real clients. This exercise was specified during learning; no campaign was sent or inbox-tested.
