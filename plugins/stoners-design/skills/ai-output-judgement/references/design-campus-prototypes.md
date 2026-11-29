# Design Campus: compare working alternatives

Source: [Code Layers tutorial](https://www.youtube.com/watch?v=uJOHO4rqt8E), especially 1:15–3:10 and 3:30–4:55. Reviewed 12 November 2026 through full Hindi automatic captions and sampled frames. The example is an illustrated decision process, not a user-tested winner.

The meal-skipping example compares a calendar, quick choices and a swipe gesture. Before choosing, define task frequency, cost of error, discoverability and fit with existing components. A low tap count is useful only if the person can find the action, understand its consequences and recover from mistakes. Do not generalize that chips always outperform calendars or that gestures are always unsuitable.

Apply the same task and realistic data to each alternative. Check long content, empty results, loading, failure, confirmation and recovery. Document the tradeoff and uncertainty behind the selected direction; when consequences matter, validate it with appropriate users or evidence. Include the whole flow before and after the focal screen.

Use actual product components and constraints when available. Preserve a baseline before exploring changes. Treat extracted visual layers and running code as related artifacts that can diverge: after sending a visual edit back to code, recheck both rendering and behavior. Never call duplication a guaranteed independent Git branch without checking what the tool created.

[Figma's current Code Layers documentation](https://help.figma.com/hc/en-us/articles/44193259600535-Code-layers-in-Figma-Design) describes interactive canvas prototypes and ways to start from designs or an existing code source. It does not make a prototype production-ready. Review implementation, data handling, accessibility and integration before release. The tutorial's upload, repository connection, push and PR steps are examples, not standing authorization. Respect the user's Safari preference; do not install or use a Chrome-only capture route.
