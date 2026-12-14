# Agent Instructions

These instructions are a repository adapter built on externally defined controls. They are **not themselves an OpenSSF, NIST, or DORA requirement**.

> **Core Evidence Rule:**
> **IMPLEMENTED != EXECUTED, EXECUTED != VERIFIED**
> No agent should assume something works or is compliant merely because code was written. Observable, executable evidence is the only accepted criterion.

Before modifying code or documentation:

1. Read `policy/project-state.json`, `docs/MATURITY.md`, `docs/ARCHITECTURE.md`, and `docs/TESTING.md`.
2. Run `python scripts/harness.py` before claiming the repository is ready.
3. Never convert missing, stale, inaccessible, or unexecuted evidence into `PASS`.
4. Use these exact meanings for findings:
   - `PASS`: evidence was found or executed and satisfies the local check.
   - `GAP`: an applicable local requirement is not satisfied.
   - `UNKNOWN_EXTERNAL`: the requirement depends on repository/platform state that this harness cannot prove locally.
   - `NOT_APPLICABLE`: the documented trigger is not currently true.
5. Product labels such as `prototype`, `MVP`, or `production` are descriptive only. They do not promote OSPS maturity.
6. If a release is observed (state file or Git tag), run release-conditioned checks and report every newly applicable gap.
7. If maintainer count or user population changes materially, signal `MATURITY_REASSESSMENT_REQUIRED`; never silently promote the target level.
8. Do not add any security, release, architecture, or compliance claim without versioned or externally verifiable supporting evidence.
9. Prefer the smallest change that closes a documented gap. Do not add controls for appearance only.
10. After material project changes, rerun the harness and tests.

## SWH-specific operating instructions

Before any SWH selection or adoption work, also read [SPEC.md](SPEC.md), [docs/SELECTION.md](docs/SELECTION.md), [docs/SCORING.md](docs/SCORING.md), and the applicable evidence records. SPEC defines the objective and constraints; SCORING is the canonical selection rubric; SELECTION defines the investigation procedure. Do not silently resolve conflicts by changing owner-approved decisions.

- Work autonomously in extended, multi-candidate blocks. Do not stop at individual candidates, discoveries, PRs, or nonblocking CI waits. Continue all independent authorized tasks, correct failures where feasible, and record gaps without treating them as blockers. Consolidate results at substantive gates; request owner intervention only for indispensable decisions, financial authorization, or technical blockers that cannot be resolved autonomously. Never claim work continues outside the available execution session.
- Search within the active scope using scientific benchmarks and literature. Historical broad discovery is closed unless the owner explicitly reopens it. Deduplicate equivalent implementations and distinguish deployable systems, research methods, and evaluation platforms.
- Adopt existing original implementations first; do not build a replacement router or automatically import RMH code. Pin upstream snapshots and verify artifacts, dependencies, interfaces, licenses, and original tests.
- Apply the owner-approved rubric and non-compensatory quality gate in SCORING uniformly. Do not alter weights, fabricate missing scores, conflate unit tests with task quality, or declare a winner from incomparable or incomplete evidence. Report sensitivity and uncertainty.
- Prefer published benchmark evidence and reproducible offline evaluation. Separate actual execution, replay, simulation, and author claims. Include fixed-model baselines and cost of classification, retries, and cache.
- No paid inference, paid compute, training or deployment without explicit owner authorization. Owner authorization dated 2026-12-11 permits merges of validated SWH PRs without individual approval; require green applicable CI, reviewed evidence, no conflicts, and dependency order. Use branches and PRs; preserve upstream behavior and third-party license notices. Isolate untrusted candidate execution without provider credentials, and restrict external network access during tests.
- Do not mark a gate complete without evidence appropriate to that gate. Report canonical harness/test results and distinguish local execution from hosted CI. If no defensible winner can be established, report the gap rather than forcing a choice.

- Owner direction 2026-12-11: prioritize discriminatory tests and explicit falsification hypotheses over generic test counts; apply [docs/DISCRIMINATORY-EVALUATION.md](docs/DISCRIMINATORY-EVALUATION.md). Preserve SCORING.md and distinguish concrete failure from missing evidence.

- Owner direction 2026-12-12: local, remote and hybrid routing are equally eligible; account for all decision and inference costs. External architecture eligibility does not authorize spend.

- Owner clarification 2026-12-12: the research object is the complete task execution architecture: fixed-model harness, external router + harness, native routing harness, model cascade, or hybrid. Models are experimental controls, not selection candidates. Investigate internal models and checkpoints only when required to establish architecture identity, adoption feasibility or all-in cost. Prioritize architecture-level discriminatory evidence in [docs/ARCHITECTURE-COMPARISON.md](docs/ARCHITECTURE-COMPARISON.md).

## Canonical execution scope

The SWH selects the smallest sustainable, provider- and model-agnostic task execution architecture that achieves strong verified task quality and low all-in cost per correctly resolved task. Prefer an original standalone harness and its existing configuration, role selection and escalation; add an existing external router only when matched evidence establishes incremental benefit after engineering and operating costs. No new router, automatic multi-harness dispatcher, redundant platform or paid inference, training or deployment. FineCode is outside SWH selection, scoring, controls and completion criteria; original Pi may appear solely as published scientific evidence. Oh My Pi is excluded. OpenHands and Cline are platforms, excluded from direct selection; a separable original execution component may only re-enter on concrete evidence of suitability. CodeAF senior-dev, mini-swe-agent and Freehand core are the focused shortlist, not ranked winners. OpenCode is secondary only on discriminating evidence. Stage is deferred; other routers are historical or conditional evidence, not mandatory work. Candidate count is open only when evidence could change the decision. Preserve docs/SCORING.md unchanged.

At the start of every session, read the current remote main (or explicitly identified working revision), AGENTS.md, SPEC.md, docs/STATUS.md, docs/SELECTION.md, docs/SCORING.md and docs/DECISION-REGISTER.md. The repository is the durable source of truth, not chat history or handoff prose. Explicit new owner decisions must be reconciled into the normative files before dependent work proceeds. Historical reports are evidence only, not instructions. Record decision, evidence, disposition, next discriminator and stop/reopen condition; do not repeat resolved discovery. When a gap cannot be resolved with available evidence, record it and advance other discriminators. Do not claim a completed gate without the requisite evidence.
