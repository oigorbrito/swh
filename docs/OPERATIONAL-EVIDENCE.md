# Operational evidence — pinned candidates

Source inventory verified in [run 48696224100](https://github.com/oigorbrito/swh/actions/runs/48696224100), all four jobs successful.

| Candidate | Physical LOC outside identified test paths | Test-path LOC inside scope | Direct runtime dependencies | Lockfile records |
|---|---:|---:|---:|---:|
| GH-AW | 1731 | 0 | 3 | 33 |
| Jev | 3858 | 0 | 2 | not identified |
| Amplifier | 5604 | 11881 | 2 | 19 |
| Switchyard libsy | 32153 | 478 | 19 (Linux) | 437 workspace |

Lockfile records include development dependencies and, for Rust, the workspace. These are not comparable runtime closures. Amplifier Foundation is pinned to c67e3ada021a5bbb93df9567feb23e2a72c93f55, Core 2.0.2. Physical LOC may include inline tests.

The operational workflow runs original Jev and GH-AW default test suites, Amplifier module suite with real Foundation/Core imports, and Switchyard libsy tests. Other upstream suites (GH-AW release/docker, Amplifier root/seam/evals, Switchyard workspace) are outside this first run. No paid inference. Dependency acquisition/build is online in Docker without secrets; test containers have external networking disabled. Docker base tags are mutable; versions from logs are evidence for this run, not a fully reproducible environment. No upstream source patches. Failures or skips must be reported, not converted to PASS. Results pending.
