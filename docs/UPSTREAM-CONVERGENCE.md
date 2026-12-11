# Upstream convergence — 2026-12-11

Work priority only; five active candidates remain. Do not change the official rubric or treat proposed features as implemented.

## Snapshot and work status

- Switchyard main f4ecad910e0a6889870ae638f1f7964566729d65 (2026-12-10), stable 0.4.0. Merged #1450 cache penalty, #1459 cost prediction, #1464 translation cache, #1422 trajectory evidence, #1451 version/config provenance.
- vLLM Semantic Router main 20fb789a420baf64b21e46b9885f4d353c646ac0 (2026-12-11); SWH pin 9f4fd91fe5de76ba90faabc5371be79eee6aa5c1 remains unchanged. New #8545 dashboard routing memory; #8519 shared Redis and #8220 opt-in verified digest cache in pinned history. Stable 0.5.0.
- Jev main f2932199e1ef1d9f089b51d39430c87be0f560b5 (2026-10-16), no open PRs or GitHub releases at observation.
- UncommonRoute main fdf7304834b5230f9073966e6219c469578736be (2026-05-12), stable release 0.7.21; open #45 reports 756 tests and one skip but not a complete frozen install.
- ACRouter main e43839edb0d5d0a9feec2f7078019406ab4d64bd (2026-06-29), no open PRs or releases observed.

## Open upstream work — not verified SWH capabilities

Switchyard #1453 adds cost-per-solve tuning, including failed attempts, minimum solve rate and zero-solve rejection; #1467 decision costs, #1468 terminal attempt accounting, #1469 workflow coverage and spend; #1469 depends on #1468. #1441 draft v0.5 roadmap targets 2026-12-21, not a release guarantee. Sources: https://github.com/NVIDIA-NeMo/Switchyard/pull/1453 and respective PR numbers.

vLLM #8533 proposes bounded session memory and utility-based routing with off/shadow/act modes, cost/cache/latency/risk signals. #8549 supplies initial continuity/feedback and outcome signals, not the entire policy. #8507 reports live CPU Router/Copilot integration with deterministic provider fixtures (38 plugin tests); not agent-quality evidence. Sources: https://github.com/vllm-project/semantic-router/issues/8533 and https://github.com/vllm-project/semantic-router/pull/8549 .

## Adoption constraints

Switchyard pinned examples/litellm/README.md: experimental checkout-only integration, LiteLLM 1.102.0, Stage/Random supported, intermediate Step.CallModel and existing-response returns rejected; classifier/escalation algorithms incompatible with this plugin boundary. LiteLLM owns retries and transport. Native server is a separate adoption path. Stage uses original history signals with optional classifier and no mandatory new training; capable_first is experimental and not calibrated. Source docs/routing_algorithms/stage_router_routing.md.

vLLM pinned/latest README: standalone CPU decision runtime and agent connect, no mandatory training for published models; weights and runtime closure remain unverified locally. tools/agent/skills/vllm-sr-benchmark/references/two-case-smoke.md explicitly separates preview, synthetic smoke and live quality. Do not transfer fixture evidence to real task success.

## Recovered evidence

Jev pinned bench/results/test_flash_lite_per_task.csv blob f34c6aeafe003bc1220becb95a1eb2b2bf5bba24: 592 rows, four harnesses with two arms of 74 rows each. Direct aggregation (not independent new inference): dsh routed 49 solves/$50.47532323 vs fixed 49/$69.89132350; mswe 47/$24.39710333 vs 49/$67.28386890; pi 42/$31.39374289 vs 39/$45.55695300. Derived CPA reductions approximately 27.78%, 62.20%, 36.01%. Original summary intervals remain inconclusive. Terminus-2 fixed 53 timeouts; exclude degraded comparison. Independent paired CI recomputation still pending.

Switchyard benchmark/deepswe-v11-composite-results.json blob 8a5152dff526f854c6c1b790653c862fdcfeb4f7 contains aggregate run data, not task-level paired outcomes. Historical revision bdd7647b5d55be46b19764136128646edb08692e; incomplete usage and calibration overlap disclosed. UncommonRoute pinned classifier pickle blob 6874b845e9302bb8c767c2001f4392aba77b3e72 (2110226 bytes), model JSON blob 53d2073c613f2a8c4ef1aa58c31992b62377504f (842871 bytes). Git tree metadata only; no binary deserialization, artifact-to-benchmark correspondence not proven. TwinRouterBench pinned tree contains leaderboard aggregate and locked IDs, not recovered individual outcome records. ACRouter runtime sources cc-switch/src-tauri/src/proxy/acrouter.rs and claude-code-router/src/server/gateway/acrouter.ts located; LoRA/verifier fidelity unverified.

Prioritize native Switchyard and standalone vLLM operational evaluation; retain Jev/UncommonRoute alternatives and ACRouter conditional. No winner or new quality gate PASS. No paid calls, compute, or training.
