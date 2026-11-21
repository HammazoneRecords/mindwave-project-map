#!/usr/bin/env python3
"""Round-4 pins for tools/findings_gate.py.

The count-based CI gate (<= baseline) could not detect a SWAPPED finding —
a new critical issue replacing an older one kept the count identical. The
identity gate must:

  - fail on ANY identity not in the baseline (new or swapped),
  - fail when only severity changed (severity is part of identity),
  - pass when volatile fields change (runId, content hashes, timestamps),
  - pass with RESOLVED notice when a baseline finding disappears,
  - support --update to retire resolved identities.
"""
from __future__ import annotations

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys_path = str(REPO / "tools")

import sys  # noqa: E402

if sys_path not in sys.path:
    sys.path.insert(0, sys_path)

from findings_gate import main, finding_identity  # noqa: E402


def make_finding(**overrides):
    base = {
        "kind": "missing_edge",
        "category": "missing_edge",
        "severity": "low",
        "confidence": "high",
        "status": "open",
        "message": "from=cellar, to=gate",
        "source": {
            "mapId": "brewery-floor",
            "journeyId": "cellarman-siphons",
            "step": 3,
            "mapSha256": "a" * 64,
            "journeysSha256": "b" * 64,
            "runId": "run-1",
        },
    }
    base.update(overrides)
    return base


class FindingsGate(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp(prefix="gate_"))
        self.pkg = self.dir / "pkg"
        self.pkg.mkdir()
        self.baseline = self.dir / "baseline.txt"
        self.baseline.write_text("# empty\n")

    def tearDown(self):
        import shutil

        shutil.rmtree(self.dir, ignore_errors=True)

    def write_package(self, findings):
        (self.pkg / "findings.json").write_text(json.dumps(findings))

    def run_gate(self, extra=()):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = main(["--fixture", "fx", "--package", str(self.pkg),
                       "--baseline", str(self.baseline), *extra])
        return rc, out.getvalue()

    def seed_baseline(self, findings):
        self.write_package(findings)
        rc, _ = self.run_gate(["--update"])
        self.assertEqual(rc, 0)

    def test_identical_set_passes(self):
        self.seed_baseline([make_finding()])
        self.write_package([make_finding()])
        rc, out = self.run_gate()
        self.assertEqual(rc, 0)
        self.assertIn("PASS", out)

    def test_new_finding_fails(self):
        self.seed_baseline([])
        self.write_package([make_finding()])
        rc, out = self.run_gate()
        self.assertEqual(rc, 1)
        self.assertIn("FAIL", out)
        self.assertIn("NEW: missing_edge", out)

    def test_swapped_finding_fails_even_at_same_count(self):
        # the exact count-gate blind spot: 1 finding before, 1 different
        # finding after — count identical, identity different -> must FAIL
        self.seed_baseline([make_finding()])
        self.write_package([make_finding(kind="over_permission",
                                         category="over_permission",
                                         message="role:r2, brew, node:n1")])
        rc, out = self.run_gate()
        self.assertEqual(rc, 1)
        self.assertIn("NEW: over_permission", out)
        self.assertIn("RESOLVED (retire with --update): missing_edge", out)

    def test_severity_change_is_a_new_identity(self):
        self.seed_baseline([make_finding(severity="low")])
        self.write_package([make_finding(severity="critical")])
        rc, out = self.run_gate()
        self.assertEqual(rc, 1)
        self.assertIn("NEW: missing_edge|missing_edge|critical", out)

    def test_volatile_fields_are_not_identity(self):
        self.seed_baseline([make_finding()])
        self.write_package([make_finding(
            source={**make_finding()["source"], "runId": "run-9999",
                    "mapSha256": "c" * 64, "journeysSha256": "d" * 64})])
        rc, out = self.run_gate()
        self.assertEqual(rc, 0)
        self.assertIn("PASS", out)

    def test_resolved_finding_passes_with_notice(self):
        self.seed_baseline([make_finding()])
        self.write_package([])
        rc, out = self.run_gate()
        self.assertEqual(rc, 0)
        self.assertIn("RESOLVED", out)
        self.assertIn("PASS", out)

    def test_update_retires_resolved_identities(self):
        self.seed_baseline([make_finding()])
        self.write_package([])
        rc, out = self.run_gate(["--update"])
        self.assertEqual(rc, 0)
        rc2, out2 = self.run_gate()
        self.assertEqual(rc2, 0)
        self.assertNotIn("RESOLVED", out2)
        self.assertIn("0 finding(s)", out2)

    def test_missing_findings_json_is_gate_error(self):
        rc, out = self.run_gate()
        self.assertEqual(rc, 2)

    def test_malformed_findings_json_is_gate_error(self):
        (self.pkg / "findings.json").write_text("{not json")
        rc, out = self.run_gate()
        self.assertEqual(rc, 2)

    def test_identity_is_deterministic_and_field_complete(self):
        a = finding_identity(make_finding())
        b = finding_identity(make_finding())
        self.assertEqual(a, b)
        for field in ("missing_edge", "low", "high", "open",
                      "from=cellar, to=gate", "brewery-floor",
                      "cellarman-siphons", "3"):
            self.assertIn(field, a)


if __name__ == "__main__":
    unittest.main()
