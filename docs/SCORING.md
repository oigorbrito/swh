# SWH selection rubric v1.0

Owner-approved weights, 2026-12-10. Candidate count is open. Apply identical criteria across candidates and retain a fixed-model baseline.

| Criterion | Weight | Evidence |
|---|---:|---|
| Economic efficiency | 35 | Cost per correctly solved task, including classifier, retries, cache and all model calls |
| Task quality | 25 | Verified task resolution rate, regressions, uncertainty |
| Adoption simplicity | 15 | Installation, integration effort, required changes, external prerequisites |
| Maintainability | 10 | Dependency closure, complexity, coupling, tests, upstream maintenance |
| Routing capability | 10 | Adaptation, escalation, confidence, flexibility, failure handling |
| Operational performance | 5 | Latency, throughput, memory, routing overhead |

Total: 100. For criterion score s in [0,10] and weight w, contribution is w*s/10. Sum contributions for a score out of 100.

The weights are fixed by the owner; the scoring anchors and normalization rules are provisional until documented before ranking. Record source, snapshot, scope, benchmark configuration, uncertainty and evidence type for each score. Never treat missing evidence as zero or as PASS; mark unscored criteria and report covered weight separately. Do not renormalize incomplete scores to 100 or declare a winner from incomplete noncomparable evidence. Real executions, replay, simulation and claims must remain distinct. Compare economics and quality under matched workloads, model pools, pricing, harnesses and verifier protocols; do not reward raw test counts as task quality. No new paid inference or training without authorization.

Feasibility gates and unresolved risks remain separate from the weighted score. No candidate is guaranteed a place or eliminated solely by size, language, or missing research artifacts. Sensitivity analysis may inform confidence but must not silently change owner-approved weights.
