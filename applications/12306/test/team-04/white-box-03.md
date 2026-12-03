# White-box 03 — passenger creation accepts an unsupported passenger type

## Test method and design basis

This is a white-box validation test. `REQ-7.2` declares Passenger type choices Adult and Child. The test submits a complete passenger record with `passenger_type=Infant`.

The relevant implementation is `_passenger_add` in `applications/12306/backend/app.py`. It uses the supplied value or Adult and never checks that the value is Adult or Child.

## Requirement reference

- `REQ-7.2`
- `REQ-7.1`

## Difference from existing tests

The baseline passenger tests cover valid creation, missing required values, duplicate passport, invalid email, and invalid mobile. This test covers an unsupported Passenger type value.

## Preconditions and reproduction steps

Python 3.8+ with SQLite is required and no third-party package is needed. The script creates a fresh in-memory database, signs in as the seeded `passenger_manager_user`, and submits a complete passenger record with `passenger_type=Infant`.

1. Open a shell in `applications/12306/test/team-04/`.
2. Run `python3 run_fault_tests.py`.
3. Inspect the `white-box-03` JSON line in `evidence.log`.

## Expected behavior

The Passenger type combobox offers Adult and Child. An unsupported value must be rejected and no passenger should be added.

## Actual behavior

The application returns `Passenger added successfully.` and creates the passenger with `Infant`.

## Evidence

`evidence.log` contains the reproduced result. The automation is [run_fault_tests.py](run_fault_tests.py).
