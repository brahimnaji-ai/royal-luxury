# Scope

## V1

- Fès listings from agencies approved by an administrator. Each vehicle requires separate approval.
- Customer and agency accounts, administrator review and role-based access.
- Self-drive and chauffeur options where an agency explicitly offers them.
- Listing photos, daily starting price, mileage, deposit, insurance terms, pickup and delivery options. Display ratings only after genuine eligible reviews exist, so ratings are deferred.
- Search with filters and optional Gemini-assisted natural-language parsing.
- Request dates and mode, propose a price, agency accepts or counters, customer accepts final offer, agency confirms after availability check.
- Agency-defined cancellation terms shown before acceptance and snapshotted at confirmation.
- Completion confirmed by both parties. Reminder at 24 hours after agency completion report and administrator review queue at 48 hours. No automatic completion.
- Monthly commission statements/invoices for verified completions, recorded as paid externally.
- French, English, Arabic, RTL, localized dates and MAD display.
- Docker Compose development and deployment configuration, GHCR images, CI, tests and operational documentation.

## Later versions

Private owners, integrated payments and deposits, automated commission collection, live chat, conversational concierge, dynamic pricing, native mobile apps, additional cities and advanced identity verification.

## Boundaries

No custody of funds, driving license storage or automated legal verification in V1. Agencies remain responsible for verifying driver eligibility, vehicle documentation, insurance and handover. A booking is conditional on the disclosed rental terms and agency verification at pickup.

## Delivery target

One week is a target for a narrow pilot, conditional on available hours and provider access. Production launch requires security review, operational testing and validation of legal and insurance obligations.
