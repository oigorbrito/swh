# Selection protocol

## Goal

Compare evidence-qualified architectures using matched fixed-model controls within eligible harnesses. FineCode is excluded from metrics. Stage optional; candidate discovery open within scope. No new router. See [STATUS.md](STATUS.md).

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

## Active scope — owner decision 2026-12-13

Owner clarification 2026-12-13 (supersedes earlier scope decisions): FineCode is a Pi fork and is outside SWH metrics, candidate ranking, required comparisons and completion gates. Pi-native optimization belongs exclusively to FineCode. Published upstream Pi results may be retained as scientific context, never as FineCode proxies. SWH independently selects economical, model/provider-agnostic task execution architectures under the unchanged canonical rubric. Candidate count is open to evidence-first screening; CodeAF, Freehand, OpenHands SDK and mini-swe-agent are active screening paths; OpenCode and Cline secondary. Oh My Pi excluded; avoid redundant Pi forks. Evaluate original fixed-model and native routing configurations before optional external routing. Stage is deferred for adoption, not mandatory; original Pi + Stage technical evidence remains available as an optional composed path, not a FineCode comparison. No new router, automatic harness dispatcher, paid inference, training or deployment. Provisional reversible selection may be justified by evidence; verified winner requires canonical gates. Defer adoption if evidence is insufficient.

