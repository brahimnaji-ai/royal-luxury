# Deployment and operations

## Planned environments

Local development uses Docker Compose with sample data. Staging uses isolated credentials and a test Gemini key. Production uses a VPS with TLS, private networking and persistent storage. A hosting provider and domain remain to be selected.

## Build and release

1. Pull requests run formatting, lint, type checks, unit and integration tests, frontend tests and security scanning.
2. On an approved main merge, build frontend, API and worker images and publish immutable commit-SHA tags to GHCR.
3. Deploy pinned image digests through a protected environment with restricted credentials.
4. Back up, run Alembic migrations as a controlled job, deploy, and check readiness and smoke tests.
5. Roll back application images if needed. Database rollback requires an explicitly tested recovery plan.

## Configuration

Provide a documented environment template during implementation. Required settings include database URL, session secret, object-storage credentials, public origin and Gemini API key. Use separate secrets per environment. Never commit real values.

## Monitoring

Expose liveness and readiness endpoints. Track request latency, error rate, worker backlog, AI latency and cost, and failed jobs. Use correlation IDs and structured logs with redaction.

## Backups

Schedule encrypted database and object-storage backups to an independent location. Define retention and recovery objectives with the operator. Perform and record restoration drills before launch.

## Pilot readiness

Verify HTTPS, restricted admin access, image scanning, migrations, backup restoration, alert delivery, resource limits and a rollback drill. Docker Compose on one VPS is a single failure domain.
