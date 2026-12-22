# ADR 001 — Modular backend

Status: Accepted

## Context

One developer needs to deliver a transactional marketplace in a week.

## Decision

Use FastAPI modules with explicit domain boundaries, PostgreSQL and a separate worker process. Consider independent services when operational needs justify them.

## Consequences

Transactions remain straightforward and deployment stays manageable. Module boundaries require tests and disciplined dependencies.
