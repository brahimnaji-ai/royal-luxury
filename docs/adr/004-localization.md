# ADR 004 — Internationalization

Status: Accepted

## Context

V1 serves French, English and Arabic speakers.

## Decision

Use translation keys with react-i18next, Intl formatting and RTL layout support. Store amounts in MAD and timestamps in UTC.

## Consequences

Test translated errors, plural forms, layout direction and date formatting. Billing periods require an explicit business timezone.
