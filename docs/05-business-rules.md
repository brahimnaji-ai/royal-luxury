# Business rules

## Approval

An administrator approves agency documentation and each vehicle listing. Material edits to approved vehicle details require re-review. Suspend public visibility when approval is revoked.

## Negotiation

The customer selects dates, rental mode and a vehicle, then submits a proposed total in MAD. The agency can accept, reject or counter. The customer accepts a specific unexpired offer. The agency confirms only after checking availability. Record the agreed total, rental mode, cancellation terms and commission rate as immutable snapshots.

## Cancellation

Show agency cancellation terms before offer acceptance. Record the actor, time and reason. Any fee is handled by the agency outside the platform in V1. Disputed fees require review and are never automatically collected.

## Completion and billing

The agency reports completion and the customer confirms. Send a reminder after 24 hours and queue admin review after 48 hours from the agency report. An admin may resolve with recorded evidence and reason. Do not bill disputed or pending bookings. Calculate commission from the agreed rental total, excluding refundable deposits. Use decimal arithmetic with a documented rounding rule. Issue at most one invoice line per booking. Corrections use explicit credit adjustments.

## Manual reconciliation

Monthly invoices list verified bookings and amounts. The agency may dispute a line before payment. Record external payment references and status without storing banking credentials. Off-platform rentals and underreporting remain commercial risks.

## Access and lifecycle details

Agency staff may offer only on requests for their own agency's vehicle. Customer acceptance must reference the latest active offer. A booking cannot be confirmed for an expired offer or an unapproved vehicle. Cancelled bookings release their reserved interval. Agency availability checks must include maintenance blocks and any required turnaround time.

Agency onboarding requires administrator verification and a controlled membership invitation process. Define invitation expiry and authorization in the implementation contract. Public registration cannot grant agency or administrator privileges.
