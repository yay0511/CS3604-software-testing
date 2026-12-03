# White-box 04 — booking coerces an unsupported ticket type

## Test method and design basis

This is a white-box booking validation test. `REQ-8.2.3.1` exposes ticket type choices Adult and Child for a selected passenger. The test sends a valid available booking with `ticket_type=Infant`.

The relevant implementation is `_create_order` in `applications/12306/backend/app.py`. It silently changes every value outside Adult and Child to Adult instead of rejecting it.

## Requirement reference

- `REQ-8.2.3.1`
- `REQ-8.3.3.1`

## Difference from existing tests

The baseline booking tests cover passenger selection, ticket class availability, confirmation, editing, payment, and cancellation. This test adds an unsupported ticket-type value at order creation.

## Preconditions and reproduction steps

Python 3.8+ with SQLite is required and no third-party package is needed. The script creates a fresh in-memory database, signs in as the seeded `booking_submit_user`, uses its holder passenger, and submits an available G1001 booking with `ticket_type=Infant`.

1. Open a shell in `applications/12306/test/team-04/`.
2. Run `python3 run_fault_tests.py`.
3. Inspect the `white-box-04` JSON line in `evidence.log`.

## Expected behavior

Only Adult and Child are valid ticket types. An unsupported value should keep the booking open with a validation error and create no order.

## Actual behavior

The application submits the order successfully and stores the ticket type as Adult.

## Evidence

`evidence.log` contains the reproduced result. The automation is [run_fault_tests.py](run_fault_tests.py).
