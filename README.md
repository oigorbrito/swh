# SWH — economical harness adoption

Three alternative harnesses: Pi, mini-swe-agent and Microsoft Freehand. Switchyard Stage is optional; FineCode is the Pi-only comparison baseline. Independent SWH adoption is unresolved. Offline Stage integration contracts are verified; economic qualification and product adoption are unresolved.

Start at [STATUS](docs/STATUS.md), then [SPEC](SPEC.md), [architecture](docs/ARCHITECTURE.md), [selection](docs/SELECTION.md) and [scoring](docs/SCORING.md). Pi-only research belongs to [FineCode](https://github.com/oigorbrito/FineCode/pull/383).

## Canonical verification

```bash
python scripts/harness.py
python -m unittest discover -s tests -v
```

No paid inference, training or deployment without explicit authorization. See SECURITY.md and LICENSE.


## Active scope — owner decision 2026-12-13

Owner clarification 2026-12-13: FineCode owns Pi-only adoption and native Pi optimization and is the external comparison baseline. SWH must justify an independent architecture by incremental economic or quality benefit over FineCode. Investigate mini-swe-agent and Freehand primarily, retain Pi + Switchyard as a composed alternative. Stage is optional; fixed configurations are eligible controls or provisional alternatives only when they do not duplicate FineCode. No mandatory router, new routing algorithm, automatic multi-host dispatcher, unrelated candidates or paid inference. Reversible provisional selection is permitted, not a verified winner or waiver of the canonical rubric. If no incremental benefit is defensible, defer independent SWH adoption rather than duplicate FineCode.

## Basic usage

**STATUS: NOT_RELEASED**

No adopted product runtime or release. The commands above verify repository governance and offline economic ledger tests. See docs/STATUS.md for separate Stage CI evidence.
