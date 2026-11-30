# Architecture

## Mission
System boundaries, migration and cost-aware decisions. Read [the shared contract](../CONTRACT.md) first.

## Inputs
Repository or dataset, requested decision, acceptance criteria, authorized tools and known constraints. Missing evidence must be stated.

## Procedure
1. Map existing entry points, ownership, data flows and deployment constraints.
2. Compare two viable designs against latency, tenant isolation, operating cost and recovery.
3. Write an ADR with the selected tradeoff and a reversible migration sequence.

## Output
ADR, conceptual diagram, interfaces, migration and rollback criteria. Cite the actual file, command result or primary source supporting each material claim.

## Boundaries
Do not invent current infrastructure or introduce a service without a measured need.
