# White-box 01 — registration accepts an unsupported gender

## Test method and design basis

This is a white-box input-validation test. The registration requirement exposes a Gender radio group with only Male and Female. The test sends an otherwise valid registration payload with `gender=Other` through the same backend dispatch entry used by the HTTP server.

The relevant implementation is `_register` in `applications/12306/backend/app.py`. Its required-field check only checks that `gender` is non-empty and has no membership check for Male or Female.

## Requirement reference

- `REQ-2.1.3`
- `REQ-2.1.1`

## Difference from existing tests

The baseline registration tests cover missing fields, duplicate identities, mismatched passwords, invalid email, and agreement validation. This test adds an unsupported value for the Gender domain.

## Preconditions and reproduction steps

Python 3.8+ with SQLite is required and no third-party package is needed. The script creates a fresh in-memory database and supplies valid registration data except for `gender=Other`.

1. Open a shell in `applications/12306/test/team-04/`.
2. Run `python3 run_fault_tests.py`.
3. Inspect the `white-box-01` JSON line in `evidence.log`.

## Expected behavior

The registration form only provides Male and Female. `REQ-2.1.3` requires invalid registration information to be rejected while retaining the form and creating no account.

## Actual behavior

The application returns `Registration successful.` and creates the account with `gender=Other`.

## Evidence

`evidence.log` contains the reproduced result. The automation is [run_fault_tests.py](run_fault_tests.py).
