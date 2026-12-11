# Operational evidence — pinned candidates

Source inventory verified in [run 48696224100](https://github.com/oigorbrito/swh/actions/runs/48696224100), all four jobs successful.

| Candidate | Physical LOC outside identified test paths | Test-path LOC inside scope | Direct runtime dependencies | Lockfile records |
|---|---:|---:|---:|---:|
| GH-AW | 1731 | 0 | 3 | 33 |
| Jev | 3858 | 0 | 2 | not identified |
| Amplifier | 5604 | 11881 | 2 | 19 |
| Switchyard libsy | 32153 | 478 | 19 (Linux) | 437 workspace |

Lockfile records include development dependencies and, for Rust, the workspace. These are not comparable runtime closures. Amplifier Foundation is pinned to c67e3ada021a5bbb93df9567feb23e2a72c93f55, Core 2.0.2. Physical LOC may include inline tests.

The operational workflow runs original Jev and GH-AW default test suites, Amplifier module suite with real Foundation/Core imports, and Switchyard libsy tests. Other upstream suites (GH-AW release/docker, Amplifier root/seam/evals, Switchyard workspace) are outside this first run. No paid inference. Dependency acquisition/build is online in Docker without secrets; test containers have external networking disabled. Python image was digest-pinned in the successful run. Rust image digest was observed in the successful run and is pinned in the follow-up commit. Jev dependencies remain unlocked; full environment reproducibility is not established. No upstream source patches. Failures or skips must be reported, not converted to PASS. 

## Verified operational results

[Run 48697040754](https://github.com/oigorbrito/swh/actions/runs/48697040754), head 06d071c80de0172d4f3021462c1d1b9801d4fafa, all four jobs passed.

| Candidate | Passed | Failed | Skipped | Deselected | Job |
|---|---:|---:|---:|---:|---|
| Jev | 72 | 0 | 0 | 0 | [149686797335](https://github.com/oigorbrito/swh/actions/runs/48697040754/job/149686797335) |
| GH-AW | 408 | 0 | 1 | 18 | [149686797251](https://github.com/oigorbrito/swh/actions/runs/48697040754/job/149686797251) |
| Amplifier | 968 | 0 | 0 | 0 | [149686796960](https://github.com/oigorbrito/swh/actions/runs/48697040754/job/149686796960) |
| Switchyard libsy | 495 | 0 | 0 | 0 | [149686797449](https://github.com/oigorbrito/swh/actions/runs/48697040754/job/149686797449) |

Switchyard: 491 unit tests and 4 additional tests across three integration suites; Rust and Cargo 1.99.1. Total 1943 passed. No quality or economic benchmark was run. Original GH-AW provisioning failure was caused by its production .dockerignore, not by test failure. The audit-specific Dockerfile ignore override resolved it. No upstream code changed.

Remaining gates: runtime dependency closure, integration coupling and complexity, security advisory investigation, comparison of external economic evidence and final selection. No candidate eliminated by this operational gate.
