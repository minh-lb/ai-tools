# Information Filtering

## The filter

Apply the Information Admission Gate before drafting: what required field or concrete reader question, decision, action or verification does this item serve? If none, remove it even when true or unique. Classify candidate content by its role:

| Class | Meaning | Action |
|---|---|---|
| Essential | Answer, decision, effect, required action, material constraint, important risk/exception, or evidence needed to trust the claim | Keep, put first |
| Supporting | Short explanation, cause, comparison, example, or technical detail that materially improves understanding | Condense; include only as needed |
| Reference | Useful detail, evidence, or background needed for deeper inspection rather than the immediate reading path | Place later or link to an accessible authoritative source; retain inline if needed for correct action or standalone use |
| Noise | Restated prompt, generic introduction, repeated conclusion, obvious advice, speculative detail, irrelevant architecture, internal process narration | Remove |

**Deletion Test:** For optional content, ask whether removing it changes the reader's understanding, decision, action, or ability to verify; or introduces ambiguity or risk. If none apply, remove or consolidate it. Never delete required content or justified repetition (e.g. a safety-critical rule in a standalone procedure).

## Noise Detection

| Noise | Remove when | Keep when |
|---|---|---|
| Generic background or benefits | Familiar, promotional or unrelated to a decision | Context or supported benefit changes understanding or choice |
| Unnecessary rationale or examples | Merely explain an obvious rule | Resolve ambiguity or explain a material trade-off |
| Speculative scope | Unrequested possibilities or guesses | Explicitly requested proposals, clearly labeled |
| Wrong abstraction level | Architecture in a business spec, code in a functional flow, REST tutorial for engineers | A required constraint, contract or necessary cross-layer detail |
| Process narration or structural filler | Describes writing activity or adds ceremonial headings | Necessary evidence, limitations, navigation or mandatory fields |

When removing true but irrelevant source details, preserve all mandatory coverage. Use [writing styles](writing-styles.md) to select depth.

## Apply in order

1. Determine the reader's real question and required deliverable.
2. Identify the smallest set of facts needed to answer it correctly.
3. Preserve any condition or uncertainty that changes the outcome; a brief but misleading answer fails.
4. Remove repeated statements, generic background, filler and side topics.
5. Move useful reference details after the main answer or into accessible references when this reduces reading effort. Keep required details in their authoritative sections; omit irrelevant details entirely.
6. Verify that every retained detail serves the question.

## Non-removable information when relevant

- Constraints, permissions, eligibility, scope, and exceptions that change the result.
- Safety, security, data-loss, migration, compatibility, or operational risk.
- Evidence and its limits, including a failed, skipped, or unperformed check.
- Consequential uncertainty, assumptions, dependencies, and next actions.
- Exact values, error codes, APIs, field names, or commands essential to the user's task.

Do not replace specific technical facts with vague claims like "works correctly." For requested complete documents or audits, completeness of the authorized scope takes priority over brevity. Condense *presentation*, not required coverage.

## Avoid over-filtering

Do not automatically truncate to a word count or a fixed number of bullets. Do not remove negative cases, counterarguments or caveats solely because they make the output longer. Never hide a material unresolved problem in a footnote. 

## Document-level filtering

Before drafting, map mandatory facts to the smallest set of useful sections. Apply the Deletion Test to optional sections; merge sections that answer the same question unless the format requires them. Stop when the intended reader can use the document.

## Content Deduplication

| Pattern | Treatment |
|---|---|
| Identical wording or paraphrase | Keep one authoritative statement of the meaning. |
| Partial overlap | Consolidate shared information; keep distinct actors, conditions, scopes, obligation levels, exceptions, evidence and outcomes. |
| Overlapping sections, summaries, tables or diagrams | Assign the full detail to its canonical section; use only the takeaway or a useful reference elsewhere. Preserve mandatory headings and the mapping from each traceability ID to its shared and unique requirements. |
| Repeated content across documents | Link to verified authoritative material accessible to the intended reader, with enough local context. Do not remove content required for standalone use or alter other documents outside the task. |
| Apparent duplicate with conflicting values or rules | Use verified source precedence if established; otherwise flag the conflict or unresolved decision. Never merge incompatible facts into a guessed rule. |

Allow bounded repetition when the reading path needs a short overview, when a critical warning must accompany an action, or when the output contract requires independent sections. Do not count necessary terminology, identifiers, quotations or standardized normative wording as redundant merely because they recur. Avoid replacing a short useful rule with a costly cross-reference.

## Information density

Give each paragraph one main idea. Keep sentences that add distinct relevant facts, evidence, or necessary context; combine restatements and replace generic benefits with supported, concrete details. Split unrelated ideas rather than compressing them into a dense sentence. For a procedure, keep conditions and exceptions next to the applicable step. Judge density by useful information per unit of reading effort, not by character count or a mandatory paragraph length. Use prose, bullets, or tables according to the relationships between facts.
