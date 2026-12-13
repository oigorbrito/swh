# SWH — Project specification

**Status:** exploration; owner-selected integration direction, validation pending. This specification records project decisions, not implemented product capabilities or OSPS compliance.

## Objective

Select and adopt the existing complete agent-task execution architecture (fixed-model harness, router + harness, native routing harness, model cascade, or hybrid) that best balances economic efficiency and verified task quality with simple integration, maintainability, routing capability and operational performance. SWH is independent of RMH. Reuse original upstream components before customizing; do not design a replacement router before selection.

## Scope and discovery

Candidate count is open. Models are experimental controls, not standalone selection candidates. Compare whole execution systems, not model rankings or classifier rankings. Investigate model artifacts only when needed for policy identity, feasibility or costs. See [architecture comparison](docs/ARCHITECTURE-COMPARISON.md). Integrated agent harnesses, proxies, libraries, cascades, orchestrators and learned decision models are eligible. No predetermined programming language, architecture, model, provider or integration style. Local, remote and hybrid routing are equally eligible; include all decision and inference costs. Eligibility does not authorize spending. Discover systematically through benchmarks, papers, surveys and original repositories; stop discovery only at documented saturation of relevant sources, not an arbitrary count. Classify research-only artifacts and benchmark platforms separately from adoptable implementations; revisit when evidence warrants. Include fixed-model policies as baselines and eligible final adoption outcomes, including the possibility that routing offers no benefit in a given workload. Compare fixed inexpensive and strong models against routing; record applicable checks without silently changing scoring weights.

## Normative evaluation

[docs/SCORING.md](docs/SCORING.md) is the single canonical source for owner-approved weights, scoring formulas, quality eligibility, evidence coverage and sensitivity analysis. Weights must not change without explicit owner approval. [docs/SELECTION.md](docs/SELECTION.md) defines the audit procedure. Compare only sufficiently matched workloads, model pools, tariffs, harnesses, reasoning settings and verifier protocols. Distinguish independent execution, published execution, replay, simulation and author claims. Record missing evidence and uncertainty; do not equate a passing software test suite with task-solving quality.

## Operational constraints

Work autonomously in extended multi-candidate blocks; do not stop after individual discoveries, candidate audits, or nonblocking CI waits. Resolve feasible failures, continue independent work, and consolidate evidence at substantive gates. Owner intervention is reserved for indispensable decisions, financial authorization, or technical blockers that cannot be resolved autonomously. No paid inference, paid compute, training or deployment without explicit owner authorization. The owner authorized validated SWH merges on 2026-12-11; require green applicable CI, reviewed evidence and no conflicts. Use branches and PRs. Prefer original published artifacts and offline tests; preserve licenses and isolate upstream code execution without provider secrets. The SWH repository uses MIT; incorporated components retain applicable upstream terms. Do not select a winner solely on code size or feature count.

## Acceptance and completion gates

1. Discovery: documented search coverage, pinned candidates, deduplication and recorded exclusions with reasons.
2. Evidence: original source and artifacts verified where available; quantitative audit, dependencies, integration interfaces, original tests and relevant economic/quality evidence recorded. Unavailable evidence remains explicitly unresolved.
3. Selection: applicable eligibility gates and all scoring criteria supported by comparable evidence, official weighted scoring and sensitivity analysis completed; report tradeoffs, uncertainty and baselines. If evidence cannot establish a winner, record an inconclusive decision rather than inventing scores.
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


## Owner decision — 2026-12-13 (supersedes earlier exploration scope)

SWH now focuses exclusively on adopting and validating Pi + NVIDIA Switchyard Stage Router: economical model preferred, strong model escalation when needed. This is an owner-selected engineering direction, not a statistical victory or proof of implementation. Preserve original integration and distinguish Stage from Composite and Plan/Execute. Fixed Pi is an experimental control, not an independent product research track. Pi-only upstream, configuration, Virtual Models and native Jev research belongs to FineCode: https://github.com/oigorbrito/FineCode/pull/383. No new unrelated candidate discovery. Historical evidence remains available for provenance and controls; earlier open selection instructions no longer govern the active scope. Existing scoring, quality margin, evidence requirements and spending restrictions remain unchanged. No paid inference, training or deployment authorized.
