# Focused shortlist — 2026-12-11

Refines ADOPTION-TRIAGE.md work priorities; not a ranking or a modification of SCORING.md. Suspended/reserve candidates can return with concrete evidence. No quality GAP is inferred from an inconclusive interval.

| Previously active candidate | Disposition | Evidence |
|---|---|---|
| Switchyard | Active priority | Real agent benchmarks on DeepSWE and Terminal-Bench; multiple native policies, gateway integrations |
| UncommonRoute | Active priority | Real agent tasks, per-step local proxy; artifact matching and paired outcomes unresolved |
| JevAgentHarness | Active priority | Per-step proxy and real Terminal-Bench data; all usable paired intervals inconclusive |
| vLLM Semantic Router | Active | Standalone CPU gateway; native runtime and matched agent outcome evidence needed |
| Autohand | Reserve | Original gateway and locked tests; 100M routing requests are not verified solved tasks; recover task-level outcomes before deeper work |
| RouteLLM | Reserve | Pretrained pairwise policies and serving; published MMLU/GSM8K/MT-Bench evidence not matched agent-task evidence |
| BlockRun | Reserve | Historical agent checkpoint 57% vs flagship 67%, paired CI [-19,-1] pp, own release gate failed; distinct release fixture cannot substitute for full task evidence |
| LLMRouter | Reserve | Two documented agentic multi-round methods decompose/aggregate queries with additional LLM calls; original docs acknowledge high cost/latency; other policies may return independently |
| ACRouter | Active conditional | Existing runtime integration and LoRA; verifier-assisted replay cannot establish deployable policy quality |

Five active (three priority, one general, one conditional), four newly transferred to reserve. Full inventory remains 21: five active, eight reserve, four suspended, three reclassified, one excluded. No arbitrary permanent exclusion for missing evidence.

## Pinned source observations

- BlockRunAI/router-core d028fa3a849145a2904aea1607aa10470ec993ef README: EVO-B5E8-3ARM-300-001, 100 valid triples, 49% prior router, 57% tested router, 67% flagship. Flagship comparison CI [-19,-1] pp crosses SWH -3 margin, hence inconclusive, not GAP. p95 464 to 706s relative to prior router. The v3.4 release fixture is a distinct experiment. No claim that historical checkpoint represents pinned current policy.
- ulab-uiuc/LLMRouter f026119a18376596ea7254c20493ab5987ed0953, llmrouter/models/{llmmultiroundrouter,knnmultiroundrouter}/README.md: both decompose and aggregate; LLM variant zero-shot, KNN variant requires reference data/index. Both disclose high cost and latency. Not a blanket rejection of library policies.
- lm-sys/RouteLLM 0b64fdafe049e596a3f5657c219329f24af24198 README: four trained routers, original model pair GPT-4 preview/Mixtral; benchmarks MMLU, GSM8K, MT-Bench.
- autohandai/routes 4bb43bdeab13e3a8ceb140c446c5c7b5bd38accb README: gateway, routing-request-scale evidence; no matched agent CPA established in inspected evidence.
- NVIDIA-NeMo/Switchyard f4ecad910e0a6889870ae638f1f7964566729d65 docs/benchmarks.md: Terminal-Bench 2.1 Opus 77.15%, $148.83; LLM classifier 79.40%, $109.04; Stage 79.03%, $109.81; Escalation 79.80%, $122.63; Jev replay 82.02%, approx $92.12. Approximate CPA savings formula 1-(policy cost/base cost)*(base success/policy success). Paired intervals, task counts, full cost coverage unresolved. Replay remains distinct. Additional DeepSWE open-model Composite 252/339 vs Kimi 259/339, approximate $75 vs $110 per run; point delta -2.06 pp, approximate CPA savings 29.92%; no gate PASS. SWE-Atlas-QnA Composite replay excludes selector calls, not complete economics.

Next evidence work: recover paired outcomes, verify native artifacts and original runtime integration; no paid inference or training. No winner or complete score established.
