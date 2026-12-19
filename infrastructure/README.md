# Infrastructure Workstream

## Scope

- `docker/`: reproducible local development and packaging.
- `deployment/`: environment and deployment definitions when approved.
- `observability/`: logs, metrics, traces, dashboards, and alerting design.

## Principles

- Keep local development reproducible.
- Separate logical architecture from actual deployment topology.
- Keep secrets out of Git; use environment-based local configuration and an approved secret manager for deployed environments.
- PostgreSQL remains the transactional source of truth.
- Add Redis, queues, CDN, load balancers, and managed services only when justified.
- No infrastructure spend or deployment is authorized by creating this scaffold.

## Status

Documentation scaffold only. No containers, cloud resources, CI/CD, monitoring stack, or deployment have been provisioned.