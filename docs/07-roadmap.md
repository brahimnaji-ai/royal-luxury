# Seven-day implementation roadmap

| Day | Deliverable | Verification |
|---|---|---|
| 1 | Repository, Compose, database, security foundations, CI skeleton | Services start, secrets excluded, health checks pass |
| 2 | Sessions, roles, agency approval, tenant authorization | Auth and cross-tenant tests pass |
| 3 | Vehicle listings, admin approval, search filters, storage | Unapproved vehicles remain private |
| 4 | Offers, negotiation, booking confirmation, overlap protection | Concurrent confirmation test passes |
| 5 | React shadcn/ui screens, FR/EN/AR, RTL | Customer and agency flows work in browser |
| 6 | Gemini search, fallback, completion and billing jobs | Structured parsing, timeout and idempotency tests pass |
| 7 | End-to-end tests, GHCR publishing, deployment rehearsal, documentation | Fresh clone and pilot smoke test pass |

## Prioritization

The schedule is aggressive for one developer. If time runs short, keep the approved security and booking controls. Defer polished analytics and optional AI enhancements, and use a controlled pilot until release gates pass.

## Suggested work items

Create one issue per deliverable with acceptance criteria, add pull requests for each vertical slice, and link decisions to the relevant ADR.
