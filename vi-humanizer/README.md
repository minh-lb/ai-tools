# vi-humanizer

An Agent Skill for natural Vietnamese writing and speech. Inspired by [blader/humanizer](https://github.com/blader/humanizer) (MIT). The rules, examples, and evaluation cases are designed specifically for Vietnamese rather than translated verbatim from the upstream skill.

## Installation

Copy the entire `vi-humanizer` directory into your agent's configured skills directory. For a project supporting `.agents/skills/`, run from the project root:

```bash
mkdir -p .agents/skills
cp -R /path/to/vi-humanizer .agents/skills/
```

Claude Code also supports `.claude/skills/`. For Pi, use the configured skills directory (for example, `.pi/skills/`). Consult your runtime's documentation for supported locations and invocation syntax.

## Modes

| Mode | Use for |
| --- | --- |
| `spoken` (văn nói) | Chat, conversation, dialogue, speeches, and presentation scripts. |
| `written` (văn viết) | Technical and business documents, emails, reports, and articles. |

Specify a mode or let the agent infer it from intended use. Mixed-mode text is processed section by section. Both modes share content-preservation and forms-of-address rules. The AI does not assume hierarchy; neutral phrasing is the default without an established address convention.

## Usage

- `Dùng vi-humanizer chế độ spoken để sửa tin nhắn này cho tự nhiên: ...`
- `Dùng vi-humanizer chế độ written để biên tập đoạn sau, giữ nguyên thuật ngữ kỹ thuật: ...`
- `Dùng vi-humanizer rà soát văn phong tiếng Việt của docs/SRS.md, không đổi yêu cầu nghiệp vụ.`

When integrating with `document-writer`, invoke this skill after drafting and before final verification. Do not invoke it on every chat turn; use it when Vietnamese editing is needed.

## Files

- `SKILL.md`: core instructions.
- `references/vietnamese-patterns.md`: shared patterns and examples.
- `references/spoken.md`: spoken Vietnamese.
- `references/written.md`: written Vietnamese.
- `evals/`: evaluation fixtures and rubric; do not load during ordinary editing.
- `LICENSE`: MIT, with upstream attribution.

## Status

Version 1.3.0 uses English instructions and evaluation guidance while retaining Vietnamese examples, linguistic expressions, and test fixtures. The language change has not been behaviorally benchmarked; no claim of superior performance is made.
