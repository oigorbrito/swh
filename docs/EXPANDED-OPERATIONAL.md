# Expanded operational batch

The selected original suites are UncommonRoute pytest, BlockRun npm run check and Autohand cargo test --locked. Dependencies are provisioned online inside Docker without provider credentials; test execution is externally network-isolated. No paid inference, training, or upstream patches. UncommonRoute model weights absent from the checkout/cache may block tests; report such a gap rather than substituting a classifier. Node image is tag-based and not fully pinned. Rust uses the upstream rust-toolchain.toml. BlockRun committed-dist parity, cross-platform Autohand CI, and trained-artifact provenance remain separate checks.

Manifest observations: BlockRun declares zero runtime dependencies and four dev dependencies; UncommonRoute declares seven runtime dependencies; Autohand declares 18 runtime dependencies. All have lockfiles. Autohand uses Routes Attribution License, not MIT: preserve notices and commercial attribution conditions (source: pinned LICENSE). UncommonRoute published held-out economics are for the trained router; do not transfer the result to unverified artifacts. Results pending.

## First execution evidence

[Run 48702766660](https://github.com/oigorbrito/swh/actions/runs/48702766660): BlockRun passed typecheck, build and 213 tests in 12 files. UncommonRoute failed before tests: uv 0.12.6 rejected the committed lock as needing an update. This is a reproducibility GAP for the tested toolchain, not a functional failure. The next run preserves the original lock and logs both hashes if fresh resolution is necessary. Any resulting functional PASS is explicitly for the re-resolved environment, not original lock reproducibility. Node base image pinned to observed digest. Autohand result pending at this observation.
