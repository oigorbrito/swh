# Provisional adoption — direct Pi fixed

Pin original Pi fa1dfe54714cb1f59a5d53d2fc84cbf3d9735e00 (1.10.0), node22 trixie image digest and npm lock. Build catalog and original sources without source patches. Workflow pi-direct-fixed-smoke.yml builds Pi alone; no router binaries or test relay. Runtime network none, dummy credentials, temporary HOME and agent directory.

Acceptance: real CLI executes scripted failing bash and recovery tool, remains fixed cheap, finishes; fresh invocation explicitly selects strong, then restores cheap, no prior task context. Five physical requests total. No automatic escalation in direct mode. Synthetic provider only; not quality or billing. CI pending until observed. Reproducible via workflow_dispatch. No changes to global Pi settings, FineCode, actual provider credentials or paid endpoint. Rollback is explicit model selection/config restoration between invocations, not in-flight migration. Production provider/model selection remains unauthorized.
