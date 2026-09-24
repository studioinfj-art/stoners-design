# Instagram design fieldnotes

Reviewed 2026-09-19; updated 2026-09-24 in Safari. Sources: Rajat Patel (@designwithrajatpatel) and Rajan Dube (@rajanthedube).

Evidence boundary: these notes paraphrase readable captions, including profile-grid excerpts. The PRD questions caption was read in full on 2026-09-19. The UX metrics caption and all eight carousel slides were reviewed on 2026-09-20; the design-review prompts caption and all seven slides were reviewed on 2026-09-24. Other sources below retain their earlier caption-only depth. Reel audio and comment-to-DM resources are not claimed as reviewed. Treat the creator's advice as a contextual heuristic, not causal evidence or a universal rule. The application checks below are our synthesis. Preserve user intent, accessibility, and existing task constraints.

## Brief alignment before UI

[Rajat: questions before designing](https://www.instagram.com/designwithrajatpatel/reel/DWEawO9ikW7/) explicitly covers problem, success measure, specific audience, context of use, delivery priority, technical limits, timeline, scope, failures, and the definition of done. Full caption reviewed.

Application: extract these answers from an existing brief first. Resolve material contradictions before generating screens. Do not force the user to repeat information already supplied or turn every unknown into a blocking questionnaire. Keep delivery priority separate from the minimum quality and safety needed to ship.

## Interpret feedback before implementing it

[Rajan: senior feedback](https://www.instagram.com/rajanthedube/reel/DcMA-NZJ7tq/) distinguishes an exploratory suggestion from an actual requirement. [Rajan: feedback context](https://www.instagram.com/rajanthedube/reel/Dc3vuexo1GH/) contrasts contextual product knowledge with a brief comparative encounter.

Application: identify the problem behind a suggestion and whether it is a constraint, hypothesis, or preference. Weight feedback by relevance to the user/task, exposure, and evidence. An internal expert is not automatically more reliable than a novice: unfamiliar users can expose onboarding failures experts overlook. Record a testable issue and avoid treating job seniority as proof.

## AI breadth with accountable judgment

[Rajat: divergence and convergence](https://www.instagram.com/designwithrajatpatel/reel/Da7hNAVq2E8/) advocates AI for exploring directions while retaining responsibility for selection. [Rajat: trust matrix](https://www.instagram.com/designwithrajatpatel/reel/Da-dc8AqaJk/) and [cost of mistakes](https://www.instagram.com/designwithrajatpatel/reel/Da47Oi9KcPa/) connect task suitability with consequences of error.

Application: state selection criteria before comparing generated alternatives. Increase verification when failure is costly or hard to detect. AI critique can support a decision; generated personas, opinions, or polished screens do not become user evidence. Keep the chosen direction, rejected alternative, and reason in the decision record.

## Interpret engagement against the task

[Rajan: six UX metrics](https://www.instagram.com/rajanthedube/p/DcwCodcGHD7/) cautions on slide 4 that a longer session can mean a slower checkout, and on slide 6 that useful return frequency varies with product purpose. All eight slides and the caption were reviewed.

Application: specify whether more or less of each metric is desirable for this task before interpreting a change. Pair session duration with task completion and error/retry evidence; do not call longer time an improvement by itself. Choose a return window based on the natural recurrence of the user's need rather than borrowing a daily-use target from an unrelated product. These are diagnostic heuristics, not evidence of causal impact.

The carousel also presents retention, churn, engagement-score and lifetime-value formulas. They are not adopted here as universal definitions. Confirm the product's population, event, window and accounting definitions before calculating them; record unknown inputs instead of substituting a social-media example.

## Turn a pre-launch failure review into a test

[Rajat: design-review prompts](https://www.instagram.com/designwithrajatpatel/p/DbXvgUoiiYI/) uses assumption review, contrasting user situations and an imagined failed launch to challenge design decisions. Full caption and all seven slides reviewed on 2026-09-24; the separate comment-to-DM library remains unread.

Application: when a consequential feature still depends on uncertain behavior, imagine a plausible failed launch and work backward. For each material failure scenario, identify the assumption it depends on, the situation that would break it, the consequence, and a prevention or validation step before launch. For example, if adoption depends on users understanding a new setup concept, test unaided setup with the intended audience before treating onboarding copy as sufficient. Prioritize scenarios by consequence and uncertainty; a fictional postmortem does not establish their probability.

Use contrasting experience levels, time pressure or frustration only when relevant to the real audience. AI role-play can suggest where to investigate, but its predicted hesitation, trust or unspoken motives remain hypotheses. Check them through observed behavior, interviews or product evidence before reporting findings. Do not adopt the carousel's broad claims about what causes most UX problems or how closely AI simulates users as established facts.
