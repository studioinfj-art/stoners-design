---
name: design-resource-library
description: "Select Ashish's saved design references, installed design skills, and UI Skills MCP by task. Use automatically when designing or refining UI, product flows, components, typography, brand visuals, motion, or design systems, and when design resources are requested."
---

# Design resource library

Use this library to choose resources that advance the current design task. Start with the product's own references and tokens, then choose the smallest useful skill set. The full catalog is an index, not context to load in bulk.

## Select and apply

1. Identify the actual deliverable, platform, stack and uncertainty from the request and current project.
2. Search `references/skill-index.json` by topic and description. Read the selected installed `SKILL.md` and only its necessary supporting files. Prefer a focused implementation skill when the user wants a fix; planning-only skills must not turn an authorized implementation into an approval loop.
3. Search `references/sites.json` for the relevant category. Use a connected MCP first when it provides the needed capability, such as Mobbin references or Figma editing. Use Safari for browser interactions. Keep the task's native design medium as the deliverable.
4. For a new or changed skill, use the `ui-skills` MCP's `list_skills` and `get_skill`. It is a public read-only catalog at https://www.ui-skills.com/mcp. Query with the task topic and fetch an unambiguous author/slug. It does not edit Figma or install software. If not exposed in the current session, read the installed local skill instead.
5. Borrow a relevant principle, component behavior or visual idea, then adapt it to the product. Record the source and why it applies where useful. A directory listing or homepage review is not proof that an asset is licensed, a course was completed, or every interaction was inspected.

## Route by need

| Need | Library and skill search |
| --- | --- |
| Campaign concepts, ads and key visuals | Use `creative-art-direction` for visual metaphors, semantic compounding, production and review. Start with the product benefit and test what the image communicates without copy. |
| Product flows and patterns | Mobbin; `Inspiration`; existing product-design and ui-design skills |
| Landing pages and visual direction | Curated Design, Awwwards, Godly, Minimal Gallery, Supahero; `visual`, `taste`, `landing-page` |
| Components | Component Gallery, shadcn/ui, 21st.dev, Motion Primitives, React Bits, Fancy Components; `systems`, `interaction` |
| Interface polish | `better-ui`, `better-layout`, `baseline-ui`; inspect actual states before reporting issues |
| Typography and color | Fontshare, Free Faces, Fonts In Use, 72pt, OKLCH, Color.review; `better-typography`, `better-colors`, `accessibility` |
| Motion | 60fps, Design Spells, UI Land, animations.dev; `animate`, `review-animations`, `motion`, existing GSAP and motion-design skills |
| Gradient assets | GradienTool; `references/source-lessons.md`; choose PNG, transparent PNG, code or motion only as needed |
| Feedback collection | Remediate; the installed remediate skill, after choosing an appropriate destination within the task's scope |
| Design systems | `create-design-md`, token skills, component contracts and existing design-system skill |
| 3D and shaders | Three.js resources, Spline, Blender and relevant `3d`/`threejs` skills |
| Editing supplied footage | Start with `reference-video-editor` for a brief or reference cut. Use `video-edit` only for an explicit talking-head template request. Check the Adobe host before using `edit-premiere-project`. |
| New videos and graphics | Use `video-director` for generated shots. Consider HyperFrames or Remotion when the brief calls for motion graphics. |
| Marketing email layouts | `email-design`; inbox constraints, image blocking, mobile layout and handoff |
| Design judgment | UI Land interviews and `references/source-lessons.md` |

## Ashish's design conventions

- Preserve the brief, live brand guidelines and platform rules before applying a source author's aesthetic preferences. Conflicting palettes, layout prescriptions or motion values from different skills must not accumulate.
- For an existing product, first consult its current design-system reference, product brief and platform guidelines. Verify current tokens before applying them.
- In Figma, keep text auto width, center text within pills, and place design notes outside and below the frame. Judge icon, label and component alignment optically.
- Use golden-ratio-informed composition and hierarchy where it fits, while preserving legibility, accessibility and the established spacing system.
- After producing a design, inspect the rendered result, fix visual-hygiene issues and recheck changed areas until no known issues remain in the inspected scope. Record any unverified scope; do not equate a structural check with full visual review.
- Source libraries supplement the work. They do not authorize subscriptions, purchases, external sharing, collecting user data, or adding feedback capture to unrelated projects.

## Maintenance and evidence

The Design Campus review dated 2026-11-12 adds source-linked practice to `design-system`, `better-layout`, `better-colors`, `animation-systems`, and `ai-output-judgement`, plus the focused `email-design` skill. Select these by task; do not load them all. The creator's linked channel was reviewed through full automatic captions, with visual sampling of longer lessons and independent documentation checks. This is not continuous audiovisual review of every Instagram reel.

The initial review is dated 2026-10-23 and starts from Kalypso's [Sites for Design Engineers](https://www.instagram.com/p/DeTqN3uEidC/). Read `references/source-lessons.md` for lessons and coverage. `references/skill-index.json` records exact installed paths, preserved existing skills, consolidated entries and unresolved upstream entries. Recheck source availability, licenses and APIs before consequential use.
