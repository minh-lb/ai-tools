# Quality Checklist

Apply proportionately and silently before delivering the answer or document.

| Check | Pass condition |
|---|---|
| Document scope | Every optional section serves a distinct purpose; mandatory sections remain; necessary references are accessible |
| Relevant | Each substantive item passes the Information Admission Gate; scope and abstraction suit the intended document and audience |
| Understandable | The intended reader can explain the main point without unnecessary jargon or repeated lookups; specialist terms remain precise |
| First-read comprehension | Material questions are answered in context; actors, conditions, outcomes, and exceptions are clear; unresolved decisions are explicitly marked |
| Style fit | Natural wording, appropriate register, consistent terminology, and logical flow. Retained English terms suit the reader or help with lookup, and necessary unfamiliar terms are explained at first use |
| Concise | No material filler or unneeded detail; each substantive paragraph adds relevant meaning, evidence, or needed context |
| Deduplication Check | No unnecessary repetition of meaning across paragraphs, sections, summaries, tables, diagrams or accessible authoritative documents. Unique details, traceability and justified repetition remain; conflicts are explicitly resolved or flagged; references are usable |
| Reading effort | Main message is identifiable; information follows reader needs or safe execution order; related rules and exceptions are together, with no unnecessary cross-section reconstruction or overloaded paragraphs |
| Natural prose | No material staged emphasis, mechanical rhythm, unsupported inflation or decorative formatting; purposeful style and technical precision remain |
| Accurate | No invented facts; essential conditions, exceptions, and technical identifiers remain intact |
| Source Grounding Check | Material claims map to inspected supporting content or explicitly supplied facts; unverified reports, inferences, assumptions, proposals and unknowns are labeled; source locations and citations are real and support the claim |
| Reviewable | The result, impact, decision, risk, and next action are easy to locate when relevant |
| Contract-compliant | Requested language, exact schema, structure, completeness, and no-extra-text constraints are respected |

## Hard Failure Conditions and severity

- **Blocker (hard failure):** Fabricated requirement, data, source, citation, evidence or verification; material assumption presented as fact; source distortion; missing mandatory fact/condition/risk; malformed required output; wrong or missing answer.
- **Major:** Reader cannot identify what matters, what to do, or why the result follows; excessive jargon or noise hides key information.
- **Minor:** Cosmetic layout or a small wording improvement that does not affect meaning.

Fix blockers and majors before delivery. If evidence is unavailable, disclose the material blocker and provide only a clearly scoped partial draft where useful; do not claim a pass. No writing-quality score can compensate for a hard failure. Avoid stylistic churn when the text already meets the reader's purpose.

## Practical self-review

1. Read just the opening: does it answer the request?
2. Apply Content Deduplication and the Deletion Test from [information filtering](information-filtering.md) to optional sections, then paragraphs and sentences. Compare equivalent and partially overlapping claims; preserve their unique details and required IDs. Check paragraph focus, reader effort, mandatory coverage and reference usability.
3. Check [writing style](writing-styles.md): register, terminology, flow and structure; define unfamiliar terms once where needed. Fix material reading friction, not stylistic preferences.
4. Apply the Source Grounding Check after editing. Inspect the actual supporting source (not a path, title or AI summary alone). For consequential claims keep a compact source location, e.g. requirement ID, file/section, code location, or observed test output. Use the user's supplied facts as stated; do not claim separate verification. Mark essential missing evidence and omit unnecessary unsupported details. Check for added or lost material claims, altered conditions, exceptions, obligations, numbers, negations, ordering or evidence. Preserve exact literals and required formatting. For substantial prose edits consult [natural writing patterns](natural-writing-patterns.md).
5. Check exact output restrictions and requested scope.
6. For complex or consequential documents, check the [Independent Reader Review](independent-reader-review.md) activation and limits before reviewing. Reuse an equivalent review when available, and follow the documented fallback if independent review is expected but unavailable.

**Boundary:** Use this checklist to assess communication quality. For review-only requests, report findings and leave source files untouched. Use [scenario evaluation](../eval/scenarios.md) to test model behavior.
