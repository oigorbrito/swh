# Candidate evidence — 2026-12-10

Remote GitHub API observations; not independent execution. Historical router inventory; not the active candidate registry. See [decision register](DECISION-REGISTER.md).

| Candidate | Pinned commit | Source scope | Files | Bytes |
|---|---|---|---:|---:|
| Jev | [f293219](https://github.com/JevAgentHarness/JevAgentHarness/commit/f2932199e1ef1d9f089b51d39430c87be0f560b5) | src | 19 | 189106 |
| Switchyard | [f4ecad9](https://github.com/NVIDIA-NeMo/Switchyard/commit/f4ecad910e0a6889870ae638f1f7964566729d65) | crates/libsy | 61 | 1216814 |
| GH-AW | [b0fe002](https://github.com/githubnext/gh-aw-router/commit/b0fe002cb3379af68cc28a7310c7e452ff86c22b) | src | 10 | 56572 |
| Amplifier | [2d25dd3](https://github.com/microsoft/amplifier-bundle-routing-matrix/commit/2d25dd3ac991790f0ac912a0eb5e5c3e14bb0dcd) | modules | 39 | 718514 |

Counts are Git blob sizes for .py/.rs/.ts/.js files, including possible colocated tests; scopes differ and are not dependency closures.

## Upstream CI observations

- [Switchyard CI](https://github.com/NVIDIA-NeMo/Switchyard/actions/runs/48635195846): 14 jobs successful; three separate workflows had startup failures.
- [Amplifier CI](https://github.com/microsoft/amplifier-bundle-routing-matrix/actions/runs/47961558931): nine jobs successful.
- [GH-AW CI](https://github.com/githubnext/gh-aw-router/actions/runs/47772287579): Linux, Windows and container jobs passed; advisories job failed at pip-audit. Root cause pending.
- Jev: no Actions runs returned for pinned commit; not evidence of test failure.

## Pending

Exact LOC, transitive dependencies, independent original tests, simulated execution, economic source revalidation and final selection. Historical benchmark figures are intentionally not promoted to verified evidence. Earlier screening also considered BEST-Route, Hybrid LLM and One Head, Many Models; their artifact availability and eligibility remain unresolved.

No winner, implementation or paid inference.
