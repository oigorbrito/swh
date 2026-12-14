# Architecture-first comparison

Owner clarification 2026-12-12. Unit of selection: complete agent execution system, not model, classifier, or checkpoint. A system includes its harness, routing policy (if any), transport, escalation, verification, and accounting. Architecture labels may overlap; classify the actual mechanism rather than branding. Models and inference settings are controlled variables where possible. Do not pursue standalone model leaderboards.

| Contrast | Change | Hold fixed |
|---|---|---|
| Fixed single harness | No adaptation; cheap vs strong controls | Harness, task, tariff, verifier |
| Adaptive effort | Effort/budget change vs fixed effort | Harness, model, task, tariff, verifier |
| Harness effect | Harness | Model, task, effort, tariff, verifier |
| Adaptive harness selection | Context-dependent harness selection vs fixed or equal-budget random | Task, model pool, tariff, verifier; disclose handoff/state costs |
| Hybrid effect | Combined mechanisms vs individual ablations | Task, model pool, tariff, verifier; account for interactions |
| Router effect | Router vs bypass | Harness, model pool, task, effort, tariff, verifier |
| Cascade effect | Plan/execute or escalation vs fixed | Harness, model pool, task, effort, tariff, verifier |
| Native vs external | Integration architecture | Where feasible same policy, harness behavior, models, task and verifier |
| Complete-system choice | Whole system | Task set, verifier and accounting; disclose all other differences |

Evidence retained:
- Switchyard + Codex: DeepSWE Astra/Luna fixed vs Stage, Plan/Execute and Composite; Plan/Execute 235/339 vs strong 245/339, estimated CPA saving 81.34%; analytic matched-budget mixture +5.34 pp. SWE-Atlas Plan/Execute +6.18 pp over mixture but -12.37 pp vs strong. Quality gate not established. External proxy with staged handoff, not a separate harness.
- Jev + mini-swe-agent: external per-step router, paired 74-task campaign 55 vs49, recorded CPA saving 22.78%, quality CI [0,17.57] pp, economic CI [7.42,35.78]%; conditional qualification; missing fast-only arm and complete billing reconciliation. Not universal.
- UncommonRoute + host: trained dynamic policy published 75/100 vs74/100, CPA saving 53.74%; exact policy/paired outcomes unresolved. vLLM external semantic routing: agent-task economics unresolved.
- ACRouter affected API path suspended after reproduced response selection failure. Relay-Router suspended pending exact policy availability; Raven's inspected task-level routers are not the paper's policy. Do not expand model artifact research unless it reopens an actual architecture candidate.
- Fixed harness remains an eligible complete solution; no automatic penalty from absence of adaptive routing or silent weight renormalization.
- Existing sources: docs/RELATIVE-CONTROLS.md, docs/EXACT-QUALITY-BOUNDS.md, docs/ROUTER-VS-FIXED.md, docs/ECONOMIC-EVIDENCE.md.

Prioritize matched fixed-harness comparisons and architecture-level contrasts. Separate live results, replay, analytic mixture and claims. Complementary normalization is screening only, not cross-study causal identification. Preserve official weights and quality gate. Do not claim native routing or cascade superiority from comparisons with changing model pools. Report engineering evidence and applicability explicitly.

Current decision: no verified architecture winner. No production selection or paid benchmark authorization. Next: reconcile the mechanism evidence matrix in SELECTION.md before further candidate-specific integration. Prior candidate priority is screening history, not a winner.

## Owner exclusion — 2026-12-13

Oh My Pi (can1357/oh-my-pi) is excluded from SWH selection by explicit owner direction. Stop candidate-specific testing and scoring and exclude systems that use Oh My Pi as their harness. Preserve historical measurements, including FIXED-HARNESS-SENSITIVITY.md, for reproducibility only. This is a scope decision, not statistical or technical failure. Original Pi evidence remains scientific context under SPEC.md. Reopening requires explicit owner direction. All official weights, quality gates and other candidate eligibility remain unchanged.

## Complementary economic decision table — owner direction 2026-12-13

Correct verification is a prerequisite for credit. For a common workload report scheduled N, verified solves S, success S/N, paired quality difference and CI, all-in cost C (including failed attempts, retries, classification, handoffs, cache and verification), elapsed time T, CPA=C/S and time per solution T/S. S=0 is a failed outcome with undefined finite CPA, not a saving. Distinguish missing verdict from verified failure; follow preregistered timeout/invalid rules. Use same units and workload; report wall-clock latency separately from aggregate task time, concurrency, throughput and human blocked time. No double-counting parallel work.

Illustrative equal-quality case only; not measured model prices or benchmark results:

| Arm | Verified solved | Cost USD | Time min | CPA USD | Time per solution min |
|---|---:|---:|---:|---:|---:|
| Luna | 1/1 | 0.10 | 10 | 0.10 | 10 |
| Astra | 1/1 | 1.00 | 9 | 1.00 | 9 |

Luna saves 90% of monetary cost at one extra minute. The premium for Astra is $0.90/minute saved, equivalent to $54/hour. If time is worth v USD/minute, complementary generalized cost per solution G=(C+v*T)/S, with T the consistently defined economically relevant time (not automatically labor hours). At equal resolution quality, Luna is cheaper for 0<=v<0.90, equal at 0.90, Astra cheaper above. A fast failure never earns solved credit. Compare quality-eligible arms at equal workloads; do not use the formula to override the non-compensatory gate. With multiple arms report nondominated cost-quality-time frontier, incremental CPA and time tradeoffs, uncertainty, and sensitivity over explicitly stated v values rather than inventing a universal labor rate. No default v or new score weight authorized. SCORING.md remains canonical; this analysis is complementary and must not double-count time in the official score. More complex architectures must demonstrate incremental benefit against simpler feasible controls, including adoption and maintenance, without rewarding mere feature presence. An original single harness with effective mechanisms can win; a composed architecture can also win.

## Mechanism evidence gate — reconciled existing records

This is a synthesis index, not new experimental observations or a ranking. Source documents retain detailed numbers and provenance. Distinct campaigns, replays and simulations must not be pooled. Models are controlled resources; number available is not number used. Minimize unnecessary invocations; additional models or harnesses require demonstrated incremental task benefit, no universal numerical cap. Existing implementations of model routing, harness routing or hybrids have no prior preference.

| Mechanism | Existing discriminating evidence | Disposition and missing evidence |
|---|---|---|
| Fixed single-harness execution / harness effect | [Matched nine-arm](FIXED-HARNESS-NINE-ARM.md), [provider controls](HARNESS-PROVIDER-CONTROLS.md), [CodeAF](ROUTER-NECESSITY-CODEAF.md). Nine-arm Codex 73/89, ZCode 63/89; ZCode CPA 25.89% higher; FrontierHarness aggregate instead ZCode 61.9% vs Codex 61.1%, CPA 1.06 vs .937. Different cohorts, no universal rank. CodeAF same-model roles 214/261, recorded CPA .031133; author run, different infrastructure. | Retain fixed execution as mandatory competitive control; harness effect supported as workload-dependent screening. No universal fixed winner. |
| Same-model effort escalation | [Owner research JSON](../research/parecer-independente-2026-12-12/medicoes-cascata-adaptativa-2026-12-13.json): verifier-assisted replay, positive equal-spend quality gain 4.6–7.4pp in four of five pools, .15pp fifth. | Promising, not deployable live proof; require attainable signals, overhead and matched fixed effort. |
| Adaptive model change using observable signals | Same JSON, held-out 56 tasks: adaptive 59.2%, CPA 2.53 vs increased effort 64.51%, CPA 2.71; quality CI [-12.42,1.48]pp, CPA delta CI [-20.24,9.86]%; vs random +.15pp CI [-3.32,3.13]. Local-test exit signal detects 125/401 verifier failures, flags 15/51 successes. | Specific policies not qualified; no superiority to random, no noninferiority to higher effort. Do not generalize to all adaptive policies. |
| Per-step model routing | [Exact bounds](EXACT-QUALITY-BOUNDS.md), [relative controls](RELATIVE-CONTROLS.md): Jev mini 55/74 vs49/74, CPA saving 22.78%, quality CI [0,17.57]pp, CPA saving CI [7.42,35.78]%; familywise intervals inconclusive. | Strongest conditional live paired reference in reviewed records, missing cheap-only and complete billing, no time comparison here. [Interaction](JEV-HARNESS-INTERACTION.md) does not establish differential routing advantage by host. |
| Task-level routing | [Provider controls](HARNESS-PROVIDER-CONTROLS.md): owner-uploaded independent matched-mixture startup router CPA delta -1.1% CI [-4.86,2.62]; [economic evidence](ECONOMIC-EVIDENCE.md): UncommonRoute 75/100 vs74/100, 53.74% CPA saving, exact artifact and paired overlap missing. | Conditional screening, no established general advantage; recover policy identity and paired records rather than repeat integration. |
| Staged plan/execute and execution-context escalation | [Stage boundary](STAGE-ECONOMIC-DECISION-BOUNDARY.md), [relative controls](RELATIVE-CONTROLS.md): Stage five of five savings vs strong, zero vs cheap, four positive vs analytic cost-matched mixture; Plan/Execute +5.34pp over mixture in DeepSWE, -2.95pp vs strong, 81.34% CPA saving estimate. SWE-Atlas -12.37pp vs strong. | Promising conditional mechanism, no paired quality proof; estimated costs and incomplete usage. No automatic external router adoption. |
| Verifier-assisted cascade | [Economic evidence](ECONOMIC-EVIDENCE.md): ACRouter 129/176 vs112/176, 61.37% recorded CPA saving, quality CI [3.41,16.48]pp; replay uses stored correctness, router cost zero. | Conditional replay only; affected API suspended for reproduced mismatch. Do not infer live feasibility. |
| Adaptive harness selection | Fixed harness contrasts and Jev interaction above are not a measured adaptive harness selector. | UNKNOWN_EXTERNAL; require actual matched adaptive vs best fixed and equal-budget controls, transfer overhead and state fidelity. |
| Hybrid / native vs external | Offline Stage contracts establish protocol feasibility only. No matched policy ablation establishing incremental hybrid advantage in reviewed records. | UNKNOWN_EXTERNAL; no new dispatcher construction or mandatory composition. |

Time calibration: owner approved interactive (human blocked time), autonomous (completion/deadline cost), parallel (makespan, throughput and critical path), critical (deadline violations and downstream impact) profiles. Report absolute seconds/minutes and relative changes, time per verified solution, monetary CPA, and marginal premium per hour saved = 60*(CPA_fast-CPA_slow)/(minutes_per_solve_slow-minutes_per_solve_fast) only for comparable quality-eligible arms with positive time saving. Pareto dominance needs comparable cost, quality and time; missing time remains unknown. No universal time price or profile weight adopted. Empirical calibration and source verification remain pending; no model leaderboard. Same-model controlled comparisons isolate harness/effort effects; same model pool and access isolate routing/cascade effects; full system comparisons disclose changed factors. Do not claim causal mechanism effects from unmatched model comparisons.

Gate disposition: evidence inventory and mechanism shortlist established for reviewed documents, not final mechanism qualification. Prioritize fixed harness, same-model effort, per-step routing and plan/execute contrasts; task-level and hybrid paths remain open only for discriminating evidence. No implementation winner or new engineering integration justified yet. Reuse existing records; next targeted work recover matched per-model FrontierHarness task evidence and time definitions, empirical time valuation sources for the four profiles, and adaptive-harness comparisons if published. No paid inference.
