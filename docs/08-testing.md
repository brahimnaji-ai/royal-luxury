# Test strategy

## Unit tests

Cover offer expiry, decimal commission rounding, cancellation rules, state transitions, localization keys and AI output validation.

## Integration tests

Use PostgreSQL for migrations, tenant isolation, session revocation, CSRF, concurrency on overlapping bookings, idempotent invoices and outbox retries. Mock Gemini at the provider boundary and test timeouts.

## Browser tests

Use Playwright for agency approval, listing approval, negotiation, booking, both completion confirmations, invoice creation and language switching including Arabic RTL.

## Release evidence

Record CI results, dependency and image scan results, a fresh deployment rehearsal and a backup restoration test. Add a regression test for each security defect.
