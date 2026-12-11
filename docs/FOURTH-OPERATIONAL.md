# Fourth batch — all nine remaining repositories

Nine independent jobs, fail-fast false, pinned source and image, network disabled during execution. No paid model calls or training. Scope is intentionally bounded: ORBIT original metrics tests; RouteProfile original import tests; vLLM original session replay tests; six SWH-authored component probes (RouteLLM, CARROT, GraphRouter, Router-R1, SkillOrchestra, xRouter). RouteLLM/CARROT extract unmodified original class AST to avoid unrelated imports and weight downloads; not package-install proof. Other probes load original module directly to avoid GPU/training initialization. GraphRouter synthetic forward uses random initialization, not training. SkillOrchestra and xRouter utility probes are not routing-policy verification. No full-system PASS inferred. All results pending CI.

Third batch run 48709840975 passed all five jobs: ACRouter 9, AgentOpt 9, RouteFM 4, SAVERouter 11, LLMRouter 11 (one skipped), 44 total; cumulative 3177 across twelve repositories with scoped tests. ACRouter replay again reproduced 73.30% and USD86.72, conditional verifier-assisted evidence. PR10 merged fb30e490217b4871784fa3a294176f48118a2e78.

## First execution

Run 48710653265: eight of nine jobs passed. ORBIT failed before metric tests could execute because utils/__init__.py imports data, build_model and embedding modules, and the minimal NumPy-only environment lacked pandas. The audit now provisions the original CPU CI dependency set (torch 2.8.0, torchvision 0.23.0, requirements-ci.txt, git for upstream VCS dependencies). No test removed, no upstream modification. Revalidation pending.
