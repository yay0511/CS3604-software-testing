# White-box 02 — registration accepts an unsupported nationality

## Test method and design basis

This is a white-box input-validation test. The registration requirement defines Nationality as a combobox whose valid selection in the scenario is China. The test sends an otherwise valid registration payload with `nationality=Narnia`.

The relevant implementation is `_register` in `applications/12306/backend/app.py`. It stores `data.get("nationality")` without validating it against the nationality choices.

## Requirement reference

- `REQ-2.1.3`
- `REQ-2.1.2`

## Difference from existing tests

The baseline tests cover missing, duplicate, password, email, and agreement cases. This test exercises an unsupported value in the Nationality choice domain.

## Preconditions and reproduction steps

Python 3.8+ with SQLite is required and no third-party package is needed. The script creates a fresh in-memory database and supplies valid registration data except for `nationality=Narnia`.

1. Open a shell in `applications/12306/test/team-04/`.
2. Run `python3 run_fault_tests.py`.
3. Inspect the `white-box-02` JSON line in `evidence.log`.

## Expected behavior

The registration control is a finite nationality selection and the valid scenario selects China. `REQ-2.1.3` requires invalid registration information to be rejected without creating an account.

## Actual behavior

The application returns `Registration successful.` and persists `nationality=Narnia`.

## Evidence

`evidence.log` contains the reproduced result. The automation is [run_fault_tests.py](run_fault_tests.py).
