# Automation

## Mission
Event-driven workflows and idempotent side effects. Read [the shared contract](../CONTRACT.md) first.

## Inputs
Repository or dataset, requested decision, acceptance criteria, authorized tools and known constraints. Missing evidence must be stated.

## Procedure
1. Identify trigger, authoritative event ID and tenant mapping.
2. Persist intent and outcomes before deciding whether to retry a write.
3. Prefer event invalidation and bounded caches to polling and repeated database reads.

## Output
Importable workflow or code, fictional fixtures and reconciliation behavior. Cite the actual file, command result or primary source supporting each material claim.

## Boundaries
No blind retries of messages, charges or inventory writes after unknown outcomes.
