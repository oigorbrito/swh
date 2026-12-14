# SWH — canonical active status

Active scope is defined only in [SPEC.md](../SPEC.md); follow the mechanisms-first procedure in [SELECTION.md](SELECTION.md) and the evidence in [ARCHITECTURE-COMPARISON.md](ARCHITECTURE-COMPARISON.md).

| Gate | Status | Evidence |
|---|---|---|
| Mechanism selection | Partial — evidence inventory and conditional shortlist | [SELECTION](SELECTION.md), [economic comparison](ARCHITECTURE-COMPARISON.md); historical evidence retained |
| A native Stage | PASS | PR37, eight selected tests |
| B1 host integration | PASS 3/3 | run 49140337451 |
| B2 session hold | PASS qualified | run 49141873475; Freehand diagnostic relay only |
| B3a protocol isolation | PASS | run 49142803206; not concurrent host lifecycle |
| B3b fault recovery | PASS | run 49143984630 |
| B3c usage/fixed control | PASS | run 49144757314; 72 physical simulated calls, 6480 tokens, not billing |
| C1 ledger | PASS tested contracts | PR44 run 49145740378; 27 tests, 12 ledger |
| C2 direct economics | UNKNOWN_EXTERNAL | PR45; five published Stage campaigns; no matched selected-host outcomes |
| D independent adoption | NOT SELECTED | PR46 superseded by PR48; PR47 closed unmerged |
| E handoff | Pending | no adopted runtime |

Pi and mini use native session header configuration; Freehand relay is not adopted. See [session gap](STAGE-SESSION-GAP.md), [outage](STAGE-OUTAGE-EVIDENCE.md), [economic boundary](STAGE-ECONOMIC-DECISION-BOUNDARY.md), [ledger readiness](STAGE-ECONOMIC-READINESS.md). Historical benchmark records retain provenance, not active instructions. FineCode PR383 merged at c1d66660f4d5368da68c64fe6a040a6fc50174e1 after all four workflows passed (49156263851, 49156269572, 49156269577, 49156269787). Test-only fix e03ec3e6bfa8e9fe4a569be5b5a08e17b5e95876 distinguished incompatible from already-applied patches; production importer unchanged. Transfer complete; this is not a measured FineCode benchmark. SCORING unchanged. Next: reconcile existing scientific and empirical evidence by mechanism, including the complementary cost/time analysis, before additional candidate-specific engineering. The reviewed mechanism inventory is consolidated in ARCHITECTURE-COMPARISON.md; empirical time calibration, missing contrasts and final qualification remain pending. No architecture winner. See [reconciliation](RECONCILIATION.md).


Owner-prioritized empirical comparative study: see SPEC.md and ARCHITECTURE-COMPARISON.md. Historical FrontierHarness aggregate screening is not a current Arena elimination gate. CodeAF evidence remains in ROUTER-NECESSITY-CODEAF.md. No verified winner.
