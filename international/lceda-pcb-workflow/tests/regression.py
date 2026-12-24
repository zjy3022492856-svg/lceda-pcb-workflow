"""Run from the package root. Standard library only."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path


def run(path, expected, label, fragment):
    p = subprocess.run([sys.executable, "scripts/check_record.py", str(path)],
                       capture_output=True, text=True)
    print(label, "exit", p.returncode, p.stdout.strip(), p.stderr.strip())
    if p.returncode != expected or fragment not in (p.stderr if expected else p.stdout):
        raise SystemExit("unexpected result for " + label)


for name, code, message in [
    ("normal", 0, "HOLD | readability=PASS outline=PASS drc=PASS"),
    ("abnormal", 0, "HOLD | readability=FAIL outline=FAIL drc=PASS"),
    ("missing", 0, "HOLD | readability=UNVERIFIED outline=UNVERIFIED drc=NOT RUN"),
    ("invalid-pass", 1, "outline: basis required"),
]:
    run("examples/" + name + ".json", code, name, message)

original = Path("examples/normal.json").read_text(encoding="utf-8")
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "case.json"
    for name, field, value, message in [
        ("release", "gate", "RELEASE", "HOLD only"),
        ("stale", "checks.outline.evidence.revision", "mock-B", "stale"),
        ("drc-as-outline", "checks.outline.evidence.kind", "rule-log", "wrong evidence"),
        ("blank", "checks.readability.evidence.locator", " ", "missing evidence"),
        ("missing-proof", "checks.drc.evidence", None, "drc evidence"),
        ("false-run", "checks.drc.status", "NOT RUN", "use null"),
        ("bad-status", "checks.drc.status", "OK", "invalid status"),
        ("missing-checks", "checks", {}, "expected readability"),
    ]:
        data = json.loads(original)
        target = data
        *parts, key = field.split(".")
        for part in parts:
            target = target[part]
        target[key] = value
        path.write_text(json.dumps(data), encoding="utf-8")
        run(path, 1, name, message)
    for text, message in [("{", "INVALID"), ('{"gate":1,"gate":2}', "duplicate field")]:
        path.write_text(text, encoding="utf-8")
        run(path, 1, message, message)
print("14 cases matched")
