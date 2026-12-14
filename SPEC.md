# SWH — Project specification

**Status:** exploration; independent architecture selection pending. This specification records project decisions, not implemented product capabilities or OSPS compliance.

## Objective

Select the smallest sustainable, model- and provider-agnostic existing task execution architecture delivering competitive verified quality and low all-in CPA. Start with original standalone harnesses; require demonstrable incremental value before adding external components.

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

## Active scope

The SWH selects the smallest sustainable, provider- and model-agnostic task execution architecture that achieves strong verified task quality and low all-in cost per correctly resolved task. Prefer an original standalone harness and its existing configuration, role selection and escalation; add an existing external router only when matched evidence establishes incremental benefit after engineering and operating costs. No new router, automatic multi-harness dispatcher, redundant platform or paid inference, training or deployment. FineCode is outside SWH selection, scoring, controls and completion criteria; original Pi may appear solely as published scientific evidence. Oh My Pi is excluded. OpenHands and Cline are platforms, excluded from direct selection; a separable original execution component may only re-enter on concrete evidence of suitability. CodeAF senior-dev, mini-swe-agent and Freehand core are the focused shortlist, not ranked winners. OpenCode is secondary only on discriminating evidence. Stage is deferred; other routers are historical or conditional evidence, not mandatory work. Candidate count is open only when evidence could change the decision. Preserve docs/SCORING.md unchanged.

At the start of every session, read the current remote main (or explicitly identified working revision), AGENTS.md, SPEC.md, docs/STATUS.md, docs/SELECTION.md, docs/SCORING.md and docs/DECISION-REGISTER.md. The repository is the durable source of truth, not chat history or handoff prose. Explicit new owner decisions must be reconciled into the normative files before dependent work proceeds. Historical reports are evidence only, not instructions. Record decision, evidence, disposition, next discriminator and stop/reopen condition; do not repeat resolved discovery. When a gap cannot be resolved with available evidence, record it and advance other discriminators. Do not claim a completed gate without the requisite evidence.
