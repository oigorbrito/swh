# Selection protocol

## Goal

Select the smallest sustainable, model- and provider-agnostic existing task execution architecture delivering competitive verified quality and low all-in CPA. Start with original standalone harnesses; require demonstrable incremental value before adding external components. See [decision register](DECISION-REGISTER.md).

## Gates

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

## Focused decision sequence

The SWH selects the smallest sustainable, provider- and model-agnostic task execution architecture that achieves strong verified task quality and low all-in cost per correctly resolved task. Prefer an original standalone harness and its existing configuration, role selection and escalation; add an existing external router only when matched evidence establishes incremental benefit after engineering and operating costs. No new router, automatic multi-harness dispatcher, redundant platform or paid inference, training or deployment. FineCode is outside SWH selection, scoring, controls and completion criteria; original Pi may appear solely as published scientific evidence. Oh My Pi is excluded. OpenHands and Cline are platforms, excluded from direct selection; a separable original execution component may only re-enter on concrete evidence of suitability. CodeAF senior-dev, mini-swe-agent and Freehand core are the focused shortlist, not ranked winners. OpenCode is secondary only on discriminating evidence. Stage is deferred; other routers are historical or conditional evidence, not mandatory work. Candidate count is open only when evidence could change the decision. Preserve docs/SCORING.md unchanged.

1. Audit original shortlisted harnesses: runtime LOC, dependencies, supported interfaces, provider independence, isolation, and maintenance burden. Assess actual original configuration, not hypothetical components.
2. Compare fixed economical, economical higher-effort and strong-model configurations on matched published evidence. Preserve uncertainty and all-in CPA.
3. Inspect existing native role selection or escalation only where relevant. Do not mistake role orchestration with one model for evidence of dynamic routing benefit.
4. Consider external routing only after identifying an actual quality/economic gap and a specific matched contrast capable of resolving it. Otherwise defer it.
5. Close each candidate with a disposition and reopening condition. Provisional reversible adoption is distinct from verified selection; no incomplete ranking.
