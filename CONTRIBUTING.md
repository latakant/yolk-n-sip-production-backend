# Contributing

## Branch model

- `main`: integrated, reviewable baseline.
- `feature/<workstream>-<short-description>`: short-lived feature work.
- `fix/<workstream>-<short-description>`: focused defect correction.
- `chore/<short-description>`: repository maintenance and tooling.

Examples:
- `feature/frontend-customer-menu`
- `feature/backend-order-api`
- `feature/intelligence-order-evaluation`
- `feature/infra-local-docker`

Do not create permanent `frontend`, `backend`, `intelligence`, or `infra` branches. Those are code ownership/workstream boundaries represented by directories.

## Pull requests

1. Branch from the latest `main`.
2. Keep a change focused and small enough to review.
3. Include or update tests and documentation where relevant.
4. Explain business impact, design decisions, validation performed, and known limitations.
5. Merge only after review and required checks pass.

## Engineering safeguards

- Do not commit secrets, credentials, private customer data, or production data.
- Do not add paid services, deploy infrastructure, or incur costs without explicit authorization.
- Do not treat a scaffold or learning exercise as production-ready.
- Preserve business rules and approved architecture decisions; record material changes in `docs/decisions/`.