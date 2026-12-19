# Yolk'n Sip Platform

A single evolving codebase for the Yolk'n Sip customer experience, outlet operations, backend platform, intelligence capabilities, and deployment infrastructure.

## Workstreams

| Workstream | Path | Responsibility |
|---|---|---|
| Frontend | `frontend/` | Customer and staff web experiences |
| Backend | `backend/` | FastAPI modular monolith and business APIs |
| Intelligence | `intelligence/` | Evaluation, retrieval, workflows, and future agent capabilities |
| Infrastructure | `infrastructure/` | Local runtime, packaging, deployment, and observability |
| Shared documentation | `docs/` | Architecture, decisions, engineering workflow, and learning notes |
| Tests | `tests/` | Cross-workstream and end-to-end quality checks |

## Initial architecture direction

- One repository (monorepo), with workstreams represented by directories—not permanent branches.
- One protected integration branch: `main`.
- Short-lived branches for focused changes, integrated through pull requests.
- Backend begins as a Python/FastAPI modular monolith.
- PostgreSQL is the primary transactional source of truth.
- Redis, queues, external services, and deployment complexity are introduced only when justified.
- Logical modules do not automatically imply separately deployed services.

## Current status

This repository is being established as a learning-and-delivery workspace. The directory READMEs describe intended boundaries; they do not mean application code, integrations, infrastructure, or production deployment already exist.

The first outlet remains the scope. Business policies, requirements, architecture decisions, and implementation gates must be approved through the Yolk'n Sip engineering governance process before production implementation.

## Getting started

Read [the architecture overview](docs/architecture/README.md), then [the engineering workflow](docs/engineering/WORKFLOW.md). Each workstream README records its scope and next implementation prerequisites.

## Branch and pull-request policy

See [CONTRIBUTING.md](CONTRIBUTING.md).