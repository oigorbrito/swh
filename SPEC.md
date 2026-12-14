# SWH — Project specification

**Status:** exploration; independent architecture selection pending. This specification records project decisions, not implemented product capabilities or OSPS compliance.

## Objective

Select the most defensible economical task execution architecture among evidence-qualified independent harnesses, native routing and optional external routing, using the canonical rubric. Adopt provisionally only if justified; no required FineCode comparison.

## Normative evaluation

[docs/SCORING.md](docs/SCORING.md) is the single canonical source for owner-approved weights, scoring formulas, quality eligibility, evidence coverage and sensitivity analysis. Weights must not change without explicit owner approval. [docs/SELECTION.md](docs/SELECTION.md) defines the audit procedure. Compare only sufficiently matched workloads, model pools, tariffs, harnesses, reasoning settings and verifier protocols. Distinguish independent execution, published execution, replay, simulation and author claims. Record missing evidence and uncertainty; do not equate a passing software test suite with task-solving quality.

## Operational constraints

Work autonomously in extended multi-candidate blocks; do not stop after individual discoveries, candidate audits, or nonblocking CI waits. Resolve feasible failures, continue independent work, and consolidate evidence at substantive gates. Owner intervention is reserved for indispensable decisions, financial authorization, or technical blockers that cannot be resolved autonomously. No paid inference, paid compute, training or deployment without explicit owner authorization. The owner authorized validated SWH merges on 2026-12-11; require green applicable CI, reviewed evidence and no conflicts. Use branches and PRs. Prefer original published artifacts and offline tests; preserve licenses and isolate upstream code execution without provider secrets. The SWH repository uses MIT; incorporated components retain applicable upstream terms. Do not select a winner solely on code size or feature count.

## Acceptance and completion gates

1. Scope: pin the eligible independent alternatives and optional Switchyard Stage; document historical dispositions.
2. Evidence: original source and artifacts verified where available; quantitative audit, dependencies, integration interfaces, original tests and relevant economic/quality evidence recorded. Unavailable evidence remains explicitly unresolved.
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

Owner clarification 2026-12-13 (supersedes earlier scope decisions): FineCode is a Pi fork and is outside SWH metrics, candidate ranking, required comparisons and completion gates. Pi-native optimization belongs exclusively to FineCode. Published upstream Pi results may be retained as scientific context, never as FineCode proxies. SWH independently selects economical, model/provider-agnostic task execution architectures under the unchanged canonical rubric. Candidate count is open to evidence-first screening; CodeAF, Freehand, OpenHands SDK and mini-swe-agent are active screening paths; OpenCode and Cline secondary. Oh My Pi excluded; avoid redundant Pi forks. Evaluate original fixed-model and native routing configurations before optional external routing. Stage is deferred for adoption, not mandatory; original Pi + Stage technical evidence remains available as an optional composed path, not a FineCode comparison. No new router, automatic harness dispatcher, paid inference, training or deployment. Provisional reversible selection may be justified by evidence; verified winner requires canonical gates. Defer adoption if evidence is insufficient.

