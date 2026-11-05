---
name: product-audit
description: "Product Audit skill for reviewing PRDs, product briefs, feature specs, wireframes, flows, or product proposals against a 17-question product audit framework. Use when Codex needs to check whether a PRD answers core product, user, UX, retention, monetization, and positioning questions; rewrite those questions in simple feature-specific language; identify missing answers; and suggest engagement and monetization improvements using founding-product-designer style product judgment."
---

# Product Audit

## Overview

Audit a PRD as evidence, not opinion. Check whether the document answers the 17 product audit questions, translate unanswered or weak areas into plain-language questions tailored to the feature, then recommend improvements that connect user value, engagement, monetization, metrics, effort, and validation.

Use this skill with the companion `founding-product-designer` skill when recommendations are requested. If that skill is available, load it before producing suggestions; apply its evidence discipline, founder-level product framing, metric mapping, tradeoffs, and validation standards.

## Required Screen UX Questions

For every screen or page in scope, answer all ten questions below before defining or recommending its UX. Use answers specific to that screen and its place in the flow. A single product-level answer does not cover every screen. Revisit the answers for states that materially change the user's goal, available actions, or friction.

1. Who is the user?
2. What are they trying to do?
3. Is there choice overload?
4. What is the main action the user needs to take?
5. What is causing friction or confusion?
6. Is the design helping conversion?
7. What is the conversion rate / business impact?
8. Are there too many options competing for attention?
9. What can be simplified?
10. Is the UI only looking good, or is the UX actually solving the problem?

### Answer with evidence

- Record all ten answers for each screen in a compact review table: question, answer, evidence or status, and resulting UX decision. Identify the screen by name or flow step.
- Label answers as observed, inferred, or unknown. If evidence is missing, record the working assumption and smallest validation step; do not silently skip the question or invent an answer.
- For choice overload, assess the difficulty of deciding between meaningful options. For competing attention, assess visual hierarchy, competing calls to action, and distractions. Preserve choices the user needs to complete their task.
- Define conversion for that screen as the user's successful next step or task completion. Report an actual conversion rate only with its source, completion event, denominator, time period, and segment where available. If data is absent, state that the rate and measured business impact are unknown and specify what to measure. Screenshots alone cannot establish conversion rates or causal lift; expected impact is a hypothesis.

### Define the screen's UX from the answers

After answering the questions, record a concise UX definition for that screen:

- Target user, immediate goal, and successful outcome.
- Primary action, necessary supporting information, and hierarchy of secondary actions.
- Friction to remove and options or content to simplify, group, defer, or remove, with reasons tied to the answers.
- Relevant feedback, success, empty, error, and recovery behavior.
- Success metric, expected user and business impact, and validation method.

Connect each proposed change to the question or evidence that motivates it. Judge the screen by whether users can understand, decide, and complete their task. Visual polish alone does not establish that its UX works. Do not consider the screen's UX definition complete until all ten answers or explicit unknowns and the resulting UX decisions are recorded.

Keep the questions, answers, and design rationale in the review or handoff. In design files, place these notes outside and below the screen frame.

## Visual Eye Test for Screen Reviews

When rendered screens or sufficiently detailed wireframes are available, read [UI/UX Bible eye-test guidance](references/ui-ux-bible-eye-test.md). Use hierarchy, spacing, typography, alignment, density, colour, and consistency as observable evidence for the ten screen questions. Add form grouping and process-state checks when relevant. Record a specific observation, the likely task consequence, the smallest correction, and how to validate it. Preserve density and supporting information when they help the task. If only a PRD is available, mark visual execution as unverified rather than inventing findings. This complements the ten screen questions and 17-question product audit; it does not replace them or establish conversion lift.

## Workflow

1. Read the PRD or product brief and extract:
   - feature name, target user, user problem, trigger, use case, success path, lifecycle stage
   - business goal, revenue model, primary metric, guardrails, constraints
   - main flows, entry points, states, risks, analytics, launch or experiment plan
2. Load `references/product-audit-framework.md`. For every screen or page included in the brief, wireframes, or flow, also complete the Required Screen UX Questions and derive its UX definition before generating suggestions. Keep the existing 17-question product audit and the ten screen questions as separate checks.
3. Score PRD coverage for each audit question:
   - `Answered`: the PRD gives a clear answer with evidence or a decision.
   - `Partial`: the PRD hints at an answer but lacks specificity, metric, owner, flow detail, or validation.
   - `Missing`: the PRD does not answer the question.
   - `Not applicable`: only use when the feature scope genuinely makes the question irrelevant; explain why.
4. Tailor each weak or missing audit question to the feature in simple language. Phrase it like a PM, designer, or founder could ask in a review.
5. Generate suggestions for the highest-risk gaps. Map each suggestion to:
   - user benefit
   - business benefit
   - likely metric impact
   - engagement or monetization lever
   - effort and risk
   - experiment, instrumentation, or qualitative validation
6. Prioritize the output. Start with Q1 revenue alignment and Q2 primary metric when unclear; otherwise prioritize the gaps most likely to affect activation, retention, trust, or conversion.

## Output Shape

Return the artifact in this order unless the user asks for a different format:

1. **Audit Verdict**: short judgment on whether the PRD is ready, risky, or missing strategic answers.
2. **Coverage Scorecard**: table with `Q`, `Simple feature-specific question`, `Coverage`, `Evidence or gap`, and optional `Score`.
3. **Questions To Ask Next**: plain-language questions tailored to the feature, grouped by product strategy, user behavior, UX, retention, and monetization.
4. **Suggestions**: prioritized recommendations mapped through founding-product-designer judgment: user value, business value, metric, engagement/monetization lever, tradeoff, validation.
5. **PRD Additions**: concrete sections, bullets, metrics, flow details, or experiments the PRD should add.
6. **Unknowns**: assumptions that should be validated before high-cost execution.

When screens or pages are in scope, include each screen's ten answers and resulting UX definition with the Coverage Scorecard. Do not replace these with an overall product verdict.

## Review Standards

- Separate what the PRD explicitly says from what is inferred.
- Do not invent analytics, user research, or revenue assumptions. Label inferred points clearly.
- Prefer a few high-leverage recommendations over a long list of generic UX advice.
- Tie every suggestion to a measurable outcome: activation, time-to-value, repeat usage, retention, trust, conversion, ARPU, LTV, CAC payback, or support load.
- When the PRD lacks evidence, recommend the smallest test that could improve confidence.
- Keep tailored questions simple, specific, and feature-aware.

## Resources

- `references/product-audit-framework.md`: the 17-question audit framework, PRD coverage criteria, scoring, tailored-question rules, and recommendation mapping.
