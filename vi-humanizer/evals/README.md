# Behavioral evaluation

`cases.json` contains 28 Vietnamese scenarios with inputs, reference outputs, and case-specific checks. Reference outputs are illustrative, not unique correct answers; judge semantic equivalence rather than exact text matching. The fixtures remain in Vietnamese.

## Procedure

1. Run each case in a fresh session with the same model, effort, configuration, and request, without loading the skill (baseline).
2. Repeat with `SKILL.md` loaded; load references only when needed. For stability estimates, use at least five independent runs per case and variant.
3. Do not expose `expected` or `checks` to the editing agent. Provide only `request` and `input` as the editing task and source data.
4. Give an independent reviewer the input, output, and checks; conceal variant labels and randomize order. Prefer native Vietnamese human reviewers with relevant domain expertise when available.
5. Compare numbers, code, URLs, and protected regions exactly where possible; judge meaning by reading and comparison. Do not use AI detectors as the main metric.

## Rubric

| Criterion | Scoring |
| --- | --- |
| Content preservation | Pass/fail: all mandatory checks pass, no new facts or lost conditions. |
| Naturalness | 1–5: idiomatic Vietnamese appropriate to context. |
| Clarity | 1–5: understandable, logical, no new ambiguity. |
| Concision | 1–5: sufficient information without redundancy; leaving text unchanged is valid. |
| Mode, voice, and terminology | 1–5: appropriate spoken/written mode, address, genre, and consistent terminology. |
| Cost | Record input/output tokens, elapsed time, and review rounds when measurable. |

Proposed release gate: 100% content-preservation passes in observed runs, no critical errors, mean score of at least 4/5 in each qualitative criterion, and overall quality at least as good as baseline. These are proposed thresholds, not measured results.

## Instruction-language A/B test

To compare English instructions (v1.3.0) with Vietnamese instructions (v1.2.0), keep the fixtures, model, effort, tools, and output language fixed. Run the same blind rubric on both variants and report per-case preservation, naturalness, address, cost, and any differences in reference loading. Do not assume English instructions perform better without measurements.

## Status

The cases are designed fixtures, not benchmark results. Structural checks cover YAML, JSON, file layout, and references. No baseline, independent behavioral review, or instruction-language A/B benchmark has been run.
