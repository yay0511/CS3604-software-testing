# White-box 06 — a cancelled order accepts a second cancellation

## Test method and design basis

This is a white-box state-transition test. `REQ-8.7` says cancelling an unpaid order changes it to Cancelled, removes payment, and releases the seat. The test creates an unpaid G1001 order, cancels it once, then invokes cancellation again for the same order.

The relevant implementation is `_cancel` in `applications/12306/backend/app.py`. It returns cancellation success for both unpaid and cancelled statuses. The cancelled branch does not reject a second cancellation.

## Requirement reference

- `REQ-8.7`
- `REQ-8.8.1`

## Difference from existing tests

The baseline cancellation tests cover the first cancellation, persistence, and released availability. This test exercises the already-cancelled state transition.

## Preconditions and reproduction steps

Python 3.8+ with SQLite is required and no third-party package is needed. The script creates a fresh in-memory database, signs in as the seeded `booking_cancel_user`, creates and cancels an available G1001 business-class order, then submits cancellation for that same order again.

1. Open a shell in `applications/12306/test/team-04/`.
2. Run `python3 run_fault_tests.py`.
3. Inspect the `white-box-06` JSON line in `evidence.log`.

## Expected behavior

After cancellation the order is Cancelled and has no Pay action. A second cancellation should be unavailable or rejected because the order is no longer unpaid.

## Actual behavior

The second invocation returns `Order cancelled successfully.` for the already-cancelled order.

## Evidence

`evidence.log` records both the first and second cancellation outcomes. The automation is [run_fault_tests.py](run_fault_tests.py).
