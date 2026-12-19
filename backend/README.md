# Backend Workstream

## Scope

A Python + FastAPI modular monolith exposing business APIs and coordinating domain workflows.

Initial logical modules may include:
- Products and menu
- Customers
- Orders
- Inventory
- Payments
- Outlet administration

These are logical module boundaries, not a commitment to separate microservices.

## Data and transaction principles

- PostgreSQL is the primary transactional source of truth.
- Order, payment, and inventory operations require explicit transaction and concurrency design.
- Cross-module access must use defined interfaces; avoid hidden cross-module writes.
- Redis and asynchronous workers are optional additions, introduced only for demonstrated needs.

## Status

Architecture and learning scaffold only. No API, schema, authentication, or production runtime has been implemented yet.