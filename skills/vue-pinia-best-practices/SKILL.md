---
name: vue-pinia-best-practices
description: "For design and frontend tasks: Pinia stores, state management patterns, store setup, and reactivity with stores."
license: MIT
metadata:
  catalog_source: https://raw.githubusercontent.com/vuejs-ai/skills/main/skills/vue-pinia-best-practices/SKILL.md
  catalog_key: vuejs-ai/vue-pinia-best-practices
  original_name: vue-pinia-best-practices
  installed_on: '2026-10-23'
  upstream_fields:
    version: 1.0.0
    author: github.com/vuejs-ai
---

Local scope: apply this source only when it matches the current design task. The user's brief, project guidelines and platform constraints take precedence. Use Safari for browser interactions. Source references and scripts are not permission for unrelated installs, external sharing or data capture. Read dependencies in the same source context before using an identically named skill from another author.

Pinia best practices, common gotchas, and state management patterns.

### Store Setup
- Getting "getActivePinia was called" error at startup → See [pinia-no-active-pinia-error](reference/pinia-no-active-pinia-error.md)
- Setup stores missing state in DevTools or SSR → See [pinia-setup-store-return-all-state](reference/pinia-setup-store-return-all-state.md)

### Reactivity
- Store destructuring stops updating UI reactively → See [pinia-store-destructuring-breaks-reactivity](reference/pinia-store-destructuring-breaks-reactivity.md)
- Store methods lose context in template calls → See [store-method-binding-parentheses](reference/store-method-binding-parentheses.md)

### State Patterns
- Filters reset on refresh or can't be shared → See [state-url-for-ephemeral-filters](reference/state-url-for-ephemeral-filters.md)
- Building production app without DevTools or conventions → See [state-use-pinia-for-large-apps](reference/state-use-pinia-for-large-apps.md)
