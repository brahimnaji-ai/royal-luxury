# ADR 003 — Constrained AI search

Status: Accepted

## Context

Customers may describe a vehicle in natural language.

## Decision

Use Gemini to produce validated filters and query listings through application code. Provide standard filters if the provider is unavailable.

## Consequences

AI cost and latency must be monitored. Model output cannot authorize access or create bookings.
