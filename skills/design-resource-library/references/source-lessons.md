# Source lessons and review boundaries

Reviewed 2026-10-23. The seven-position [Instagram post](https://www.instagram.com/p/DeTqN3uEidC/) was inspected in Safari. Positions 1 to 5 are static slides; position 6 demonstrates GradienTool; position 7 promotes 72pt. The video portions were sampled visually, not transcribed as complete media.

## Main resources

- [Design Engineer Tools](https://designengineer.tools/) is a category directory. Use it to find a tool for a specific task, not as a requirement to add every library to a project. Its outbound entries are indexed in sites.json with direct-page availability. Alternative browsers are catalog entries only; Safari remains the user's browser.
- [UI Land](https://ui.land/) combines practitioner interviews and a resource list. All six interview texts and the resource index were read. Linked homepages were checked at overview depth; this does not establish full course, article archive or paid-content coverage.
- [Remediate](https://www.remediate.ski/docs/install) provides in-app React feedback with screenshots, recordings, voice and annotations. Use it when feedback capture is actually needed. The docs distinguish client capture from the server endpoint. Submission content uses `submission.items`, and files are a Map. Choose and verify the destination before wiring data capture. Mobile Safari screen recording is not supported according to the documented requirements; cross-origin content can be absent from screenshots.
- [UI Skills](https://www.ui-skills.com/) is a curated registry. Its [MCP](https://www.ui-skills.com/mcp/docs) exposes `list_skills` and `get_skill`. The client logos in slide 5 are agent integrations, not separate design MCP servers. Initialization, tool listing and both tool calls were tested successfully. Local installation status is recorded separately from live catalog availability.
- [GradienTool](https://www.gradientool.com/) supports linear, radial and orbit layouts, layered shapes, color, grain and animation. Safari controls expose separate color and structure randomization, locks, PNG/JPG, transparent PNG and self-contained HTML export. Use controlled variations: keep approved colors while exploring geometry, or preserve geometry while testing colors. Review text contrast after placing an asset into a design. Export code is an option, not proof of production suitability.
- [72pt](https://72pt.app/) belongs in the typography library. It supports browsing and comparison; Mac font installation is a Pro feature. Its [support page](https://72pt.app/support) states that each font's original license governs usage. The app was not purchased or installed in this task.

## Lessons to apply

These are short, task-specific interpretations of the interviews, not universal rules or verified claims about the authors' current jobs.

- [Nanda](https://ui.land/interviews/nanda): study why a reference works, include inspiration outside software, and make motion earn its place. In repeated interactions, prioritise speed and clarity.
- [SJ Zhang](https://ui.land/interviews/sj-zhang): assess quality against user needs, business constraints and implementation effort. Before shipping, check whether the change preserves trust and improves the existing experience.
- [Sam Selikoff](https://ui.land/interviews/sam-selikoff): a polished interaction should help someone reach an outcome. Examine real content, type, spacing and state transitions rather than treating animation alone as quality.
- [Brotzky](https://ui.land/interviews/brotzky): preserve design intent through implementation, replay transitions and fix basic alignment and typography before decorative additions.
- [Paco Coursey](https://ui.land/interviews/paco-coursey): treat speed, consistency and detailed interaction behavior as design work. Prototype real behavior and check keyboard and mobile use.
- [Rauno Freiberg](https://ui.land/interviews/rauno-freiberg): explore in the actual medium early and distinguish a convincing prototype from production readiness. A short working demonstration can reveal issues a static composition hides.

## Selecting skills without conflicts

Keep each imported skill scoped to its stated use case. Several catalog entries only produce audit plans. Do not select those as the sole workflow for a requested direct edit. Some sources prescribe exact curves, type rules or preferred stacks; the user's brief, approved tokens and platform constraints take precedence. For polish, judge optical alignment and nested surfaces in rendered context. For motion, test interruption, repeated activation, reduced motion and touch behavior. For typography, load real faces and verify wrapping with real content.

Some catalog paths are stale or have been consolidated by their authors. The install manifest records the current source and mapping. A link, static scan or downloaded skill is not a guarantee of quality or correctness; load and evaluate the relevant source when applying it.
