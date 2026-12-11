# SWH — LLM routing system selection

SWH is an independent exploratory project to select an existing functional LLM routing system, adopt it, and customize only where evidence justifies it. It is not a new router implementation or a claim of maturity or compliance.

Adopt before building; reuse before reimplementing; simplify before adding; measure before deciding.

## Project purpose

Compare JevAgentHarness, NVIDIA Switchyard, GH-AW Router and Microsoft Amplifier Routing Matrix without predetermined architecture, language, harness, provider or model preferences. Preserve the original systems during evaluation. No paid inference or training without explicit authorization.

See [selection protocol](docs/SELECTION.md), [evidence](docs/EVIDENCE.md), [architecture](docs/ARCHITECTURE.md) and [maturity](docs/MATURITY.md).

## Canonical verification

```bash
python scripts/harness.py
python -m unittest discover -s tests -v
```

These commands verify the repository template, not candidate performance.

## Bootstrap gaps

Select a real license (see LICENSE-SELECT.md); verify repository rules and platform controls; enable Scorecard only with pinned actions when appropriate. Record observable facts in policy/project-state.json.

## Basic usage

**STATUS: NOT_RELEASED**

No routing implementation selected or released.

## Defect reporting

Use GitHub Issues for non-sensitive defects. Follow SECURITY.md for security reports.

## Maturity semantics

Product stage is descriptive, not OSPS maturity evidence. See AGENTS.md and docs/MATURITY.md. IMPLEMENTED != EXECUTED, EXECUTED != VERIFIED.
