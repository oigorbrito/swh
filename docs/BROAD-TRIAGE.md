# Broad candidate triage — source evidence

All eight previously unaudited candidates were inspected at pinned documentation/manifests; no new independent test PASS is claimed.

| Candidate | Verified source finding | Next evidence gap |
|---|---|---|
| AgentOpt | README explicitly labels dynamic routing under development; seven core Python dependencies; configuration selection is distinct | Inspect routing API and original offline tests; distinguish optimizer from runtime router |
| ACRouter | Core replay package declares no mandatory dependencies; optional benchmark requirements include sklearn, torch and transformers | Run original core replay, verify verifier feasibility and artifact provenance |
| vLLM Semantic Router | README documents standalone gateway and CPU decision model; Go 1.25 module with extensive dependencies | Scope native components, weights and supported standalone smoke |
| SkillOrchestra | README exposes explore/learn/select/test phases and cost weighting | Recover trained handbook and inference contract; no new training |
| xRouter | Archived research upstream with training framework | Verify inference checkpoint and deployment path |
| Router-R1 | README links published model/dataset collection and QA training workflow | Verify artifact licenses and agent-task relevance |
| LLMRouter | Unified library; 20 direct package dependencies; original CI runs two lightweight test files only | Run that limited scope; method-level provenance and weight audit |
| ORBIT | CPU CI installs torch/torchvision, requirements-ci, original unittest suite; RouteFM and SAVERouter pinned upstream dependencies | Run original CPU scope when feasible; distinguish platform from policies |

Sources: pinned README/manifests and CI files in candidate registry. Method entries extracted in methods-discovery.json (20 LLMRouter rows including two fixed baselines, 29 ORBIT entries; overlap not counted as distinct candidates). No saturation claim. Six additional original upstream commits verified. AgentOpt routing maturity is a scope caveat, not a rejection.
