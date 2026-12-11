# Native finalist results — 2026-12-11

PR #16 merged at 5d801bb1a790c49aa68bd6b54472624c580a1994. Tested head 6091e67097d092ebdf5ef4c9b29acbe8c6909ada; native workflow 48715958039 and repository harness 48715957903 both success. Original pinned sources, mock providers, isolated test networking.

Switchyard job 149750421492: 121 passed, zero failed/ignored (35 library + 2 main + 5 CLI + 1 deadline + 1 LiteLLM gateway + 77 server; zero doctests). Verified original server contracts including Stage escalation, Plan/Execute history and prompts, cache-aware switch costs, fallback, cancellation, config reload and protocol translation. Distinct from earlier libsy scope.

Semantic job 149750421210: 119 top-level Go tests passed plus 411 passing subtest events (not independent tests), no skip events observed. Seven packages: routing, budget, graph, parity, fallback, gatewayparity, extproc selected session tests. Session benchmark reports 16 scenarios, 50 turns, deterministic pass. Native gateway mock integration, not real decision-model inference. Go 1.25.14; base image digest 699337d620559a59b4a2bb298ad59611e535d2ee755a34cf2d2a98f37578dc80 recovered from build logs; pin in next revision. No claim of comparable throughput or latency. Aggregate previously reported 3203 + 121 + 119 = 3443 top-level passing tests, excluding six prior component probes and nested subtest counts. Counts are scoped executions, not independent task-quality observations.

## Jev independent paired analysis

Pinned source bench/results/test_flash_lite_per_task.csv, blob f34c6aeafe003bc1220becb95a1eb2b2bf5bba24. Matched exact harness/task IDs, no duplicates, 74 pairs per harness. 50000 paired bootstrap draws, seed 20261211 reset per harness, LCG uint32 multiplier 1664525 increment 1013904223, sample 74 paired differences with replacement, sorted percentile indices 1250 and 48750 (zero-based). Difference in percentage points.

| Harness | Wins/losses | Delta | 95% CI | Gate |
|---|---|---:|---|---|
| dsh | 5/5 | 0 | [-8.108,8.108] | inconclusive |
| mswe | 8/10 | -2.703 | [-13.514,8.108] | inconclusive |
| pi | 10/7 | 4.054 | [-6.757,14.865] | inconclusive |
| t2 | 15/4 | 14.865 | [4.054,25.676] | invalid comparison: degraded baseline, 53 timeouts |

No new inference. Minor bootstrap difference from upstream mswe lower bound does not alter decision. Five active candidates remain. No winner, quality PASS, or complete economic qualification established. No paid compute or training.
