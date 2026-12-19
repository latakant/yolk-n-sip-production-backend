# Engineering Workflow

## Delivery loop

Business discovery → requirements → architecture → design → implementation → verification → deployment → operational feedback.

## Working rules

1. Start from a validated business problem and a bounded requirement.
2. Identify affected modules and contracts before coding.
3. Record material architecture decisions.
4. Implement in a focused feature branch.
5. Add tests at the appropriate unit, integration, and end-to-end levels.
6. Open a pull request against `main`.
7. Review correctness, security, data integrity, observability, and documentation.
8. Merge only after required checks and review pass.

## Governance

The Yolk'n Sip Alignment Graph is the intended traceability method for linking business intent, requirements, decisions, designs, implementation, verification, and evidence. Its governance specification and taxonomies remain subject to their own approval process.

## Implementation gate

Repository setup is not authorization to implement or deploy the full product. Before production implementation, confirm approved requirements, system boundaries, data/security design, MVP scope, acceptance tests, operational ownership, and explicit implementation authorization.