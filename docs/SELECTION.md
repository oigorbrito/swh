# Selection protocol

## Goal

Compare independent alternatives with FineCode as reference; preserve matched fixed controls and optional Stage. No new router or unrelated candidate discovery. See [STATUS.md](STATUS.md).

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

Owner clarification 2026-12-13: FineCode owns Pi-only adoption and native Pi optimization and is the external comparison baseline. SWH must justify an independent architecture by incremental economic or quality benefit over FineCode. Investigate mini-swe-agent and Freehand primarily, retain Pi + Switchyard as a composed alternative. Stage is optional; fixed configurations are eligible controls or provisional alternatives only when they do not duplicate FineCode. No mandatory router, new routing algorithm, automatic multi-host dispatcher, unrelated candidates or paid inference. Reversible provisional selection is permitted, not a verified winner or waiver of the canonical rubric. If no incremental benefit is defensible, defer independent SWH adoption rather than duplicate FineCode.

## Owner clarification — 2026-12-13, expanded screening

FineCode is a Pi fork and owns Pi-native optimization. The owner reopened the number of independent harness candidates, subject to evidence-first screening for incremental benefit over FineCode; avoid redundant Pi forks and keep Oh My Pi excluded. Evaluate original harnesses before optional external routing. CodeAF and OpenHands SDK are screening candidates, not adopted architectures. No automatic dispatcher, new router, paid inference, training or deployment. SCORING remains unchanged. See [router necessity audit](ROUTER-NECESSITY-CODEAF.md).
