# SWH — Pi + NVIDIA Switchyard

SWH focuses on the original Pi agent harness with NVIDIA Switchyard Stage Router, preferring an economical model and escalating to a strong model when needed. Integration and economic validation remain pending. This is not a statistical winner or released product.

Pi-only research has moved to [FineCode](https://github.com/oigorbrito/FineCode/pull/383). Historical comparisons remain evidence, not active workstreams.

See [SPEC](SPEC.md), [architecture](docs/ARCHITECTURE.md), [selection protocol](docs/SELECTION.md) and [scoring](docs/SCORING.md).

## Canonical verification

```bash
python scripts/harness.py
python -m unittest discover -s tests -v
```

No paid inference, training or deployment without explicit authorization. See SECURITY.md for sensitive defects and LICENSE for terms.
