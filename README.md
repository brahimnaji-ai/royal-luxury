# Royal Luxury

A luxury car rental marketplace for Fès, connecting approved rental agencies with customers. This Day 1 baseline contains identity foundations and a multilingual interface. The marketplace workflow is still planned.

## Start locally with Docker

Requirements are Git and Docker with Compose v2.

```bash
cp .env.example .env
docker compose up --build
```

On PowerShell use `Copy-Item .env.example .env`. Open http://localhost:8080. Register a customer account and sign in. The migration runs before the API starts.

The example credentials are for local development only. If you change the database password, update both `POSTGRES_PASSWORD` and `DATABASE_URL`. Use URL-encoded credentials in the URL. The database volume retains its original password after initialization.

```bash
docker compose logs -f api migrate web
docker compose down
```

To remove all local database data, use `docker compose down -v`. This permanently deletes the local volume.

## Development checks

Backend requires Python 3.12 and uv 0.13.15.

```bash
cd backend
uv sync --locked
uv run ruff check app alembic tests
uv run ruff format --check app alembic tests
uv run pytest -q
```

Frontend requires Node 24.

```bash
cd frontend
npm ci
npm run build
npm test
```

For a hot-reload workflow, run PostgreSQL with `docker compose up db` and configure a host-accessible database separately. The default Compose database is private to the container network. The containerized workflow above is the supported starting point.

## Repository map

- `backend/` FastAPI, SQLAlchemy, Alembic and identity tests.
- `frontend/` React, TypeScript, shadcn-style components, Tailwind and FR/EN/AR localization.
- `infra/nginx/` Web server and same-origin API proxy.
- `docs/` Product scope, architecture, API, security, ADRs and roadmap.
- `.github/workflows/` CI and GHCR publication.

## CI and images

Pull requests run checks and build images. After successful CI on a push to main, the publication workflow pushes SHA-tagged images to GHCR under the repository owner's namespace. Enable GitHub Actions and allow package writes. No registry password is needed for publication with the repository token.

## Readiness

This is a development baseline. Before public deployment, implement the remaining marketplace modules, privileged roles and MFA, durable rate limiting, audit logging, private document storage and operational controls. Configure HTTPS, secure cookies, production secrets and tested backups. The local Compose file is not a production deployment manifest.

See [V1 scope](docs/02-scope.md), [security](docs/04-security.md) and [roadmap](docs/07-roadmap.md).
