![Stoner's Design](assets/banner.png)

# Stoner's Design

482 design skills. One portable collection for product thinking, UX, visual design, Figma, frontend craft, motion, branding, and portfolio storytelling.

The repository combines the open `SKILL.md` format with native manifests for Codex, Claude Code, Gemini CLI, GitHub Copilot CLI, and compatible Cursor workflows. It also includes a dependency-free MCP server for clients that support Streamable HTTP or stdio.

## December 13, 2026 update

Version 0.8.0 adds nine skills for campaign art direction and video editing. Browse the [skill catalogue](SKILLS.md) or [source index](skill-catalog.json).

- **Develop a campaign.** [Creative Art Direction](skills/creative-art-direction/SKILL.md) turns a product benefit into a key visual. Explore [five visual techniques](skills/creative-art-direction/references/technique-map.md) and test which part of the message disappears when you remove a detail.
- **Edit supplied footage.** [Reference Video Editor](skills/reference-video-editor/SKILL.md) starts with raw clips and a brief or reference cut. Use [FFmpeg Essentials](skills/ffmpeg-essentials/SKILL.md), [Captions and Subtitles](skills/captions-subtitles/SKILL.md), [Audio Mixing](skills/audio-mixing/SKILL.md), [Platform Export](skills/platform-export/SKILL.md) and [Video QA](skills/video-qa/SKILL.md) as needed.
- **Choose a specific editor.** [Edit Premiere Project](skills/edit-premiere-project/SKILL.md) requires Premiere Pro and a verified connection. [Video Edit](skills/video-edit/SKILL.md) is an optional talking-head template. Request it by name to use its styling.

The installer copies the skills and their bundled files. Set up media tools, speech models, Adobe software and connectors separately. Existing installs skip folders already present. To pick up revised instructions in `design-resource-library` and `video-director`, compare the latest versions with any local customizations.

## November 29, 2026 update

Version 0.7.0 added 43 skills for email design, 3D visualization, and motion and video production. It also added Figma practice notes to six existing skills covering components, responsive layout, themes, motion, prototype review, and resource selection.

Start with [Email Design](skills/email-design/SKILL.md), [Video Director](skills/video-director/SKILL.md), [Cinematic Film](skills/cinematic-film/SKILL.md), [3Dviz Pro Max](skills/3dviz-pro-max/SKILL.md), [Motionmaxxing](skills/motionmaxxing/SKILL.md), or [Earshot](skills/earshot/SKILL.md). For Lemo Opuscar styles and the newer Remotion Elements and Remotion License instructions, use their upstream distributions. [Lemo Opuscar](https://github.com/lemomo-ai/lemo-opuscar) · [Remotion skills](https://github.com/remotion-dev/skills)

The Claude and Codex marketplace packages carry the same collection. For a smaller start, use the 13-skill starter installer below. Source variants are preserved, so choose the relevant skills for a task instead of applying every style together.

## What it can do

- Shape product strategy, flows, edge cases, audits, and handoff
- Design or critique UI with stronger hierarchy, typography, spacing, interaction, and accessibility
- Work through Figma implementation and design-system tasks
- Build distinctive frontend experiences and translate images into code
- Create brand systems, logos, high-end visual direction, and motion
- Structure portfolio stories and product-design case studies

## Install

### Codex

```bash
codex plugin marketplace add studioinfj-art/stoners-design
codex plugin install stoners-design@stoners-design-marketplace
```

### Claude Code

```bash
claude plugin marketplace add studioinfj-art/stoners-design
claude plugin install stoners-design@stoners-design-marketplace
```

### Local installation and Claude chat uploads

Clone or download this repository and open the folder in your assistant. Read `scripts/install-skills.py`, then choose one command:

```bash
python3 scripts/install-skills.py claude starter
python3 scripts/install-skills.py codex starter
```

Replace `starter` with `all` for the complete collection, or with an exact skill name from [SKILLS.md](SKILLS.md). Existing destination folders are skipped. The installer copies files and adapts personal skill paths; it does not install apps, execute exported scripts or connect accounts. Open a fresh session afterwards. In Claude Code, run `/skills` to check discovery. [Claude Code skill documentation](https://code.claude.com/docs/en/skills).

For Claude web or desktop chat, create the individual starter uploads:

```bash
python3 scripts/install-skills.py claude-zip starter
```

Enable code execution/file creation, then use Customize > Skills > + > Create skill > Upload a skill. Upload one ZIP from `dist/claude-upload` at a time and enable it. Use an exact skill name or `all` instead of `starter` to generate other uploads. These ZIPs use short portable metadata. Local filesystem and external-tool workflows may require Claude Code. [Claude setup guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### Gemini CLI

```bash
gemini extensions install https://github.com/studioinfj-art/stoners-design
```

### GitHub Copilot CLI

```bash
copilot plugin install studioinfj-art/stoners-design
```

### Cursor and other Agent Skills clients

Use the repository's `skills/` directory as a skill source, or install individual skills into the client's supported skills directory. Cursor recognizes the same `SKILL.md` structure.

### Any MCP client

Use the hosted Streamable HTTP endpoint:

```text
https://stoners-design-mcp-remote.vercel.app/mcp
```

Codex:

```bash
codex mcp add stoners-design --url https://stoners-design-mcp-remote.vercel.app/mcp
```

Claude Code:

```bash
claude mcp add --transport http stoners-design https://stoners-design-mcp-remote.vercel.app/mcp
```

For other clients, choose the Streamable HTTP transport and paste the same endpoint.

To run the MCP locally instead, clone the repository and configure this stdio server:

```json
{
  "mcpServers": {
    "stoners-design": {
      "command": "node",
      "args": ["/absolute/path/to/stoners-design/mcp/server.mjs"]
    }
  }
}
```

The MCP exposes `list_design_skills`, `search_design_skills`, `get_design_skill`, and `get_design_skill_file`, plus one readable resource per skill. The hosted function serves instructions and supporting text. Binary media and fonts remain in the Git repository where included, but are excluded from the hosted text-only MCP bundle.

## Requirements

- Node.js 18 or later for MCP
- The host AI tool's current plugin, extension, Agent Skills, or MCP support
- Any tool-specific dependencies named by an individual skill, such as Figma access or a frontend runtime

## Compatibility

Plugin instruction exports do not supply their original tools. Figma, Mobbin, Adobe and image/video services need separately available tools, authentication and any required subscriptions. Codex-specific calls must be mapped to actual Claude capabilities where equivalents exist. Installer and MCP checks are not a claim that every exported workflow has been executed in every host. Original source benchmarks and platform claims are not newly verified by this update.

## Licensing

The original MCP server, manifests, packaging, and documentation are MIT licensed. Individual skills and bundled resources retain their own upstream terms. Review [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) before redistributing or modifying the collection.
