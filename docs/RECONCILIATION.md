# Reconciliation register

SWH main ab080cba9c269d38401ba403285565a09e0c36d1 audited: 48 PRs, 47 merged, PR47 closed unmerged, zero open before reconciliation; 48 branch refs including main. No deletion of branches. FineCode PR383 merged at c1d66660f4d5368da68c64fe6a040a6fc50174e1 after all four workflows passed (49156263851, 49156269572, 49156269577, 49156269787). Test-only fix e03ec3e6bfa8e9fe4a569be5b5a08e17b5e95876 distinguished incompatible from already-applied patches; production importer unchanged. Transfer complete; this is not a measured FineCode benchmark.

The single authoritative active scope is [SPEC.md](../SPEC.md). Follow [SELECTION.md](SELECTION.md) and [STATUS.md](STATUS.md); do not treat this file as a second scope definition.

Active workflows: verify, freehand-native-contracts, stage-common-transport, stage-host-smoke. Eleven other original workflow blobs moved verbatim to archive/workflows; scripts and historical records retained. Archived YAML does not run from that path; reproduce at historical commit. No branch deletion. Scorecard example not executable.

STATUS is authoritative for current gates. Earlier candidate registries, plans, PROVISIONAL-BASE and Pi-only research are historical. AGENTS, SPEC, SCORING, governance remain normative. No scoring change. No new inference.

PR53 merged at a60ffb95117b8fc3409228700e41852bebeef947; repository-harness run 49182020711 passed. Latest owner scope removes FineCode from metrics and completion gates; historical upstream Pi results and technical Stage host tests retained. Four active workflows inspected: no FineCode dependency or scoring gate. SCORING unchanged.

## Mechanisms-first reconciliation

PR55 merged at ede13146bd3e0637d739fcaf86163b3d0d48274b; run 49189246802 passed. Owner subsequently clarified that strategy evidence must precede implementation choice, resolution is the economic prerequisite, and single or composed architectures must compete on measured cost-benefit. SPEC owns scope; SELECTION owns procedure; ARCHITECTURE-COMPARISON owns complementary decision table and mechanism contrasts; SCORING owns unchanged official scoring; STATUS owns current gates. Repeated scope paragraphs replaced by links. Historical results retained; no new measurements or runtime changes. No new architecture selection claimed.
