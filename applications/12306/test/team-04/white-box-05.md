# White-box 05 — a paid order accepts a second payment

## Test method and design basis

This is a white-box state-transition test. `REQ-8.5` says payment changes an unpaid order to Paid and the paid state persists. The test creates an unpaid G1001 order, pays it once, then invokes payment again for the same order.

The relevant implementation is `_pay` in `applications/12306/backend/app.py`. It returns payment success whenever the current status is unpaid or paid. The paid branch does not reject a second payment.

## Requirement reference

- `REQ-8.5`
- `REQ-8.4`

## Difference from existing tests

The baseline payment tests cover the first payment and persistence of the upcoming order. This test exercises the already-paid state transition.

## Preconditions and reproduction steps

Python 3.8+ with SQLite is required and no third-party package is needed. The script creates a fresh in-memory database, signs in as the seeded `booking_paid_user`, creates and pays an available G1001 business-class order, then submits payment for that same order again.

1. Open a shell in `applications/12306/test/team-04/`.
2. Run `python3 run_fault_tests.py`.
3. Inspect the `white-box-05` JSON line in `evidence.log`.

## Expected behavior

After the first payment the order is Paid. A second payment action should be unavailable or rejected because the order no longer awaits payment.

## Actual behavior

The second invocation returns `Payment successful.` for the already-paid order.

## Evidence

`evidence.log` records both the first and second payment outcomes. The automation is [run_fault_tests.py](run_fault_tests.py).
