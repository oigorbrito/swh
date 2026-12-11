# Adoption triage — 2026-12-11

Owner requested stricter elimination before weighted scoring. This is a work-priority filter, not a modification of SCORING.md or a statistical quality verdict. Preserve the full registry and reopen suspended candidates on concrete new evidence. No language or architecture exclusion.

Reviewed pinned original READMEs from the registry and original four commits in EVIDENCE.md. Prior evidence remains in CONSOLIDATED-EVIDENCE.md.

| Candidate | Disposition | Reason |
|---|---|---|
| Switchyard | Active | Native libsy, agent-stage routing, gateway integrations |
| UncommonRoute | Active | Local proxy for coding agents; lock and artifact gaps remain |
| JevAgentHarness | Active | Per-step decision proxy; inconclusive paired quality |
| BlockRun | Active | Product-neutral deterministic routing core used by agent products |
| Autohand | Active | OpenAI-compatible gateway and agent integration |
| vLLM Semantic Router | Active | Standalone gateway, CPU decision model and agent connect |
| RouteLLM | Active | Original trained routers and OpenAI-compatible serving |
| LLMRouter | Active | OpenClaw serving and agentic policies; distinguish selected policy |
| ACRouter | Active conditional | Runtime integrations and published LoRA; verifier-assisted benchmark not transferable |
| ORBIT | Reclassified | Offline evaluation and research toolbox; retain method sources |
| AgentOpt | Excluded current snapshot | Original README labels adaptive per-call routing under development |
| Amplifier Routing Matrix | Reclassified | Ranked static semantic-role mapping; retain as baseline/component |
| GH-AW Router | Reserve | Caller supplies classification; no provider call or history; standalone decision service exists, not excluded on architecture |
| RouteFM | Reserve | Frozen published checkpoints; embedding/context prerequisites and host integration need proof |
| SAVERouter | Suspended | No verified ready-to-use policy or adoption contract in current evidence |
| RouteProfile | Reclassified | Profiling component and training-free similarity methods; examine through existing router integration |
| GraphRouter | Reserve | QA-focused research implementation; evaluate through LLMRouter before duplicate integration |
| Router-R1 | Reserve | Released trained weights, also integrated in LLMRouter; prefer shared serving path first |
| SkillOrchestra | Suspended | Exploration/learning pipeline; reusable learned handbook and deployable contract not verified |
| xRouter | Suspended | Archived training-oriented stack; documented API but deployable checkpoint not verified |
| CARROT | Suspended | Published checkpoints and demo exist; code license and adoption path unresolved |

Counts: 9 active (including one conditional), 4 reserve, 3 reclassified, 4 suspended, 1 excluded at pinned snapshot. Total 21. Reserve/suspended entries are not assigned zero or declared statistically inferior. No duplicate implementation equivalence is asserted. Reclassified components may still inform or be adopted as part of an existing system. Resume reserve work only when a concrete artifact or interface can resolve the stated gap. Active candidates still need complete comparable quality and cost evidence before final selection. Discovery remains open under SPEC.md; no paid compute or training.
