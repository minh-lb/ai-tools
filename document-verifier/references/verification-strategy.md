# Verification strategy

Choose by impact, complexity, evidence availability and requested rigor, not length alone.

| Mode | When | Execution |
|---|---|---|
| QUICK | Low-risk, narrow change or simple reference check | One coordinator; deterministic checks and targeted semantic review. |
| STANDARD (default) | Ordinary business or technical documents | Coordinator; delegate a bounded independent task only if needed. |
| DEEP | Consequential, cross-system, high-risk, disputed or complex documents | Coordinator plus scoped independent reviewers as needed; require isolated reader for consequential documents or explicit request. |

Escalate if material cross-dependencies, uncertainty, conflicting evidence or independent checks warrant it. Modes change execution cost, never the mandatory criteria or verdict. Explicit independence requirements override mode. No fixed number of agents; avoid duplicate coverage and parallel agents reading identical context without a reason.

## Cost controls

- Use the configured model/effort policy; select the least capable permitted model that reliably handles the task, and escalate for ambiguity, difficult logic or consequential decisions. Do not hardcode vendor models, effort labels or prices. If model selection is unavailable, continue and disclose.
- Use deterministic tools first, load the relevant references/profile only, read sources once where possible, and share compact source/check IDs and relevant excerpts. Give reviewers exact assigned checks, authoritative evidence and needed dependencies; require compact structured findings. Do not truncate required context to fit a budget. The isolated reader must receive the intended reader's complete material, not a cherry-picked excerpt.
- Honor user token/time/call budgets; plan allocations and reserve capacity for consolidation. Use runtime counters when available; otherwise use estimates or explicit call/round caps and label them as such. Do not claim an enforceable hard token cap without runtime support. If a budget is exhausted, stop and record incomplete mandatory checks as UNVERIFIED.
- Avoid a second reader test only when existing evidence satisfies the same independent protocol, questions, scope, target/source revisions and isolation requirements. Writer self-review is not a substitute.
- Stop once all required checks are conclusive. A known FAIL does not justify skipping remaining requested checks, unless the user requested fail-fast or an explicit budget/blocker requires stopping. Record what was not checked. Re-verify incrementally using the evidence ledger.

For routine verification, do not load evaluation files. Measure observed input/output/cached/reasoning tokens separately if exposed; do not infer API cost or subscription quota from text length. Report model, calls, elapsed time and measured usage only when available.
