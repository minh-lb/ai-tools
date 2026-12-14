# Evidence and traceability

Maintain a compact check ledger in working context or an authorized report destination; do not write into the target document. Use stable requirement and check IDs; preserve IDs across revisions where meaning is unchanged. Multiple checks may map to one requirement; cross-check coverage against the complete in-scope requirement list.

Suggested record fields:
- check_id, requirement_ids, mandatory, criterion, expected_outcome
- target_revision, target_locator (file/section/line/table), source_revision, source_locator
- status (PASS/FAIL/UNVERIFIED), evidence (short excerpt, reproducible command/result or precise reference)
- dependency_ids, method, finding_id (if any), limitation

Pin target and source revisions by commit, hash, version or timestamp when available. Do not claim a fingerprint that was not computed. For missing requirements, cite the authoritative rule and searched target scope; do not invent a target line. For conflicting sources cite both. For tool output record the actual command and result, not intended execution. Do not treat a script's narrow PASS as semantic proof. Store only evidence necessary to reproduce the conclusion and avoid unnecessary sensitive content.

Reuse only if the exact evidence remains applicable to the new revision, requirement, source and dependencies, including relevant reader-accessible materials. A changed source or uncertain impact invalidates dependent checks even if target text is unchanged. If revisions cannot be reliably compared, expand scope. Track invalidated/rechecked/reused checks separately; report unresolved coverage. Existing independent review may be reused only if isolation and protocol evidence are verifiable.
