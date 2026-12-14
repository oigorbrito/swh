# SWH — Project specification

**Status:** exploration; independent architecture selection pending. This specification records project decisions, not implemented product capabilities or OSPS compliance.

## Objective

Identify, from scientific literature and reproducible quantitative evidence, which task execution mechanisms deliver the best cost-benefit for correctly verified solutions; then select existing implementations of those mechanisms. The deliverable is the most defensible functional and sustainable architecture, whether one harness or a composed multi-harness, multi-provider, multi-model system. Do not assume a particular candidate, router, model or topology wins. Neither minimum feature count nor maximum sophistication is the objective.

## Normative evaluation

[docs/SCORING.md](docs/SCORING.md) is the single canonical source for owner-approved weights, scoring formulas, quality eligibility, evidence coverage and sensitivity analysis. Weights must not change without explicit owner approval. [docs/SELECTION.md](docs/SELECTION.md) defines the audit procedure. Compare sufficiently matched workloads, model pools, tariffs, reasoning settings and verifier protocols; vary the mechanism or harness intentionally and control other factors where possible. Distinguish independent execution, published execution, replay, simulation and author claims. Record missing evidence and uncertainty; do not equate a passing software test suite with task-solving quality.

## Operational constraints

Work autonomously in extended multi-candidate blocks; do not stop after individual discoveries, candidate audits, or nonblocking CI waits. Resolve feasible failures, continue independent work, and consolidate evidence at substantive gates. Owner intervention is reserved for indispensable decisions, financial authorization, or technical blockers that cannot be resolved autonomously. No paid inference, paid compute, training or deployment without explicit owner authorization. The owner authorized validated SWH merges on 2026-12-11; require green applicable CI, reviewed evidence and no conflicts. Use branches and PRs. Prefer original published artifacts and offline tests; preserve licenses and isolate upstream code execution without provider secrets. The SWH repository uses MIT; incorporated components retain applicable upstream terms. Do not select a winner solely on code size or feature count.

## Acceptance and completion gates

1. Mechanism gate: reconcile existing evidence and scientific literature; compare fixed execution, adaptive effort, routing, cascades, harness selection and hybrids using the procedure in SELECTION.md. Freeze a defensible mechanism shortlist or explicitly record unresolved contrasts before implementation selection.
2. Implementation evidence: map qualified mechanisms to existing original implementations; pin candidates, document equivalence and historical dispositions. Original source and artifacts verified where available; quantitative audit, dependencies, integration interfaces, original tests and relevant economic/quality evidence recorded. Unavailable evidence remains explicitly unresolved.
3. Selection: applicable eligibility gates and all scoring criteria supported by comparable evidence, official weighted scoring and sensitivity analysis completed; report tradeoffs, uncertainty and baselines. If evidence cannot establish a verified winner, record an inconclusive qualification and permit reversible provisional adoption with explicit rationale and reopening criteria.
4. Adoption: selected original system installed and integrated with a representative host; configuration, rollback, offline end-to-end smoke, and regression tests verified; necessary changes justified and minimized.
5. Handoff: reproducible instructions, pinned artifacts, architecture and test documentation, known limitations and outstanding authorization-dependent work recorded. Run canonical verification and report actual results.

Selection is distinct from adoption. A release or production deployment is not implied by these gates and requires separate authorization. Any paid benchmark needed to resolve an evidence gap must remain pending until authorized.

## Document responsibilities

- SPEC.md: objective, scope, constraints and completion gates.
- AGENTS.md: agent operating instructions and evidence semantics.
- docs/SCORING.md: canonical scoring and eligibility methodology.
- docs/SELECTION.md: investigation procedure.
- docs/EVIDENCE.md and operational evidence records: observed results and provenance.
- docs/ARCHITECTURE.md: observed architecture and material decisions.
- docs/MATURITY.md and policy/project-state.json: maturity and applicable controls, independent of product milestones.

If a conflict is found, record it and reconcile with the owner's explicit decisions before applying the affected rule. Preserve template governance and do not claim compliance from documentation alone.

## Active scope — owner decision 2026-12-13

FineCode is a Pi fork outside SWH metrics, ranking, required comparisons and completion gates; Pi-native optimization belongs to FineCode. Original upstream Pi is eligible for the owner-prioritized comparative evidence study, not a FineCode proxy; Pi-specific optimization work stays in FineCode. Oh My Pi remains excluded. Candidate count is open; deduplicate actual execution mechanisms. Whole platforms are not harness candidates; separately identifiable execution components may qualify on their own evidence. Single-harness, multi-harness, multi-provider, multi-model, fixed, adaptive and hybrid architectures are eligible hypotheses, not mandatory features. Existing multi-harness routing implementations may be evaluated; no new router or dispatcher implementation, paid inference, paid compute, training or deployment is authorized. No requirement to integrate Switchyard. Existing Stage technical evidence remains valid at its measured scope. Selection may be provisional and reversible only with explicit evidence and reopening criteria; no verified winner without SCORING gates.


Owner-prioritized comparative study (2026-12-13): ZCode, AngelX, Nomos, original Pi and CodeAF; Andorra under observation. ZCode exclusion on presumed provider lock-in was revoked after multi-provider documentation was identified. This is research priority, not an exclusive shortlist, score or adoption decision. Use observed execution evidence first; see ARCHITECTURE-COMPARISON.md for provenance, identity uncertainties and campaign boundaries.
