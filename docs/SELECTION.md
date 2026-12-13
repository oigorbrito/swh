# Selection protocol

## Goal

Select an existing complete execution system, not design a replacement. Fixed harnesses, external router + harness combinations, native routing harnesses, cascades and hybrids are eligible. Treat underlying models as experimental controls. Use [ARCHITECTURE-COMPARISON.md](ARCHITECTURE-COMPARISON.md) to separate architectural contrasts and avoid model-selection drift.

## Gates

1. Pin upstream commits and inventory source, dependencies, assets and licenses.
2. Measure physical LOC and code-only LOC separately, by runtime, test, research and tooling scope. Report dependency closure, integration surface and required modifications; do not equate bytes with LOC.
3. Run original tests in isolated environments without credentials or paid inference; inspect upstream CI separately. Record exact commands, versions, exit status, logs and exclusions. Review scripts before execution; use no secrets, read-only tokens and restricted network during tests.
4. Exercise supported decision paths with existing fixtures or simulated providers where possible. Assess fallback, session isolation, cache behavior, failure handling and observability; mark unsupported or blocked cases explicitly.
5. Compare published economics: CPA = total cost / correctly solved tasks, resolution, latency, tokens and decision overhead. Distinguish real execution, replay and simulation. Compare only matched tasks, models, harnesses, tariffs, reasoning settings and verification protocols; disclose uncertainty. No new paid quality benchmark.
6. Select a defensible base only after reviewing evidence. Preserve original behavior first; customize selectively afterward.

## Evidence semantics

Use AGENTS.md statuses for applicable checks. External CI success does not imply independently executed tests. Missing evidence is not PASS. Use the owner-approved weights in [SCORING.md](SCORING.md). Do not invent criterion scores or a total ranking when evidence is incomplete.

## Constraints

No paid inference, training or deployment without explicit authorization. Validated SWH merges are authorized by the owner (2026-12-11), subject to AGENTS.md and SPEC.md. No automatic reuse of RMH. Do not build a new router before selection. Prefer a small, reproducible evaluation over a new framework.

## Discriminatory investigation

Apply [DISCRIMINATORY-EVALUATION.md](DISCRIMINATORY-EVALUATION.md) before expanding test coverage. Record candidate/path disposition and reopening evidence; generic regression counts are not selection evidence.

## Owner decision — 2026-12-13 (supersedes earlier exploration scope)

SWH now focuses exclusively on adopting and validating Pi + NVIDIA Switchyard Stage Router: economical model preferred, strong model escalation when needed. This is an owner-selected engineering direction, not a statistical victory or proof of implementation. Preserve original integration and distinguish Stage from Composite and Plan/Execute. Fixed Pi is an experimental control, not an independent product research track. Pi-only upstream, configuration, Virtual Models and native Jev research belongs to FineCode: https://github.com/oigorbrito/FineCode/pull/383. No new unrelated candidate discovery. Historical evidence remains available for provenance and controls; earlier open selection instructions no longer govern the active scope. Existing scoring, quality margin, evidence requirements and spending restrictions remain unchanged. No paid inference, training or deployment authorized.
