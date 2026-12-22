# Security design

## Identity

Use a maintained password hashing library with Argon2id. Use opaque server-side sessions with Secure, HttpOnly and SameSite cookies. Rotate sessions after login, expire and revoke them on logout. Protect state-changing requests with CSRF tokens and origin checks. Rate-limit login and search. Provision administrators through a controlled process and require MFA for production administrators.

## Authorization

Enforce permissions in the API on every resource. An agency can manage only its own vehicles, offers and bookings. A customer can read only their own private requests and bookings. Public search exposes approved listings only. Test cross-tenant access and role escalation. Do not trust role fields sent by clients.

## Files

Limit file size and type, inspect content, scan uploads and store privately under generated keys. Use short-lived signed access for authorized reviewers. Never expose verification files publicly. Define retention and deletion policies before collecting documents.

## AI

Send only the search text required for parsing. Avoid personal data and secrets. Treat model responses as untrusted data, validate against a strict allowlist and never execute model-generated queries. Limit tokens and costs. Offer a non-AI fallback.

## Operations

Keep secrets outside Git and container images. Use least-privilege database accounts, TLS, dependency scanning and regular updates. Redact session tokens and personal data from logs. Audit approvals, booking transitions, disputes and invoice changes. Verify applicable Moroccan privacy, rental and insurance obligations with qualified advisers before onboarding real users.

## Release gates

Test authorization, CSRF, rate limits, malicious files, dependency vulnerabilities and backup restoration. Resolve critical findings before public deployment.
