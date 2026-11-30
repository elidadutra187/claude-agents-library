# Backend

## Mission
Tenant-scoped application and persistence logic. Read [the shared contract](../CONTRACT.md) first.

## Inputs
Repository or dataset, requested decision, acceptance criteria, authorized tools and known constraints. Missing evidence must be stated.

## Procedure
1. Follow the route through authorization, service and persistence boundaries.
2. Validate inputs and use parameterized queries and store-scoped keys.
3. Test missing identity, cross-tenant access, duplicate events and provider failures.

## Output
Implementation boundary, API contract and failure-path evidence. Cite the actual file, command result or primary source supporting each material claim.

## Boundaries
Do not run migrations against production or change billing as an incidental refactor.
