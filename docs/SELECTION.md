# Selection protocol

## Goal

Compare the three hosts with the same original Switchyard Stage policy and matched controls. No new router or unrelated candidate discovery. See [STATUS.md](STATUS.md).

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

## Active scope — owner decision 2026-12-13

SWH adopts NVIDIA Switchyard Stage as the selected router direction and evaluates exactly three alternative hosts: Pi, mini-swe-agent and Microsoft Freehand. These are separate architectures, not simultaneous agents or an automatic harness selector. Prefer the economical model with escalation to the strong model. Verify actual upstream Stage policy identity; Composite and Plan/Execute are not interchangeable. No host winner established. Fixed models and increased effort remain controls. Pi-only configurations, Virtual Models and native Jev research belong to FineCode (https://github.com/oigorbrito/FineCode/pull/383); retain Pi evidence needed for SWH integration. No further unrelated candidate discovery. Historical records are provenance, not active instructions. This decision supersedes earlier open-ended selection scope; scoring weights, quality gate and spending restrictions remain unchanged. See [active status](docs/STATUS.md) from repository root.
