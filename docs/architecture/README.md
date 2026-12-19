# Architecture Overview

## Product shape

Yolk'n Sip is initially a one-outlet food business. The platform supports customer ordering and outlet operations through one coherent application.

## Logical workstreams

1. Frontend: customer and staff experiences.
2. Backend: business APIs and modular domain logic.
3. Intelligence: measured, policy-bounded evaluation and assistance.
4. Infrastructure: runtime packaging, deployment, and observability.

## Initial technical direction (proposed, not an implementation approval)

- React + TypeScript frontend.
- Python + FastAPI modular monolith.
- PostgreSQL as primary transactional database.
- Optional Redis and background processing only when justified.
- Docker for reproducible packaging.
- Cross-cutting logs, metrics, traces, security, and tests.

## Architecture constraints

- One repository does not mean one deployable process forever; deployment boundaries are decided from evidence and operational need.
- One logical module does not mean one microservice.
- Frontend and intelligence components cannot bypass backend policy enforcement.
- Payment, inventory reservation, and order lifecycle integrity belong in backend transactions.
- Production deployment and paid infrastructure require a separate explicit gate.

## Status vocabulary

Distinguish proposed, approved, implemented, verified, and operationally validated. A document or folder in this repository is not proof that its described system exists.