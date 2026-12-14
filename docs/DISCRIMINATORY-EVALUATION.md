# Discriminatory evaluation — owner direction 2026-12-11

Replace broad regression accumulation with targeted falsification. For each experiment freeze candidate revision, hypothesis, expected counterexample, observed result, disposition, and reopening condition before execution. Use existing tests only when they discriminate a decision. Do not repeat generic green suites except for regression on material changes.

E1 policy identity: prove deployed policy and artifact match claimed economic results. Missing identity suspends that claim, not all project implementations.
E2 adoption: original policy must be usable without new training or router reconstruction under current authorization.
E3 economics: paired CPA including all calls, cache, attempts and failures; a demonstrably non-beneficial policy may leave the cost-saving shortlist, not a universal rejection.
E4 quality: unchanged SCORING.md paired 95% CI and -3 pp margin. Missing evidence is inconclusive.
E5 adaptive external-agent routing: verify relevant execution-context changes alter routing where the original policy promises it.
E6 context/tool preservation: targeted counterexamples for wrong response/model attribution, state loss, tool sequence and unsafe retries block the affected integration path.
E7 adoption/maintenance: measure required changes and operational prerequisites; no arbitrary language or size rejection.

A failed concrete contract blocks the affected policy/path until a verified fix. Missing evidence suspends qualification after bounded targeted investigation; do not call it statistical inferiority. No new hard numerical thresholds or scoring weights. Keep discovery open and preserve alternatives with reopening evidence.

## First targeted experiment
ACRouter pinned e43839edb0d5d0a9feec2f7078019406ab4d64bd, src/acrouter_repro/inference.py: run_with_verifier picks max attempts by resolved, score, apply_ok; final_response returns attempts[-1]. Hypothesis: a better early unresolved attempt can be selected while a later worse response is returned. Control: successful early attempt returns matching model/response. Test original API with synthetic callbacks, no grading labels or model calls. A reproduced mismatch is E6 GAP for this API path; conditional candidate suspended from adoption until corrected, not a rejection of other upstream integrations. External verifier support exists in sandbox_verifier.py; benchmark-equivalent live verifier not established.

Remaining targets: UncommonRoute dynamic identity; Jev decision overhead and released model identity; Switchyard all-in CPA coverage; vLLM real matched agent-task economics. No new paid inference or training.

Current focus: the decision register supersedes historical remaining-target lists. Do not reopen suspended router paths without a specific incremental benefit hypothesis for a shortlisted harness.
