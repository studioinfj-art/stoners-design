---
name: prompt-from-output
description: "Turn a user's desired output into a clear, testable AI prompt using prompt-engineering practices: clarify the goal, infer or ask for missing output requirements, choose an appropriate prompt pattern, specify context, role, task, constraints, format, examples, and quality checks. Use when the user asks to write, improve, debug, evaluate, or reverse-engineer prompts from an intended result, sample output, task brief, rubric, content style, or automation outcome."
---

# Prompt From Output

## Overview

Use this skill to work backward from the user's desired result into a prompt that is specific, grounded, and easy to evaluate. Prefer a finished prompt over generic prompt-writing advice unless the user explicitly asks to learn the concepts.

Source basis: IBM SkillsBuild course page for "Prompt Engineering: Shaping Better AI Responses" describes selecting prompt techniques for tasks, using different prompt types, and applying effective prompt-writing practices. The private training-instance lesson text may not be available; do not imply hidden course content was accessed.

## Workflow

1. Capture the desired output.
   - Identify the target artifact, audience, channel, tone, length, format, and success criteria.
   - If the user provides a sample output, extract visible traits: structure, vocabulary, level of detail, voice, constraints, and omissions.
   - If a missing detail materially changes the prompt, ask at most two focused questions. Otherwise make a reasonable assumption and label it.

2. Choose the prompt pattern.
   - Use direct instruction for simple transformations or well-defined deliverables.
   - Use role plus task for domain-heavy outputs where expertise, judgment, or style matters.
   - Use few-shot examples when the user wants a repeatable style or format.
   - Use rubric-first prompting when quality, grading, or consistency matters.
   - Use decomposition when the output needs analysis, planning, synthesis, or multiple stages.
   - Read `references/prompt-patterns.md` when selecting between patterns or writing examples.

3. Build the prompt.
   Include these blocks when relevant:
   - Context: what the model needs to know, including source material boundaries.
   - Role: only when it changes the expected behavior.
   - Task: the concrete action and final deliverable.
   - Requirements: must-haves, exclusions, assumptions, and constraints.
   - Output format: headings, schema, table columns, word count, tone, or file type.
   - Examples: input/output pairs or a style sample when helpful.
   - Quality checks: criteria the answer must satisfy before finalizing.

4. Make the prompt testable.
   - Replace vague words such as "good", "professional", or "detailed" with observable criteria.
   - Specify what to do with missing information: ask, assume, or proceed with caveats.
   - State whether the model should cite sources, use tools, browse, edit files, or avoid external knowledge.
   - Add negative constraints for common failure modes, such as "do not include explanatory notes in the final output."

5. Return a concise package.
   - Provide the final prompt first.
   - Add a short "Why this works" note only if useful.
   - If the request is for a reusable prompt, include placeholders in braces, for example `{audience}` or `{source_text}`.

## Helper Script

For straightforward cases, use the script to generate a first draft. Replace `<skill-directory>` with the installed folder containing this SKILL.md:

```bash
python3 <skill-directory>/scripts/build_prompt.py \
  --desired-output "A concise investor update email" \
  --audience "Seed investors" \
  --tone "direct and confident" \
  --format "Subject line plus email body" \
  --constraints "Under 250 words; include metrics and asks"
```

Treat the script output as a draft. Edit it for task-specific context, examples, and quality checks before sending it to the user.
