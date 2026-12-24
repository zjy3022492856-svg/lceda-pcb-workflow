"""Exercise the read-only drill checker with synthetic LCEDA exports."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_drill_overlap.py"
PTH = "Drill_PTH_Through.DRL"
VIA = "Drill_PTH_Through_Via.DRL"
NPTH = "Drill_NPTH_Through.DRL"
A, B, C = "X1.0Y-2.0", "X3.0Y4.0", "X5.0Y6.0"
SLOT = "X7.0Y8.0G85X7.0Y9.0"


def drill(*hits, layer="PTH_Through", diameter="0.200000", tool="T01"):
    plating = "NON_PLATED" if layer == "NPTH_Through" else "PLATED"
    return "\n".join([
        f";TYPE={plating}", f";Layer: {layer}", "M48", "METRIC,LZ,0000.000000",
        f"{tool}C{diameter}", "%", "G05", "G90", tool, *hits, "M30",
    ])


class DrillOverlapTest(unittest.TestCase):
    def check(self, expected, files):
        self.assertTrue(SCRIPT.is_file(), SCRIPT)
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "test.zip"
            with ZipFile(archive, "w") as z:
                for name, data in files.items():
                    z.writestr(name, data)
            before = archive.read_bytes()
            result = subprocess.run(
                [sys.executable, "-B", str(SCRIPT), str(archive)],
                cwd=folder, capture_output=True, timeout=15,
            )
            self.assertEqual(before, archive.read_bytes())
            self.assertNotIn(b"Traceback (most recent call last)", result.stderr)
            self.assertEqual(expected, result.returncode, (result.stdout, result.stderr))
            return result.stdout

    def test_distinct_holes_and_slots(self):
        self.check(0, {PTH: drill(A, SLOT), VIA: drill(B, layer="PTH_Through_Via"),
                       NPTH: drill(C, layer="NPTH_Through")})

    def test_mixed_drill_and_via_subset(self):
        mixed = drill(A, B, "T02", SLOT).replace("%", "T02C0.500000\n%")
        self.check(0, {PTH: mixed})
        self.check(1, {PTH: mixed, VIA: drill(A, B, layer="PTH_Through_Via")})

    def test_via_file_duplicates(self):
        for hits in [(A, B), (B,), (B, C)]:
            with self.subTest(hits=hits):
                self.check(1, {PTH: drill(A, B), VIA: drill(*hits, layer="PTH_Through_Via")})

    def test_duplicate_in_one_file(self):
        self.check(1, {PTH: drill(A, "X1.0000Y-2.000")})
        self.check(1, {PTH: drill(SLOT, "X7.0Y9.0G85X7.0Y8.0")})
        self.check(1, {"\U0001f527/" + PTH: drill(A, A)})

    def test_tool_numbers_are_local_and_conflicts_need_review(self):
        for diameter in ("0.200000", "0.500000"):
            with self.subTest(diameter=diameter):
                self.check(1, {PTH: drill(A), VIA: drill(A, layer="PTH_Through_Via",
                                                        diameter=diameter, tool="T02")})
        self.check(1, {PTH: drill(A), NPTH: drill(A, layer="NPTH_Through")})

    def test_duplicate_and_conflict_counts_ignore_order(self):
        small = drill(A)
        large = drill(A, diameter="0.300000")
        reports = []
        for hits in [(small, large, large), (large, small, large), (large, large, small)]:
            output = self.check(1, {f"{i}.DRL": data for i, data in enumerate(hits)})
            reports.append(output.splitlines()[-2])
        self.assertEqual(len(set(reports)), 1, reports)

    def test_unverifiable_data(self):
        self.check(2, {"outline.GKO": "M02*"})
        for data in ("", drill(), drill("X100Y200"), drill("T99", A),
                     drill(A + "G85" + A), drill(A, layer="PTH_Blind"),
                     drill(A).replace("G90", "G91"),
                     drill(A).replace("METRIC", "INCH"), drill(A).replace("M30", "")):
            with self.subTest(data=data):
                self.check(2, {PTH: data, VIA: drill(B, layer="PTH_Through_Via")})


if __name__ == "__main__":
    unittest.main()
