"""Run Team 04's six white-box fault-revealing checks.

The checks call the application's public backend dispatch entry with an
in-memory SQLite database. No application source or baseline test is changed.
"""

from __future__ import annotations

import importlib.util
import json
import sqlite3
from pathlib import Path


APP_PATH = Path(__file__).resolve().parents[2] / "backend" / "app.py"
SPEC = importlib.util.spec_from_file_location("app12306", APP_PATH)
APP = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(APP)


def database():
    db = sqlite3.connect(":memory:")
    db.row_factory = sqlite3.Row
    db.execute("CREATE TABLE kv(key TEXT PRIMARY KEY,value TEXT NOT NULL)")
    return db


def register_payload(**overrides):
    payload = {
        "nationality": "China",
        "name": "Team04 Traveler",
        "passport": "P20260401",
        "passport_expiry": "2028-12-31",
        "dob": "1999-02-20",
        "gender": "Male",
        "username": "team04_register",
        "password": "Password123!",
        "confirm": "Password123!",
        "email": "team04@example.com",
        "agree": True,
    }
    payload.update(overrides)
    return payload


def login(db, username):
    result = APP.dispatch(
        "login", {"identifier": username, "password": "Password123!"}, "team04", db
    )
    db.commit()
    user = dict(result["user"])
    user["id"] = db.execute("SELECT id FROM accounts WHERE username=?", (username,)).fetchone()["id"]
    return user


def passenger_id(db, user_id):
    row = db.execute(
        "SELECT id FROM passengers WHERE user_id=? ORDER BY holder DESC, id LIMIT 1",
        (user_id,),
    ).fetchone()
    return row["id"]


def check_register_invalid_gender():
    db = database()
    try:
        result = APP.dispatch("register", register_payload(gender="Other"), "s1", db)
        return {"expected": "rejection", "actual": result, "fault": "accepted gender Other"}
    except ValueError as error:
        return {"expected": "rejection", "actual": str(error), "fault": None}


def check_register_invalid_nationality():
    db = database()
    try:
        result = APP.dispatch(
            "register", register_payload(nationality="Narnia", username="team04_nationality"), "s1", db
        )
        return {"expected": "rejection", "actual": result, "fault": "accepted nationality Narnia"}
    except ValueError as error:
        return {"expected": "rejection", "actual": str(error), "fault": None}


def check_passenger_invalid_type():
    db = database()
    user = login(db, "passenger_manager_user")
    payload = {
        "nationality": "China",
        "name": "Team04 Invalid Type",
        "passport": "P20260402",
        "passport_expiry": "2028-12-31",
        "dob": "1999-02-20",
        "gender": "Male",
        "email": "invalid.type@example.com",
        "mobile": "13800000402",
        "passenger_type": "Infant",
    }
    try:
        result = APP.dispatch("passenger_add", payload, "team04", db)
        return {"expected": "rejection", "actual": result, "fault": "accepted passenger type Infant"}
    except ValueError as error:
        return {"expected": "rejection", "actual": str(error), "fault": None}


def check_order_invalid_ticket_type():
    db = database()
    user = login(db, "booking_submit_user")
    pid = passenger_id(db, user["id"])
    payload = {
        "train": "G1001",
        "date": "2026-07-21",
        "from": "Shanghai",
        "to": "Beijing",
        "passengers": [{"passenger_id": pid, "ticket_class": "business", "ticket_type": "Infant"}],
    }
    result = APP.dispatch("create_order", payload, "team04", db)
    db.commit()
    actual_type = result["order"]["passengers"][0]["ticket_type"]
    return {
        "expected": "rejection",
        "actual": {"message": result["message"], "ticket_type": actual_type},
        "fault": "coerced unsupported ticket type Infant to Adult" if actual_type == "Adult" else None,
    }


def check_pay_already_paid():
    db = database()
    user = login(db, "booking_paid_user")
    pid = passenger_id(db, user["id"])
    created = APP.dispatch(
        "create_order",
        {
            "train": "G1001",
            "date": "2026-07-21",
            "from": "Shanghai",
            "to": "Beijing",
            "passengers": [{"passenger_id": pid, "ticket_class": "business", "ticket_type": "Adult"}],
        },
        "team04",
        db,
    )
    db.commit()
    order_id = created["order"]["id"]
    first = APP.dispatch("pay_order", {"id": order_id}, "team04", db)
    db.commit()
    try:
        second = APP.dispatch("pay_order", {"id": order_id}, "team04", db)
        return {
            "expected": "rejection or no second payment",
            "actual": second,
            "fault": "paid order accepted a second payment",
            "first_payment": first["message"],
        }
    except ValueError as error:
        return {"expected": "rejection or no second payment", "actual": str(error), "fault": None}


def check_cancel_already_cancelled():
    db = database()
    user = login(db, "booking_cancel_user")
    pid = passenger_id(db, user["id"])
    created = APP.dispatch(
        "create_order",
        {
            "train": "G1001",
            "date": "2026-07-21",
            "from": "Shanghai",
            "to": "Beijing",
            "passengers": [{"passenger_id": pid, "ticket_class": "business", "ticket_type": "Adult"}],
        },
        "team04",
        db,
    )
    db.commit()
    order_id = created["order"]["id"]
    first = APP.dispatch("cancel_order", {"id": order_id}, "team04", db)
    db.commit()
    try:
        second = APP.dispatch("cancel_order", {"id": order_id}, "team04", db)
        return {
            "expected": "rejection or no second cancellation",
            "actual": second,
            "fault": "cancelled order accepted a second cancellation",
            "first_cancellation": first["message"],
        }
    except ValueError as error:
        return {"expected": "rejection or no second cancellation", "actual": str(error), "fault": None}


def main():
    checks = [
        ("white-box-01", check_register_invalid_gender),
        ("white-box-02", check_register_invalid_nationality),
        ("white-box-03", check_passenger_invalid_type),
        ("white-box-04", check_order_invalid_ticket_type),
        ("white-box-05", check_pay_already_paid),
        ("white-box-06", check_cancel_already_cancelled),
    ]
    results = []
    for name, check in checks:
        result = check()
        result["id"] = name
        results.append(result)
        print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    faults = [result for result in results if result["fault"]]
    print(json.dumps({"faults_reproduced": len(faults), "total_checks": len(results)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
