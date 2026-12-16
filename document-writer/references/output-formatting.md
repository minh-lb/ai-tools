# Output Formatting for Fast Reading

Choose the smallest useful structure. Do not impose a universal template.

| User request | Default presentation |
|---|---|
| Direct question | Answer in the first sentence; add one short explanation if needed |
| Explanation of technical behavior | What it means → why it matters → essential caveat |
| Recommendation or comparison | Recommendation → key reason → relevant alternatives/trade-offs |
| Task status | Done/not done → actual evidence/checks → blockers or next action |
| Review findings | Severity → location/evidence → impact → corrective action |
| Requested documentation | Clear purpose → essential facts/decisions → actionable or verifiable details |

## Formatting rules

- Use headings only when they separate meaningful topics; avoid a heading for a one-sentence answer.
- Prefer prose for one connected idea, bullets for separate items, numbered steps for sequences, and tables only for genuine comparisons.
- Put the main point first. Keep the strongest evidence close to the claim it supports.
- Highlight sparingly: bold key decisions, risks, or outcomes; do not bold entire paragraphs.
- Avoid filler sections such as "Introduction", "Conclusion", and "Additional information" unless they add real value.
- Do not reproduce raw logs, full file listings, long code snippets, or exhaustive alternatives unless the task requires them; summarize and reference evidence.
- Preserve the user's language and any existing document style. Do not introduce frontmatter, new files, special formats, or translations unless requested or required by the project.
- Exact-output requests (e.g., JSON only, section only, verbatim quote) override generic presentation preferences. Return no preamble, wrapper, or extra fields.
- Complete documents and technical/legal/operational instructions may need more detail; readability does not justify missing required content.

## Layered reading for long documents

Design for three reading paths, not a mandatory three-section template.

| Reading path | Reader needs | Presentation |
|---|---|---|
| Scan (roughly 30 seconds) | Purpose, key outcome or decision, material risk, open issue, required action | Opening and informative headings; short takeaways if useful |
| Understand (roughly 2 minutes) | Scope, impact, rationale, and material trade-offs | Focused sections in order of reader importance |
| Inspect or execute (as needed) | Exact requirements, conditions, exceptions, steps, evidence | Authoritative sections with accessible references |

Time budgets are illustrative design targets, not measured guarantees or word limits. For a procedure, present prerequisites, warnings, and steps in safe execution order. Do not separate applicable exceptions or warnings from the instructions they qualify. A standalone overview must not replace complete required content. Do not repeat every detail at each layer.

## Scannable structure

- Prefer informative headings: "Invoice publication requires manager approval" rather than "Authorization" if the former accurately reflects the rule and the template permits it.
- Put the takeaway in the first sentence of a substantive paragraph; keep supporting details close. Example: "Redis is proposed to reduce repeated database queries. The performance impact has not been measured."
- Group related rules and exceptions. Use consistent terminology and a stable structure for recurring document types; do not force a shared template across different genres.
- Use a table for genuine comparisons or a diagram for complex flows when it reduces reading effort. Keep necessary conditions and decisions accessible in text; never use visuals as a substitute for precise requirements.
- Use a short table of contents or links to sections for long documents when the reader benefits from navigation. Verify destinations and preserve mandatory headings.
- For change reports, present the delta first: what changed, why it matters, and what requires attention. For a requested complete revised document, deliver the complete document instead of replacing it with a change summary.

## Reviewability

Readers should quickly see: **result**, **reason/evidence**, **material risk or limitation**, and **next action** if applicable. If one element is irrelevant, omit it rather than filling a template with empty content.

For long documents, scan the opening, headings and selectively emphasized text. Check that they reveal the main message and make material risks, decisions, and action items easy to locate without overclaiming. Then read the relevant detail sections to verify that they preserve required conditions, exceptions and evidence. Do not claim human reading speed or comprehension was measured without an actual reader test.
