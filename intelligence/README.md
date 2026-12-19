# Intelligence Workstream

## Scope

A governed home for intelligence capabilities that support Yolk'n Sip operations and engineering.

Potential areas:
- `evaluations/`: datasets, evaluation cases, metrics, and regression harnesses.
- `retrieval/`: retrieval experiments and knowledge-grounding components when justified.
- `workflows/`: bounded workflow orchestration.
- `agents/`: future agent capabilities with explicit tool, policy, and execution boundaries.

## Guardrails

- Begin with deterministic business logic; use AI only where it provides measurable value.
- An AI component must not bypass backend authorization, business policies, or transactional controls.
- Record evaluation criteria and failure modes before relying on model outputs.
- No autonomous financial, pricing, refund, food-safety, or order-state authority is implied.

## Status

Documentation scaffold only. No model, agent, retrieval pipeline, or production intelligence integration has been implemented.