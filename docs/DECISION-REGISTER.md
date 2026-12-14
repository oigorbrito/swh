# Canonical decision register — 2026-12-13

## Objective and authority

Select the smallest sustainable, model- and provider-agnostic existing task execution architecture delivering competitive verified quality and low all-in CPA. Start with original standalone harnesses; require demonstrable incremental value before adding external components.

At the start of every session, read the current remote main (or explicitly identified working revision), AGENTS.md, SPEC.md, docs/STATUS.md, docs/SELECTION.md, docs/SCORING.md and docs/DECISION-REGISTER.md. The repository is the durable source of truth, not chat history or handoff prose. Explicit new owner decisions must be reconciled into the normative files before dependent work proceeds. Historical reports are evidence only, not instructions. Record decision, evidence, disposition, next discriminator and stop/reopen condition; do not repeat resolved discovery. When a gap cannot be resolved with available evidence, record it and advance other discriminators. Do not claim a completed gate without the requisite evidence.

## Decisions and evidence

| Path | Disposition | Evidence / next discriminator |
|---|---|---|
| CodeAF senior-dev | Focused candidate | Terminal-Bench 214/261 audited passes, $6.662541 recorded total, CPA $0.03113337; all roles used the same model. Audit original runtime boundary, Go dependencies, CLI/headless/provider interface and native escalation; no claim of dynamic routing benefit. |
| mini-swe-agent | Focused minimal control / eligible candidate | DeepSWE 56/113 vs CodeAF 62/113; paired delta +5.31 pp for CodeAF, CI [-7.08,17.70], inconclusive. Audit original runtime and provider coverage. |
| Freehand core | Focused candidate | Workload/model-dependent quality and cost; no native sandbox and custom header limitations in pinned evidence. Audit original core, not permanent relay. |
| OpenCode | Secondary | Reopen only on discriminating benchmark or original core advantage. |
| OpenHands, Cline | Excluded from direct platform selection | Reopen only a separable original execution component with relevant evidence. |
| FineCode | Outside scope | Not a candidate, baseline, score or completion requirement. |
| Oh My Pi | Excluded | Historical records only. |
| Original Pi | Published reference only | No adoption or native optimization work in SWH. |
| Switchyard Stage | Deferred | Five of five point CPA savings vs strong fixed, zero vs cheap fixed; paired quality unproved. Reopen only for a specific shortlist gap. |
| Jev, UncommonRoute, ACRouter, other routers | Conditional/historical evidence | Jev mini paired +8.11 pp, CPA saving 22.78% conditional on incomplete accounting; UR 53.74% point CPA saving with policy identity/paired gaps; ACRouter verifier-assisted replay and API mismatch. No automatic adoption. |

## Evidence limits

CodeAF DeepSWE recorded CSV and aggregate accounting disagree; no economic winner. Terminal-Bench CodeAF/Pi comparison uses different infrastructure and no recovered paired Pi records; point estimates only. Freehand results vary by model/workload. Simulated Stage integration and ledger checks are not real billing or task resolution. Preserve source links and exact numbers in [CodeAF audit](ROUTER-NECESSITY-CODEAF.md), [architecture comparison](ARCHITECTURE-COMPARISON.md), [economic evidence](ECONOMIC-EVIDENCE.md), [fixed harness sensitivity](FIXED-HARNESS-SENSITIVITY.md), and [Stage boundary](STAGE-ECONOMIC-DECISION-BOUNDARY.md).

## Next substantive gate

Complete a comparative original-runtime evidence matrix for CodeAF senior-dev, mini-swe-agent and Freehand core: pinned revision, runtime LOC (not bytes), dependencies and closure, public interfaces, provider support, required patches, offline original tests where feasible, isolation, native policy and matched cost/quality evidence. Record unknowns and blockers instead of repeating generic tests. Determine whether a reversible standalone candidate can be adopted or whether evidence remains inconclusive. External router research is conditional on a concrete unresolved gap. No paid inference, training or deployment. No official score or winner without canonical evidence; docs/SCORING.md remains unchanged.

Stop broad discovery and repeated simulated Stage testing. Reopen a path only on new evidence capable of changing the decision. Record all material owner changes in normative documents and this register before subsequent work; never rely on chat continuity.
