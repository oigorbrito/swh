# Stage common-transport qualification

Decision: use original Switchyard Server as the common experimental transport, not a mandatory final product dependency. Native alternatives remain eligible only if they implement the same Stage policy. No new routing algorithm.

Pins: Switchyard f4ecad910e0a6889870ae638f1f7964566729d65; Pi fa1dfe54714cb1f59a5d53d2fc84cbf3d9735e00; mini-swe-agent 04d809ceab9df28f9adaed044884180159172930; Freehand 67a968330f376e5b3791e2778caf27cd908c5781.

## Static gate

- Pi: original benchmark/README.md documents Harbor with Pi and server. Native examples/pi implements Composite, not pure Stage. Pi models.md supports custom baseUrl.
- mini-swe-agent: litellm_model.py and litellm_response_model.py forward model_kwargs to completion and responses respectively; proxy path plausible, not verified. Bash-only tool observations may alter Stage signal sensitivity.
- Freehand: docs/config.md supports api_base with openai-responses/openai-chat. Custom headers not implemented according to docs. Need verify stable session identity; do not assume a custom header can be set.
- Switchyard docs/reference/protocols/translation.md: cross-format loss possible; OpenAI formats lack standard tool-result error flag. Explicit test of actual failure representation is mandatory. Server tests accept x-switchyard-session-id and x-session-id; stable session identity required for holds. Separate server instance per task is a possible isolation control, not proof of within-session identity.

## Qualification plan

Use original efficient_first Stage, threshold .5, no classifier initially; freeze other knobs and provider/model IDs before comparison. Prefer same Responses wire where supported, verify observed payloads rather than assume. Compare fixed cheap, cheap increased effort, fixed strong and Stage for each host (12 arms); fixed arms through same server passthrough where feasible, plus direct fixed control to quantify transport effect. Same task, verifier, model pool, effort by model, tariffs, fresh sessions and limits. Cluster repeated attempts by task. No paid inference. No official score from contract tests.

Gate A: original server test subset, previously covered by 121-test native suite, re-execute only selected Stage and transport contracts with pinned isolated build. Gate B: actual unmodified hosts against original server and scripted local providers; capture requests, verify cheap first, critical error escalation, hold continuity, session isolation, tool IDs, reasoning and cache, error paths and cost ledger. Missing or incompatible signals block that host path, not the host generally. Gate B is not implemented or executed by this PR. No synthetic provider quality claim.

Sources: pinned upstream Switchyard benchmark/README.md, examples/pi/README.md, docs/routing_algorithms/stage_router_routing.md, docs/reference/protocols/translation.md, crates/switchyard-server/tests/server.rs; host files above. Historical evidence remains in STATUS.md.
