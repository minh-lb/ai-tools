# Verification criteria

Before reviewing, record the finite mandatory checklist and optional improvements. Each check needs an ID, authoritative source, expected outcome and evidence. PASS requires sufficient evidence; FAIL requires demonstrated mismatch; UNVERIFIED means missing/conflicting evidence or incomplete work. N/A is an exclusion with a justified reason, not a pass. Treat criteria material to the requested purpose as mandatory; optional polish cannot block acceptance. Do not impose irrelevant sections or subjective stylistic preferences.

| Criterion | Verify |
|---|---|
| Correctness | Facts, quantities, actors, conditions, exceptions, obligations and claims match authority. |
| Completeness | Map every in-scope requirement to a target location; identify omissions. |
| Consistency | Definitions, terminology, diagrams, tables, rules and dependent sections agree. |
| Traceability | Material claims have accessible authoritative evidence; references resolve. |
| Clarity | Audience can interpret and use content without material ambiguity. |
| Conciseness | Redundancy imposes concrete friction; retain required detail and context. |
| Testability | Normative requirements have observable outcomes where applicable. |
| Feasibility | Implementation claims are grounded in verified constraints and capabilities. |

Load only applicable profiles: [SRS](profiles/srs.md), [Basic Design](profiles/basic-design.md), [Technical Design](profiles/technical-design.md), [API Specification](profiles/api-specification.md), [Test Cases](profiles/test-cases.md), [User Guide](profiles/user-guide.md), [README](profiles/readme.md). Mixed documents may need more than one. For reports, verify data provenance, calculations, uncertainty and conclusions; for translations, verify meaning, negation, quantities and terminology against source. Profiles are conditional prompts, not mandatory section templates.

## False-positive prevention

Confirm the exact passage (or searched scope for an omission), applicable obligation and actual mismatch. Check definitions, exceptions, references, audience knowledge and source precedence before reporting. Do not label a design preference, alternative implementation, hypothetical risk or reader mistake a defect without evidence of material impact or violated requirement. Do not fabricate missing requirements. If evidence is insufficient, report UNVERIFIED only for relevant checks; otherwise omit speculation.
