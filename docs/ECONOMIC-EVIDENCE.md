# Published economic evidence — preliminary extraction

These are upstream-reported outcomes, not independently reproduced SWH task results. Do not rank across different workloads. The initial quality gate requires paired uncertainty, not just point estimates. Cost per solved task (CPA) savings differ from total spend savings.

## Switchyard

Source: https://github.com/NVIDIA-NeMo/Switchyard/blob/f4ecad910e0a6889870ae638f1f7964566729d65/docs/benchmarks.md

DeepSWE v1.1, 113 tasks, three attempts each, Codex CLI 0.158.0, GPT-6 Astra/Luna at max reasoning. Costs are estimates, exclude grading and infrastructure. Reported totals:

| Policy | Solved/339 | Spend savings | CPA savings (derived, approximate) | Delta quality pp |
|---|---:|---:|---:|---:|
| Astra | 245 | 0% | 0% | 0 |
| Luna | 212 | 96.4% | 95.84% | -9.73 |
| Plan/Execute | 235 | 82.1% | 81.34% | -2.95 |
| Composite | 245 | 28.7% | 28.7% | 0 |
| Stage | 247 | 22.6% | 23.23% | +0.59 |

CPA saving calculated as 1 - (1-spend saving)*baseline solved/router solved. Rounded source savings; matched cost coverage requires further verification. Composite includes measured Plan/Execute reruns and 338 matched usage attempts. No paired CI extracted yet; gate inconclusive for all routing policies. Repeated attempts within task require clustered/paired analysis. Do not use a simple independent binomial CI.

## UncommonRoute

Source: https://github.com/CommonstackAI/UncommonRoute/blob/fdf7304834b5230f9073966e6219c469578736be/README.md

Held-out SWE-bench Verified, 100 tasks. Opus 4.6 only 74 solved, $54.73 realized API cost; trained router 75 solved, $25.66. CPA $0.73959 vs $0.34213; CPA saving 53.74%, delta +1 pp. Reported spend excludes paper penalty cost. No paired CI or exact trained artifact correspondence established; gate inconclusive. TwinRouterBench upstream: https://github.com/CommonstackAI/TwinRouterBench

## Jev and ACRouter artifacts

Jev source: https://github.com/JevAgentHarness/JevAgentHarness/blob/f2932199e1ef1d9f089b51d39430c87be0f560b5/README.md ; model links https://huggingface.co/JevAgentHarness/AgentDecision-4B and https://huggingface.co/JevAgentHarness/AgentDecision-0.8B (README identifies CC BY-NC 4.0). ACRouter source: https://github.com/mdwoicke/llm-agent-as-a-router/blob/e43839edb0d5d0a9feec2f7078019406ab4d64bd/README.md ; cached replay dataset https://huggingface.co/datasets/Lance1573/CodeRouterBench and adapter https://huggingface.co/Lance1573/acrouter-qwen35-08b-router-lora . Links verified in source, bytes and licenses of actual hosted artifacts not independently validated. Replay is not live agent execution.

No official total scores assigned. Next: extract paired records, verify cost coverage and artifact provenance, define common workload-specific engineering thresholds before rating.

## ACRouter OOD176 — independent analysis of released records

Pinned upstream e43839edb0d5d0a9feec2f7078019406ab4d64bd. Joined 176 unique task IDs from data/coderouterbench/ood176_results_long.csv (Opus rows; blob ac74df13c0b582e12c92507c40e54a57ca0db65a), outputs/baselines_ood176/decisions/ACRouter_ours.jsonl (blob 6cefb622aae889ab47c1dc2b7a5b9d8df7bd6004), and Always_Opus_4_6.jsonl in the same decisions directory (blob b6525f80f827c9765cc5df0e74d844a37514197e). Verified unique IDs, complete coverage and binary outcomes. Opus resolved 112/176 at USD 194.908255; ACRouter 129/176 at USD 86.718168. Both solved 103, only ACRouter 26, only Opus 9, neither 38. CPA 1.7402523 vs 0.6722339; recorded CPA saving 61.3715%. Paired delta +9.6591 pp, percentile bootstrap 95% CI [3.4091,16.4773] pp (50,000 task-level resamples, LCG seed 20261211, multiplier 1664525, increment 1013904223, modulus 2^32, sorted zero-based indices 1250 and 48750). Quality gate PASS conditional on these published records and independent-task resampling assumption; not independent live execution or cross-workload superiority. Old112: 75 vs 74 solved, costs 63.426467 vs 124.033055; new64: 54 vs 38, costs 23.291701 vs 70.8752. Published baseline_metrics.json reports router cost zero; full routing overhead and provenance/selection leakage remain unresolved. Do not award official economic score until cost completeness is established. No new inference.

### ACRouter verifier dependency — source audit

At the pinned upstream, scripts/run_acrouter_ood176.py invokes acrouter_repro.ood_repro.run_ood with k=2 by default. In src/acrouter_repro/ood_repro.py, OODData.resolved reads the stored benchmark outcome and verify_and_escalate breaks immediately on resolved >= 1, using stored apply_ok to determine escalation. Thus the published OOD176 cascade assumes access to benchmark-grade correctness feedback at decision time. This is verifier-assisted replay, not evidence that a deployable router can identify correctness at equivalent accuracy or cost. The statistical PASS above is conditional on the released outcomes; operational quality eligibility remains inconclusive until the verifier contract, attainable signals, cost, and fidelity are established. Do not transfer the result to the optional trained LoRA router. The official runner is suitable for offline reproduction, not an independent live evaluation. The pyproject declares no runtime dependencies for the reproduction package; this does not establish the dependency closure of its integrations or live inference.

Source: https://github.com/mdwoicke/llm-agent-as-a-router/blob/e43839edb0d5d0a9feec2f7078019406ab4d64bd/src/acrouter_repro/ood_repro.py

## Real-execution evidence audit

Jev pinned README: https://github.com/JevAgentHarness/JevAgentHarness/blob/f2932199e1ef1d9f089b51d39430c87be0f560b5/README.md . Terminal-Bench 2.0, 74 tasks per harness, one run per policy, Gemini 4 Argon high vs Gemini 3.5 Flash-Lite, Jev 1.13 threshold .75. Authors report paired bootstrap intervals: mini-swe-agent delta -2.7 pp CI [-14.9,8.1], pi +4.1 [-6.8,14.9], DeepSeek Harness 0 [-8.1,8.1]. All overlap SWH -3 pp margin; quality gate inconclusive, not GAP. Terminus-2 +14.9 [4.1,25.7] but 53/74 baseline timeouts and degraded baseline; not comparable. Authors' point-estimate preregistered criteria differ from SWH interval gate. Proxy bill includes decision calls and cached pricing. Approximate CPA savings from rounded mean task costs and implied integer success counts: mini 62.19% (49 vs 47 successes), pi 37.10% (39 vs 42), DeepSeek 27.66% (49 vs 49). No independent re-execution.

TwinRouterBench pinned README: https://github.com/CommonstackAI/TwinRouterBench/blob/1f9c3aac01d82d27d81ef1f2ff3d04f279348ecb/README.md . Dynamic locked100 list is constructed from intersection of SR-KNN and UncommonRoute available results (120 IDs), excluding 19 static-supervision IDs, then lexicographically first 100 of 101. Contains 82 Django and 18 Astropy cases only. This is not a random SWE-bench Verified sample. Published realized spend remains evidence for this subset only; availability-conditioned selection and generalization limitations must be retained. Individual paired outcome records not recovered in this audit; quality gate inconclusive.

Switchyard qualification: https://github.com/NVIDIA-NeMo/Switchyard/blob/f4ecad910e0a6889870ae638f1f7964566729d65/benchmark/DEEPSWE_V11_QUALIFICATION.md . Current Stage Plan/Execute Astra/Luna configuration measured at dc71d36, Codex CLI 0.158.0, Harbor 0.13.2, 113 tasks per repeat, 79/78/78 passes, estimated costs 151.10/153.89/158.60 USD. Mean 69.32% and 154.53 USD; one task lacks usage data, costs lower bounds. Do not confuse historical removed standalone plan_execute with current Stage profile. The tracked benchmark/deepswe-v11-composite-results.json describes a different historical campaign (240 vs 243 successes, mixed effort, recorded token costs with missing usage, selector tokens included in file). It contains per-run aggregates rather than paired task outcomes; cannot compute task-clustered paired intervals from it. No verified live quality gate PASS for these candidates yet. No official rankings.
