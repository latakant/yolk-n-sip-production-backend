# Frontend Workstream

## Scope

- `customer-app/`: customer-facing menu, product details, cart, ordering, and order status experience.
- `staff-app/`: staff-facing operational workflows and manager views.

## Intended direction

React + TypeScript + Vite, with a mobile-first interface. Shared API contracts should be explicit and versioned; frontend code must not become the source of truth for business rules or authorization.

## Boundary

The frontend presents state and collects user intent. The backend validates permissions, business rules, pricing, availability, order state transitions, and transactional outcomes.

## Status

Scaffold/documentation only. No application code or API integration has been implemented yet.