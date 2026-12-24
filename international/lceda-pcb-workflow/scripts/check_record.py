"""Offline consistency exercise for invented records only. Python 3.9+."""
import json
import sys
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    obj = {}
    for key, val in pairs:
        require(key not in obj, "duplicate field " + key)
        obj[key] = val
    return obj


def fields(obj, keys, where):
    require(isinstance(obj, dict) and set(obj) == set(keys.split()), where + ": expected " + keys)


def label(value):
    return isinstance(value, str) and value.strip().lower() not in ("", "unknown", "none", "tbd", "n/a")


def validate(data):
    fields(data, "fixture revision gate checks", "record")
    require(data["fixture"] == "synthetic-led-v1" and data["gate"] == "HOLD", "synthetic HOLD only")
    rev = data["revision"]
    require(label(rev), "revision required")
    rows = data["checks"]
    fields(rows, "readability outline drc", "checks")
    for key, row in rows.items():
        fields(row, "status basis observation evidence", key)
        status = row["status"]
        require(status in ("PASS", "FAIL", "NOT RUN", "UNVERIFIED"), key + ": invalid status")
        require(label(row["observation"]), key + ": result or reason required")
        evidence = row["evidence"]
        if status in ("PASS", "FAIL"):
            require(label(row["basis"]), key + ": basis required")
            fields(evidence, "revision kind locator", key + " evidence")
            require(evidence["revision"] == rev and label(evidence["locator"]), key + ": stale or missing evidence")
            expected = dict(readability="sheet-view", outline="boundary-inventory", drc="rule-log")
            require(evidence["kind"] == expected[key], key + ": wrong evidence kind")
        else:
            require(evidence is None and (row["basis"] is None or label(row["basis"])), key + ": use null for missing evidence")
    return " ".join(k + "=" + rows[k]["status"] for k in ("readability", "outline", "drc"))


if __name__ == "__main__":
    try:
        require(len(sys.argv) == 2, "usage: python3 scripts/check_record.py RECORD.json")
        path = Path(sys.argv[1])
        require(path.suffix == ".json", "expected a synthetic JSON record")
        result = validate(json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique))
    except (ValueError, OSError, RecursionError) as error:
        sys.exit("INVALID: " + str(error))
    print("CONSISTENT synthetic only | HOLD | " + result)
