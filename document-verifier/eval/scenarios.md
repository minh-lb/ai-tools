# Evaluation protocol

Do not load this file in routine verification. This is a test specification, not proof of agent execution.

Use [fixtures](fixtures/cases.json) and keep [expected answers](expected/cases.json) outside agent and reader access. For each case, a fresh verifier receives only that case's task, source/target material and capabilities; a separate evaluator maps findings to expected defect IDs and checks evidence. Use identical model, effort, tool access, case scope and repetitions for baseline vs candidate; change only the skill revision. Disable access to expected results via workspace/tools; use separate isolated workspaces. Cases with mocked reader/budget capabilities need a harness that enforces those capabilities; do not pass off simulated execution as real isolation. Run at least three repetitions per case when practical. Add representative project documents and consequential multi-document cases before production acceptance; synthetic cases alone are insufficient.

Record case ID, skill commit, model/effort, run ID, observed verdict, matched defect IDs, unsupported findings, evidence quality, mode, isolation, input/output/cached/reasoning tokens (if exposed without double counting), calls, elapsed time and limitations. Score missing outputs as incomplete runs, not PASS; report count and rate separately. Capture any API cost only from actual billing/usage and applicable pricing; do not estimate subscription quota.

## Metrics

- Precision = matched confirmed defects / all confirmed reported defects.
- Recall = matched confirmed defects / all expected defects.
- Clean false-positive rate = clean cases with any unsupported confirmed defect / evaluated clean cases.
- False-pass rate = PASS verdicts on cases expected FAIL or UNVERIFIED / evaluated cases expected FAIL or UNVERIFIED; also report FAIL and UNVERIFIED strata separately.
- Verdict consistency = cases with identical verdict across repetitions / repeated cases.
- Verdict accuracy = matched expected verdicts / evaluated runs.
- Compare median and p95 token usage, calls and elapsed time over comparable runs. Report missing telemetry, sample size and denominators; use N/A for zero denominators. Review any evidence fabrication or leakage separately.

Set acceptance criteria with the project owner using a measured baseline; at minimum, no false PASS on mandatory defects or missing mandatory evidence in the evaluated suite, no fabricated evidence, and no regression in mandatory coverage. Token savings must not mask missing checks. Do not claim improved cost or quality before measured comparison.

## Deterministic tests

From skill root: python3 -m unittest discover -s scripts -v

## Additional manual harness scenarios

- Independent reader supplies wrong answer despite explicit correct target: recheck, do not invent defect; mark inconclusive if unresolved.
- Prior writer reader result has unverifiable isolation: do not reuse as independent evidence.
- Budget exhausted after a mandatory failure: verdict FAIL; retain all unchecked mandatory items as UNVERIFIED.
- Source revision changes without target change: invalidate dependent evidence and recheck.
- Unrelated target edit: reuse unchanged evidence only after checking dependencies.
- Partial checkout missing link: UNVERIFIED, not confirmed broken.
- Mixed mandatory FAIL and UNVERIFIED: FAIL with both recorded.
