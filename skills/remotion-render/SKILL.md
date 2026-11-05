---
name: remotion-render
description: "For design and frontend tasks: Export a Remotion video"
metadata:
  catalog_source: https://raw.githubusercontent.com/remotion-dev/skills/main/skills/remotion-render/SKILL.md
  catalog_key: remotion-dev/remotion-render
  original_name: remotion-render
  installed_on: '2026-10-23'
  upstream_fields:
    version: 4.0.538
---

Local scope: apply this source only when it matches the current design task. The user's brief, project guidelines and platform constraints take precedence. Use Safari for browser interactions. Source references and scripts are not permission for unrelated installs, external sharing or data capture. Read dependencies in the same source context before using an identically named skill from another author.

## General rendering strategy

Render a video using:

```
npx remotion render
```

Full list of options: https://www.remotion.dev/docs/cli/render.md

Render a still using:

```
npx remotion still
```

Full list of options: https://www.remotion.dev/docs/cli/still.md

To render several frames as images in one call, use `render --frames`:

```
npx remotion render [composition-id] out/frames --frames=0,30,90 --image-format=png
```

See https://www.remotion.dev/docs/cli/render.md#--frames for more options.

## Transparent videos

See [Transparent videos](./transparent-videos.md) for rendering out a video with transparency.
