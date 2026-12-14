# Stage economic decision boundary

Source: [original Switchyard benchmarks at pinned f4ecad9](https://github.com/NVIDIA-NeMo/Switchyard/blob/f4ecad910e0a6889870ae638f1f7964566729d65/docs/benchmarks.md). Recomputed five Stage contrasts from published aggregates; no new inference. Different workloads, pools, efforts and Stage profiles must not be pooled. Costs estimated, not reconciled billing. Open DeepSWE Stage one run versus three-run fixed means; historical Luna/Sol cheap one run. No paired outcomes or economic intervals recovered from tracked benchmark artifacts.

| Campaign | Stage vs strong quality pp | CPA saving vs strong % | Excess quality over cost-matched fixed mixture pp | Stage CPA / cheap CPA |
|---|---:|---:|---:|---:|
| DeepSWE Astra/Luna | +0.59 | 23.23 | +2.87 | 18.45 |
| DeepSWE open | -3.83 | 15.77 | -1.80 | 7.41 |
| SWE-Atlas Astra/Luna | -1.34 | 7.12 | +0.97 | 34.10 |
| TB2.1 Opus/GLM | +1.88 | 27.97 | +3.39 | 1.45 |
| Historical DeepSWE Luna/Sol | -1.44 | 33.81 | +2.58 | 8.10 |

Formula: CPA saving = 1-(c_stage/p_stage)/(c_strong/p_strong); mixture excess = p_stage - [p_cheap+(c_stage-c_cheap)/(c_strong-c_cheap)*(p_strong-p_cheap)]. CPA ratio to cheap = (c_stage/p_stage)/(c_cheap/p_cheap). Rounded input costs retained. Mixture is analytic expectation, not an executed control. Five of five point CPA savings against strong; zero of five against cheap. Four of five positive mixture excess; one negative. No population-level inference from five selected campaigns. Open-model Stage point delta below -3 pp, not statistical GAP. No PASS of paired quality gate established.

## Decision

Stage is a technically viable candidate, not established as economically necessary. Cheap fixed is indispensable: savings versus strong alone hide a large premium versus cheap. Compare higher effort at cheap pricing as a separate control. Do not transfer historical Codex/unspecified host results to the three selected hosts. Earlier fixed-harness screening and Jev data are complementary, different policies, not Stage outcomes.

Gate C1 evaluator merged PR44, 27/27 tests. Gate C2 direct matched evidence UNKNOWN_EXTERNAL. No official winner or weights changed. Stop repeated synthetic qualification as a substitute for economic data. Next decision is either retain all three as unqualified and use available external evidence only, or authorize a bounded pilot with the 12-arm design, explicit provider/model tariffs and spend cap; pilot is for estimating variance and cost, not declaring noninferiority. No paid activity authorized.

Current disposition: external Stage adoption deferred. Do not run a pilot or further generic integration tests merely to advance a historical gate. Reopen only for a specific shortlisted harness gap and matched incremental evidence.
