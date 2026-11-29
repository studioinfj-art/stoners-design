# Design Campus: component decisions

Reviewed 12 November 2026. Sources are the channel linked by [@design_campus_3008](https://www.instagram.com/design_campus_3008/). Evidence: full Hindi automatic captions, sampled visual demonstrations from the longer tutorials, and Figma documentation. Captions can misrecognize terms. These are adapted practice checks, not a claim that the creator's anecdotal time savings were independently measured.

## Define the responsibility before the component

In [Components, 1:10–3:35](https://www.youtube.com/watch?v=TkK4-5ZSHOw&t=70s), reuse count is only one reason for a component; maintaining related states is another. The badge/tag example distinguishes a system status from an editable category despite similar appearance.

For a candidate component, state its job, permitted actions, states, and owner. Share visual primitives where appropriate, but preserve distinct behavior and accessibility contracts. Do not infer that every tag is removable or every status is immutable. A page section can remain composition unless it needs a maintained reusable contract.

## Choose the smallest useful customization interface

[Components, 4:20–7:15](https://www.youtube.com/watch?v=TkK4-5ZSHOw&t=260s) and [nested property exposure](https://www.youtube.com/shorts/OULWnefENX0) motivate this choice:

| Intended variation | Mechanism to consider |
| --- | --- |
| Wording | Text property |
| Optional icon or supporting content | Boolean property |
| One interchangeable nested component | Instance swap |
| Meaningful size, style or interaction state | Variant |
| Variable child content inside a stable shell | Slot |

Expose options consumers actually need to change. Split a growing component at independent responsibilities, not an arbitrary layer count. Keep nested instance properties reachable from the parent where it reduces editing effort. Check labels with icons on either side, both sides and neither; inspect optical centering, not only bounding boxes.

## Slot practice and migration

[Slots, 2:05–6:35](https://www.youtube.com/watch?v=VmTYEMWq5C4&t=125s) demonstrates keeping a card shell connected while changing its children. Choose a component with evidenced content variation or repeated detachments. Set its content region's layout, sizing, defaults and preferred children; then test short, long, empty and repeated content. Reusable children should remain instances so their own updates propagate.

Current [Figma slot documentation](https://help.figma.com/hc/en-us/articles/38231200344599-Create-and-use-slots-to-build-flexible-components-in-Figma-Design) confirms: a slot belongs inside the main component, not on its root. Slot position, flow and constraints are controlled from the main component. Layer count limits warn rather than enforce. Removing a slot property can reset customized instance content. Component properties belong on main components; put their instances into slots rather than assuming properties can be bound to arbitrary layers inside slots.

For migration, retain an original or branch, inventory customized instances, migrate a representative group, and compare content plus outer-shell updates. Do not delete old variants simply because the tutorial does; prove their consumers have replacements. Treat native slot support in a particular MCP/API as a capability to verify.

## Test propagation in context

[Component impact](https://www.youtube.com/shorts/VqIZJjNyGYM) calls out how a height change can break surrounding screens. Before changing a shared component, identify its consumers and unusual overrides. Afterward inspect representative narrow, dense and long-content uses. Check that intended overrides survive and shared styles still update. Detachment requires a deliberate maintenance decision, not a workaround for changing text.

Practice: create three card instances with different children, change shell padding, then change a nested button. Both changes should reach their intended consumers without losing content. This exercise is a future validation recipe, not something completed during the source review.

## Inventory before normalization

[UI audit](https://www.youtube.com/shorts/lNB14fMS10c) suggests comparing colors, text roles, spacing and component families across screens before fixing them one at a time. Attach each proposed consolidation to the semantic role and affected consumers. Different numeric values, multiple fonts or many gray shades are not automatically defects. Preserve purposeful distinctions and the signed-off system.

The introductory UX/team videos reinforce whole-task review. They do not establish a universal tap-count target, required five-person staffing model, or causal retention improvement. Tool overviews such as Penpot do not justify switching the user's platform.
