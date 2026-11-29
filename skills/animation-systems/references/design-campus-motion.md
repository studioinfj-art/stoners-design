# Design Campus: timeline practice

Source: [Figma Motion tutorial](https://www.youtube.com/watch?v=ouvmv_0hgBQ), reviewed 12 November 2026 through full Hindi automatic captions and sampled frames. Feature availability was cross-checked with Figma documentation. This source review did not execute a Figma animation or test its exports.

## Turn the timeline into a behavior specification

The lesson covers keyframes at 1:45–3:15, easing at 3:15–4:30, motion paths at 4:30–5:15, styles at 5:15–6:10, path trim at 6:10–6:45, shaders at 6:45–7:20, and timestamped comments plus reusable styles at 7:20–8:25.

For each animation, name its user purpose, trigger, initial and final values, timing, easing, repeat behavior, interruption behavior and reduced-motion alternative. Separate object travel from the way its speed changes. Review entrances, exits and interruptions in the surrounding task, not only in an isolated looping preview.

During authoring, turn off auto-keyframing after intentional recording and inspect for accidental tracks. Reuse timing/easing tokens where they fit. Attach feedback to a timestamp and property with an observable issue, for example an overshoot that obscures another control. Keep design notes outside and below the frame.

## Qualify the demonstration

- The example one-second scale animation is instructional, not a recommended delay for frequent actions.
- Linear motion can be appropriate for constant-speed loops; it is not inherently poor quality.
- Curved toast motion, path-drawn checks and shaders need a task or brand reason. They are optional techniques.
- A loop should not indefinitely compete with reading or interaction. Preserve visible state and task completion when motion is reduced.
- In Figma, Hold jumps to the next value immediately and keeps it, according to [the easing documentation](https://help.figma.com/hc/en-us/articles/41414048690839-Adjust-an-animation-s-easing). Verify equivalent behavior in the implementation rather than assuming every timeline tool uses identical hold semantics.

## Export and handoff

[Figma's export documentation](https://help.figma.com/hc/en-us/articles/41307983648407-Export-animations-from-Figma) lists MP4, WebM, GIF and animated SVG; animated export uses a top-level frame. Check current feature/plan support when needed. JSON timing data is not automatically a Lottie file. Match the deliverable to the runtime and inspect the actual exported result for loop seams, clipping, transparency, timing and final state. A design preview does not verify browser performance, accessibility or runtime interaction.
