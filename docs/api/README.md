# API design

Base path is /api/v1. Use plural resource nouns, HTTP methods and explicit resource ownership checks. Publish OpenAPI from FastAPI and review changes in CI.

## Proposed endpoints

| Method | Path | Purpose |
|---|---|---|
| POST | /api/v1/users | Register a customer account |
| POST | /api/v1/sessions | Sign in |
| POST | /api/v1/sessions/verification | Verify a second factor when required |
| DELETE | /api/v1/sessions/current | Sign out |
| GET | /api/v1/users/me | Current profile |
| POST | /api/v1/agencies | Submit agency application |
| PATCH | /api/v1/agencies/{id}/review | Admin review decision |
| POST | /api/v1/vehicles | Create agency listing |
| GET | /api/v1/vehicles | Search approved listings |
| PATCH | /api/v1/vehicles/{id} | Edit owned listing |
| PATCH | /api/v1/vehicles/{id}/review | Admin review decision |
| POST | /api/v1/searches | Parse natural-language search |
| POST | /api/v1/rental-requests | Submit request |
| GET | /api/v1/rental-requests | List authorized requests |
| GET | /api/v1/rental-requests/{id} | Read authorized request |
| POST | /api/v1/rental-requests/{id}/offers | Submit offer |
| POST | /api/v1/offers/{id}/acceptances | Accept a specific offer |
| POST | /api/v1/bookings | Agency confirms accepted offer |
| GET | /api/v1/bookings | List authorized bookings |
| GET | /api/v1/bookings/{id} | Read booking |
| POST | /api/v1/bookings/{id}/completion-reports | Agency reports completion |
| POST | /api/v1/disputes/{id}/resolutions | Admin records a dispute resolution |
| POST | /api/v1/bookings/{id}/cancellations | Cancel under applicable policy |
| POST | /api/v1/bookings/{id}/completion-confirmations | Record party confirmation |
| POST | /api/v1/bookings/{id}/disputes | Open dispute |
| GET | /api/v1/invoices | Authorized invoice list |
| POST | /api/v1/invoices | Admin issues monthly invoice |
| POST | /api/v1/invoices/{id}/payment-records | Admin records external payment |

## Contract conventions

Return 201 for created resources, 204 for successful empty responses, 400 for malformed requests, 401 for unauthenticated access, 403 for forbidden actions, 404 for inaccessible resources where appropriate, 409 for state conflicts and 422 for validation errors. Use application/problem+json for errors with a request ID and stable code.

Paginate lists with cursor and bounded limit. Filter by explicit allowlisted fields. Require idempotency keys for booking and invoice creation, scoped to actor and payload. Reject reuse with a different payload. Use version checks for concurrent edits.

## Example search

GET /api/v1/vehicles?city=Fes&mode=chauffeur&max_daily_price=2500&limit=20

## Example request body

```json
{"vehicle_id":"00000000-0000-4000-8000-000000000001","start_at":"2027-01-10T09:00:00+01:00","end_at":"2027-01-13T09:00:00+01:00","mode":"chauffeur","proposed_total_mad":"7500.00"}
```

Represent monetary values as decimal strings. Validate date order and normalize timestamps to UTC. Use a documented business timezone for display and billing periods.
