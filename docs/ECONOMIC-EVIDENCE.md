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
