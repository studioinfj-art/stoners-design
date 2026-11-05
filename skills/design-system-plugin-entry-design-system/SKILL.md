---
name: design-system-plugin-entry-design-system
description: "Use whenever the DesignSystem plugin is selected. Route the request to the intended bundled workflow while keeping all dependencies internal to this plugin."
---

## Host compatibility

This export contains instructions and supporting resources. It does not install the original plugin or connect its services. Use tools available in the current host; source tool names and runtime paths are not guarantees of availability. Map steps only to tools that provide the required capability, and report unavailable steps without inventing calls or results. The user's brief and project rules take priority.

# DesignSystem

This is the public entry workflow for this plugin. The bundled skills below are dependencies, not competing entry points.

## Mandatory routing

Invoke impeccable with exactly one of init, document, or extract. Infer which of those three the user wants; if genuinely ambiguous ask one concise question. Never route to other Impeccable commands from this plugin.

If a bundled workflow calls another bundled skill, invoke that local bundled copy. Never require the user to install another plugin to complete this workflow.

## Allowed Impeccable commands

Only route to: `init`, `document`, `extract`.

## Bundled workflows

- `impeccable`
