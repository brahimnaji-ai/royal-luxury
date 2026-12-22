# ADR 005 — Container delivery

Status: Accepted

## Context

The project needs reproducible development and a small pilot deployment.

## Decision

Build frontend and backend images in GitHub Actions, publish to GHCR with immutable tags and deploy via Docker Compose on a TLS-enabled VPS. Use the same backend image for worker execution with a different command.

## Consequences

A single VPS has availability limits. Protect registry and deployment credentials and test backups and rollback.
