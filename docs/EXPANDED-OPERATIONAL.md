# Expanded operational batch

The selected original suites are UncommonRoute pytest, BlockRun npm run check and Autohand cargo test --locked. Dependencies are provisioned online inside Docker without provider credentials; test execution is externally network-isolated. No paid inference, training, or upstream patches. UncommonRoute model weights absent from the checkout/cache may block tests; report such a gap rather than substituting a classifier. Node image is tag-based and not fully pinned. Rust uses the upstream rust-toolchain.toml. BlockRun committed-dist parity, cross-platform Autohand CI, and trained-artifact provenance remain separate checks.

Manifest observations: BlockRun declares zero runtime dependencies and four dev dependencies; UncommonRoute declares seven runtime dependencies; Autohand declares 18 runtime dependencies. All have lockfiles. Autohand uses Routes Attribution License, not MIT: preserve notices and commercial attribution conditions (source: pinned LICENSE). UncommonRoute published held-out economics are for the trained router; do not transfer the result to unverified artifacts. Results pending.

## First execution evidence

[Run 48702766660](https://github.com/oigorbrito/swh/actions/runs/48702766660): BlockRun passed typecheck, build and 213 tests in 12 files. UncommonRoute failed before tests: uv 0.12.6 rejected the committed lock as needing an update. This is a reproducibility GAP for the tested toolchain, not a functional failure. The next run preserves the original lock and logs both hashes if fresh resolution is necessary. Any resulting functional PASS is explicitly for the re-resolved environment, not original lock reproducibility. Node base image pinned to observed digest. Autohand result pending at this observation.

## Revalidation results

Run [48703074949](https://github.com/oigorbrito/swh/actions/runs/48703074949), head d89101e8f3c095eb23762f1d2d86de11dc647bbd: all three matrix jobs passed. BlockRun job 149707272910: 213 tests in 12 files, typecheck and build. Autohand job 149707273295: 257 unit tests and one integration test, 258 total, no failures. UncommonRoute job 149707273205: original lock rejected again; alternate resolution succeeded; 719 passed, one skipped, two warnings, 144.49 seconds. Functional PASS is limited to alternate environment; original lock reproducibility GAP remains. Lock hashes from logs:

```
2026-12-11T03:05:16.9608030Z #8 18.43 db44435e290bf422f629bef138a612f46b540265dc72258eedabca7489c11254  /tmp/original-uv.lock
2026-12-11T03:05:17.1445178Z #8 18.43 7752de95877f06568d173cda54aead3ff9562ea7ff3b6b7a99c54606c9da3e40  uv.lock
```

Combined unique passing test instances across seven audited candidates: 3133 (previous four 1943 plus 1190). Do not interpret counts as benchmark task quality. No paid inference.
