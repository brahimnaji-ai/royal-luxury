# Architecture

## Components

- Browser → reverse proxy → React frontend and FastAPI API over HTTPS.
- FastAPI modules for identity, agencies, inventory, negotiations, bookings, billing, search and administration.
- PostgreSQL stores transactional state, audit events and a durable notification outbox.
- Private object storage holds listing images and verification files. Keep verification documents separate from public images.
- A worker handles notifications, reminders and invoice generation from durable jobs.
- Gemini parses search text into a constrained filter schema. The database remains the source of listing truth.

## Boundaries

Start with a modular Python backend and a separate worker process. Each module owns its use cases and data access. Cross-module changes use explicit service interfaces and transactions. Extract a service only when independent scaling or ownership warrants it.

## Data model

| Entity | Key fields |
|---|---|
| users | id, email_normalized, password_hash, status, locale |
| agencies | id, name, approval_status, reviewed_by |
| agency_memberships | agency_id, user_id, role |
| vehicles | id, agency_id, specs, approval_status, listing_version |
| rental_requests | id, customer_id, vehicle_id, start_at, end_at, mode, status |
| offers | id, request_id, author_id, amount_mad, expires_at, status |
| bookings | id, request_id, accepted_offer_id, status, terms_snapshot, commission_rate |
| completion_confirmations | booking_id, party, actor_id, confirmed_at |
| disputes | id, booking_id, status, resolution |
| invoices / invoice_lines | agency_id, period, status / booking_id, commission_amount |
| audit_events / outbox | actor, action, resource / event, attempts, next_attempt_at |

Use UUIDs, foreign keys, UTC timestamps and decimal monetary amounts. Store currency explicitly. Enforce unique invoice-line booking IDs to prevent double billing.

## Concurrency and state

A request moves through submitted, negotiating, accepted, confirmed or terminal rejected/cancelled/expired states. An accepted offer is immutable. Confirmation locks the vehicle record, checks overlapping confirmed bookings for the requested time interval, and creates the booking in one transaction. All confirmation paths must use the same lock. Define intervals as [start, end), with turnaround buffers configured where required.

A booking moves through confirmed, in_progress, completion_pending and completed or disputed/cancelled as applicable. Both confirmations or an audited admin resolution are required for completion. Repeated events are idempotent.

## Search

Validate Gemini output against a strict schema. Only allow known filters. Apply approved-listing and access constraints server-side. Treat model output as untrusted, set timeouts and rate limits, and provide manual search when the provider fails. Search results do not guarantee availability until confirmation.

## Deployment

Run frontend, API, worker, PostgreSQL and private object storage in Compose for the pilot. Use a TLS reverse proxy on the VPS. Scale stateless API instances and workers independently after measuring load. Back up database and object storage and test restoration.
