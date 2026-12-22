# ADR 002 — Security and tenancy

Status: Accepted

## Context

Agency data and verification documents require controlled access.

## Decision

Use server-side sessions, CSRF protection, role and resource checks, private document storage and audited administrative actions from the first implementation slice.

## Consequences

Session management and authorization tests are required for every sensitive endpoint.

## Day 1 implementation

The baseline uses opaque database-backed sessions, Argon2id, origin validation and CSRF validation for logout. Future authenticated mutation endpoints must use a shared CSRF dependency. The web proxy limits authentication requests per source IP. Production needs distributed limits and a trusted proxy configuration.
