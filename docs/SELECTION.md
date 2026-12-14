# Selection protocol

## Goal

Determine which mechanisms work before deciding which implementation to adopt. The unit is the verified task execution architecture. See [SPEC.md](../SPEC.md) for scope and [SCORING.md](SCORING.md) for the unchanged official rubric.

## Stage 0 — mechanism evidence gate (before candidate selection)

1. Inventory existing studies and repository evidence first; deduplicate by source revision, benchmark/task IDs, model pool, effort, tariffs, policy identity and verifier. Link the original evidence rather than copying numbers into new reports. Record gaps, contradictory measurements and prior dispositions; reopen only for new discriminating evidence.
2. Compare mechanisms using the contrast matrix and economic table in [ARCHITECTURE-COMPARISON.md](ARCHITECTURE-COMPARISON.md). Search scientific evidence for unfilled contrasts; distinguish theory, replay, simulated execution, actual verified execution and independent replication. No arbitrary model or project leaderboard is the research objective.
3. Produce a mechanism-by-workload evidence matrix: hypothesis, matched control, sample size, quality and paired uncertainty, CPA, time per solution, incremental cost/time, overhead, assumptions, evidence type, decision and reopening condition. Use Pareto screening and quality eligibility; do not equate missing evidence with failure. Compare adaptive changes to fixed, equal-budget and random controls where available.
4. State which mechanisms are supported, contradicted or unresolved, and under which conditions; distinguish causal evidence from screening. Only then map supported or materially testable mechanisms to existing implementations. Candidate-specific engineering must close an identified decision gap, not accumulate tests. No automatic requirement to use an external router or several harnesses.

## Stage 1 — implementation gates

1. Pin upstream commits and inventory source, dependencies, assets and licenses.
2. Measure physical LOC and code-only LOC separately, by runtime, test, research and tooling scope. Report dependency closure, integration surface and required modifications; do not equate bytes with LOC.
3. Run original tests in isolated environments without credentials or paid inference; inspect upstream CI separately. Record exact commands, versions, exit status, logs and exclusions. Review scripts before execution; use no secrets, read-only tokens and restricted network during tests.
4. Exercise supported decision paths with existing fixtures or simulated providers where possible. Assess fallback, session isolation, cache behavior, failure handling and observability; mark unsupported or blocked cases explicitly.
5. Compare published economics: CPA = total cost / correctly solved tasks, resolution, latency, tokens and decision overhead. Distinguish real execution, replay and simulation. Compare only matched tasks, models, harnesses, tariffs, reasoning settings and verification protocols; disclose uncertainty. No new paid quality benchmark.
6. Select a reversible provisional base after reviewing evidence; distinguish it from verified qualification. Preserve original behavior first; customize selectively afterward.

## Evidence semantics

Use AGENTS.md statuses for applicable checks. External CI success does not imply independently executed tests. Missing evidence is not PASS. Use the owner-approved weights in [SCORING.md](SCORING.md). Do not invent criterion scores or a total ranking when evidence is incomplete.

## Constraints

No paid inference, training or deployment without explicit authorization. Validated SWH merges are authorized by the owner (2026-12-11), subject to AGENTS.md and SPEC.md. No automatic reuse of RMH. Do not build a new router before selection. Prefer a small, reproducible evaluation over a new framework.

## Discriminatory investigation

Apply [DISCRIMINATORY-EVALUATION.md](DISCRIMINATORY-EVALUATION.md) before expanding test coverage. Record candidate/path disposition and reopening evidence; generic regression counts are not selection evidence.

## Active scope — owner decision 2026-12-13

Active scope is defined only in [SPEC.md](../SPEC.md); follow the mechanisms-first procedure in [SELECTION.md](SELECTION.md) and the evidence in [ARCHITECTURE-COMPARISON.md](ARCHITECTURE-COMPARISON.md).

