# Prompt Patterns

Use this reference when deciding how to turn a desired output into a prompt. Keep the final prompt focused on the user's outcome rather than naming the pattern unless the user asks for an explanation.

## Pattern Selector

| User need | Use this pattern | Prompt ingredients |
| --- | --- | --- |
| Simple rewrite, extraction, or formatting | Direct instruction | Task, source, constraints, output format |
| Expert judgment or domain framing | Role plus task | Role, context, task, decision criteria, output format |
| Match a specific style or structure | Few-shot | 1-3 examples, traits to preserve, new input, constraints |
| Consistent scoring, review, or grading | Rubric-first | Criteria, scale, evidence requirements, final format |
| Complex analysis or planning | Decomposition | Stages, intermediate checks, synthesis rules, final output |
| Unclear or underspecified request | Clarifying gate | Up to two questions, fallback assumptions, final prompt |

## Desired-Output Extraction

When the user gives a target result or sample output, extract:

- Artifact: email, code, brief, image prompt, table, checklist, strategy, report, etc.
- Audience: who will read or use it.
- Purpose: what the output should cause or decide.
- Structure: sections, order, schema, headings, length.
- Style: tone, vocabulary, sentence rhythm, density.
- Evidence: source material, data, citations, examples, files, or external lookup.
- Boundaries: what to avoid, what to exclude, what uncertainty to disclose.
- Acceptance checks: how the user will know it worked.

## Prompt Template

```text
You are {role}.

Context:
{context}

Task:
{specific action and final artifact}

Requirements:
- {requirement 1}
- {requirement 2}
- {constraint or exclusion}

Output format:
{format, sections, schema, length, tone}

Quality bar:
Before finalizing, check that the answer {acceptance criteria}.
```

Remove sections that do not add value. Do not include a role if the task is already obvious.

## Few-Shot Template

```text
Use the examples to learn the output pattern. Preserve structure, tone, and level of detail; do not copy facts.

Example 1
Input: {input}
Output: {output}

New input:
{new input}

Return only the new output in the same style.
```

Use few-shot prompting when format or voice matters more than general instructions.

## Rubric Template

```text
Evaluate {artifact} using this rubric:
- {criterion}: {definition}
- {criterion}: {definition}

For each criterion, provide:
1. Score: {scale}
2. Evidence: quote or summarize the exact basis
3. Fix: concrete improvement

End with the highest-priority changes only.
```

Use rubric-first prompting when the user needs repeatable assessment or review.

## Common Fixes

- Vague: "Make this better."
  Better: "Rewrite this for CFOs, keep it under 180 words, preserve all numbers, and end with one decision request."

- Vague: "Create a report."
  Better: "Create a 1-page executive report with Summary, Evidence, Risks, Recommendation, and Next Steps. Use only the attached notes."

- Vague: "Think step by step."
  Better: "Analyze the options privately, then return only the final recommendation with the top 3 reasons and risks."

- Vague: "Be creative."
  Better: "Generate 10 options that avoid cliches, use concrete nouns, and vary structure. Then shortlist the 3 most distinct options."
