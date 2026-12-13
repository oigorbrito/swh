# SWH — single active status and evidence index

Updated 2026-12-13. Supersedes historical shortlists and next-step instructions. Owner-selected Switchyard Stage; three alternative hosts; no qualified winner. Historical documents remain at original paths for citation stability. Pi-only research transferred in FineCode PR 383 (merge pending verification).

## Decision evidence

| Host + Stage | Direct economic benchmark | Technical evidence | Next gate |
|---|---|---|---|
| Pi | Not located | Upstream integration example (Composite, not automatically Stage); Pi 1.10.0 64 offline tests across 11 suites; B1 actual host smoke PASS | B2 PASS with provider headers; operational robustness |
| mini-swe-agent | Not located | B1 actual host smoke PASS | B2 PASS with LiteLLM headers; operational robustness |
| Freehand | Not located | 210 original provider tests; B1 actual host smoke PASS | B2 PASS via diagnostic relay only; native stateful path GAP |

Switchyard pinned f4ecad910e0a6889870ae638f1f7964566729d65: 121 original native server tests PASS (run 48715958039, job 149750421492), plus earlier libsy evidence. Pi provider 29 tests run 49066249302 and native routing 35 tests run 49123438319; Freehand 210 tests run 49064493356. These are simulated contract checks, not benchmark quality or complete host integration.

## Quantitative reference (not transferable to three hosts)

DeepSWE v1.1, Codex CLI, 113 tasks x 3 attempts. Strong fixed 245/339; cheap fixed 212/339; Stage 247/339, recorded spend ratio .774, CPA saving 23.23%, delta +0.59 pp. Composite 245/339, CPA saving 28.70%; Plan/Execute 235/339, CPA saving 81.34%, delta -2.95 pp. Stage and Composite paired quality unknown. Plan/Execute cannot pass the clustered percentile-bootstrap gate for that campaign given published totals, not universal failure. All costs estimated, incomplete all-in accounting. Source [ECONOMIC-EVIDENCE](ECONOMIC-EVIDENCE.md) and [CLUSTERED-QUALITY-IDENTIFICATION](CLUSTERED-QUALITY-IDENTIFICATION.md). No scores transferred to Pi, mini-swe-agent or Freehand.

Historical host evidence: [nine-arm](FIXED-HARNESS-NINE-ARM.md), [sensitivity](FIXED-HARNESS-SENSITIVITY.md), [provider controls](HARNESS-PROVIDER-CONTROLS.md), [native contracts](NATIVE-HARNESS-CONTRACTS.md), [Jev interaction](JEV-HARNESS-INTERACTION.md), [Jev E25](JEV-NATIVE-E25.md). These are distinct policies and workloads, not Stage results. Independent research [parecer](../research/parecer-independente-2026-12-12/README.md) remains historical evidence on fixed/effort controls, not independently reproduced. Oh My Pi excluded by owner. Other router and host candidates archived from active scope, not declared technically invalid.

## Active gates in order

1. Pin exact source and original Stage policy; verify supported interfaces for all three hosts. No custom routing algorithm.
2. Offline end-to-end integration smoke per host with simulated provider: cheap-first, escalation, context/tool integrity, retries, cost attribution, isolation, rollback. Distinguish unsupported paths from untested.
3. Recover external direct Stage benchmarks or record absence; same model pool, task/verifier, effort and tariffs. No paid inference authorized. Compare cheap/strong fixed and higher effort, and all-in CPA.
4. Apply [SCORING](SCORING.md): 35 economy, 25 quality, 15 adoption, 10 maintenance, 10 routing, 5 operational; paired quality lower bound >= -3 pp. No invented missing scores or winner.
5. Adoption and handoff only after appropriate evidence. No production or paid activity.

## Document map

Active: STATUS, SPEC, AGENTS, README, ARCHITECTURE, SELECTION, SCORING, TESTING, SCOPE-HANDOFF. Historical: all other evidence and candidate registries at original paths, with original dates and provenance; their proposed next steps are superseded. Governance MATURITY, RELEASE, SOURCES and policy remain applicable. Workflows kept for reproducibility; no new runs of unrelated candidate audits as active research. Pi-only workflows retired only after FineCode transfer verified. No branch deletion or history rewrite.

Canonical verification: python scripts/harness.py and python -m unittest discover -s tests -v.

## Current integration qualification

[Common transport qualification](STAGE-COMMON-TRANSPORT.md): original server reference, 12-arm design, static host interfaces and scoped original test workflow. B1 PASS all three original hosts; run 49140337451, merged PR 38. B2 PASS with explicit session identity, run 49141873475, merged PR 39. Pi and mini use configuration only; Freehand uses test-only relay. See [session gap](STAGE-SESSION-GAP.md). B3a PASS concurrent protocol isolation (not concurrent host lifecycle), run 49142803206, PR 41 merged. Cache/reasoning fidelity, provider failover and rollback remain unqualified. No economic winner.

## Gate C readiness

B3b PASS run 49143984630 and B3c PASS run 49144757314 (PRs 42 and 43 merged). Protocol-level fault and usage controls, not live billing or concurrent host lifecycle. New offline ledger rejects incomplete 12-arm data, unmatched tasks, unknown billing and simulation. No direct matched Stage outcomes for the three hosts established; no winner. Paired clustered confidence interval remains required.

## Economic decision boundary

[Five Stage benchmark contrasts](STAGE-ECONOMIC-DECISION-BOUNDARY.md): point CPA saving against strong in all five, premium against cheap in all five, negative cost-matched mixture excess in one. No transfer to selected hosts or paired quality qualification. C1 merged PR44; C2 UNKNOWN_EXTERNAL. No winner.

## Current owner decision and provisional adoption

SUPERSEDED: earlier provisional Pi fixed adoption withdrawn; Stage remains optional. See [PROVISIONAL-BASE.md](PROVISIONAL-BASE.md). Historical router-required statements are superseded. No verified winner or paid inference.

## Active project boundary — latest owner clarification

Owner clarification 2026-12-13: FineCode owns Pi-only adoption and native Pi optimization and is the external comparison baseline. SWH must justify an independent architecture by incremental economic or quality benefit over FineCode. Investigate mini-swe-agent and Freehand primarily, retain Pi + Switchyard as a composed alternative. Stage is optional; fixed configurations are eligible controls or provisional alternatives only when they do not duplicate FineCode. No mandatory router, new routing algorithm, automatic multi-host dispatcher, unrelated candidates or paid inference. Reversible provisional selection is permitted, not a verified winner or waiver of the canonical rubric. If no incremental benefit is defensible, defer independent SWH adoption rather than duplicate FineCode.
PR47 closed unmerged; branch preserved. No independent base selected.
