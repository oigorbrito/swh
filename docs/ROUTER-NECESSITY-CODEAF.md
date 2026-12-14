# Router necessity and CodeAF screening — 2026-12-13

Decision: defer external router adoption; retain Stage as an optional technically qualified candidate. FineCode is outside selection and scoring; original Pi is published scientific evidence only. No verified winner. No new inference, training or deployment.

## CodeAF evidence audit

Sources: https://github.com/Agent-Field/CodeAF/tree/dev/docs/benchmarks/deepswe/2026-09-12-harness-comparison-v4-flash/tasks and https://github.com/Agent-Field/harness-benchmarks/tree/main/terminal-bench-2.1 . Terminal-Bench senior-dev used the same DeepSeek V4.1 Flash high-effort model for every role, not dynamic model selection. Different infrastructure from leaderboard. CodeAF original README documents native role selection; benchmark result does not validate that policy.

Retrieved CSV blob IDs: senior-dev d7b5ce369c508f21cd5cd39a97554924e0269fb2; pi d0011b71fbf3d150b429ac7dbf5c6f64fd179805; mini-swe-agent c55dadadc8c44ba371e45f3729540382eb9a1739. 113 unique task IDs per arm. Pi one missing reward and cost; mini and senior-dev complete in these fields. Codex also one missing; OpenCode individual costs missing. Do not impute missing values as zero.

Complete-case paired contrasts, senior-dev minus comparator. Exact empirical paired bootstrap distribution obtained by N convolutions of [losses/N, ties/N, wins/N]; percentile 95% bounds, conditional on task exchangeability, not independent replication.

| Comparator | N | solves A/B | wins/losses | delta pp | CI pp | recorded cost A/B USD | CPA A/B USD |
|---|---:|---|---|---:|---|---|---|
| Pi |112|62/42|33/13|17.86|[6.25,29.46]|48.122804/1.038681327|0.776174/0.024731|
| mini |113|62/56|29/23|5.31|[-7.08,17.70]|48.520068/43.08995524|0.782582/0.769463|
| Pi excluding marked dev_set |104|56/39|29/12|16.35|[4.81,27.88]|45.028934/0.963854228|0.804088/0.024714|
| mini excluding marked dev_set |105|56/52|26/22|3.81|[-9.52,17.14]|45.426198/40.724964145|0.811182/0.783172|

Published report claims CodeAF CPA $0.399 and Pi 2.4x that figure, incompatible with reconstructed recorded costs. Cost provenance unresolved; do not claim actual billing advantage in either direction. Quality screening favorable versus historical Pi, inconclusive versus mini at -3pp. Author-run benchmark, old Pi version, no direct FineCode result. No official score.

## Router decision boundary

Existing Stage economic boundary: five of five point CPA savings versus strong fixed; zero of five versus cheap fixed; four of five positive excess quality over theoretical cost-matched fixed mixture. No paired quality proof. Do not require Stage to beat cheap CPA when cheap quality fails an appropriate quality constraint. Compare feasible alternatives at matched quality, with all classification, retry, cache and routing costs. Use original fixed cheap, cheap higher effort, strong fixed and native routing as controls before external Stage. Native Pi optimization belongs to FineCode; no Pi-only implementation in SWH. External routing merits adoption only with defensible incremental evidence and explicit maintenance tradeoff; otherwise defer. No additional synthetic tests solely to increase counts.

Freehand pinned docs/config.md explicitly excludes custom model request headers: https://github.com/microsoft/FreeHand/blob/67a968330f376e5b3791e2778caf27cd908c5781/docs/config.md . No permanent relay adoption. OpenHands SDK original interfaces Python, TypeScript and REST: https://github.com/OpenHands/software-agent-sdk . Historical screening only; OpenHands platform is not a direct candidate.

Next evidence: reconcile per-task cost columns against aggregate accounting and metering, recover paired Terminal-Bench comparison if available, and audit the original senior-dev execution boundary. No paid run authorized. Branch deletion still unavailable through current connector.

## Follow-up: external meter and accounting reconciliation

DeepSWE source revision cf5ecb4a9e5f4c6f8a7d0810609b6acdabddfc52, docs/benchmarks/deepswe/arms.csv: reported aggregate spend senior-dev $24.73, Pi $39.61, mini $43.09, OpenCode $56.96. Campaign README specifies dedicated OpenRouter keys, five invalid outcomes counted as failures, and six arms without per-attempt cost. Pi timeout is a failure under original protocol, not a measured zero cost. Original execution artifacts (~19 GB) retained on producer machines. Aggregate vs CSV discrepancy remains unexplained; no economic score.

Terminal-Bench source https://github.com/Agent-Field/harness-benchmarks/tree/main/terminal-bench-2.1 . Retrieved trial blob aac43a2778f6044677da419c2605a6b3758815b2, summary c5f520a72ab344f126f30221ce61d0f11b58ef5a, comparison dddae64fe5094acc9bce2df1476b4a3228c21e39, meter e558068e22ece178fb5bd2cf3c62e1bd4524c249, scoring 07eb704ab8bffff21c84eea9c835286d4bedcc26. Independent CSV recomputation: 87 tasks, exactly three distinct attempts each, 261 rows; 214 pass, 39 fail, five not_reviewed, three answer_obtained; 222 reward-only passes. All rows have positive cost and populated model-call count. Sum $6.662541, 7907 calls, 410439530 input tokens, 403949824 cached tokens, 9660475 output tokens. CPA $0.03113337, audited quality 81.9923%. Published Pi aggregate 73.2%, $0.0283/attempt, CPA $0.0386612; point saving 19.47%, +8.79pp quality. No independently retrieved Pi trial data or paired CI. Separate infrastructure and author-produced CodeAF run; no causal superiority or FineCode result.

Meter reads provider usage.cost outside harness, but interrupted streams can lose receipts; only matching chat/completions requests are pinned, other models flagged rather than rejected. Scorer maps absent costs to zero; no missing/zero trial totals does not prove complete call-level accounting. No receipt-level reconciliation performed. All roles reportedly fixed to same model; no evidence of incremental dynamic router value. CodeAF original senior-dev advances to technical screening; external router remains deferred. No official score, no paid inference, no runtime adoption.
