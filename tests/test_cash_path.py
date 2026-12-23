from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from tools.cash_path import evaluate


ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "examples/staged-base.json"


class CashPath(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads(SAMPLE.read_text())

    def test_cli_to_monthly_weekly_and_events(self):
        raw = subprocess.check_output([sys.executable, ROOT / "tools/cash_path.py", SAMPLE])
        p = json.loads(raw)["paths"]["committed"]
        self.assertEqual(p["gap"], 0)
        self.assertEqual(p["minimum_cash"], 18)
        for name in ("weekly", "monthly"):
            rows = p[name]
            self.assertEqual(sum(r["receipts"] for r in rows), 50)
            self.assertEqual(sum(r["payments"] for r in rows), 60)
            self.assertEqual(rows[-1]["closing"], 18)
            for row in rows:
                self.assertEqual(row["closing"], row["opening"] + row["receipts"] - row["payments"])

    def test_bridge_is_incremental_and_deadlines_are_preserved(self):
        result = evaluate(self.plan)["paths"]
        bridge = result["unfunded"]["timing_bridge"]
        self.assertEqual([(x["before"], x["additional"], x["cumulative"]) for x in bridge],
                         [("jig", 12, 12), ("test", 30, 42)])
        self.assertEqual(result["committed"]["timing_bridge"], [])
        self.plan["opening"] = None
        self.assertIsNone(evaluate(self.plan)["paths"]["unfunded"]["timing_bridge"])

    def test_month_week_crossing(self):
        self.plan["end"] = "2031-05-04"
        self.plan["events"][-1]["date"] = "2031-05-01"
        r = evaluate(self.plan)["paths"]["committed"]
        self.assertEqual([m["closing"] for m in r["monthly"]], [48,18])
        self.assertEqual(r["weekly"][-1]["start"], "2031-04-28")
        self.assertEqual(r["weekly"][-1]["payments"], 30)

    def test_equal_floor_and_empty_periods(self):
        self.plan.update(events=[], floor=28)
        r = evaluate(self.plan)["paths"]["unfunded"]
        self.assertEqual((r["gap"], r["first_breach"], len(r["weekly"])), (0, None, 5))

    def test_omissions_suppress_all_later_sizing(self):
        self.plan["complete"]["committed"] = False
        r = evaluate(self.plan)["paths"]["committed"]
        self.assertEqual((r["gap"], r["closing"], r["first_breach"], r["weekly"]), (None, None, None, []))
        self.assertEqual(len(r["checkpoints"]), 1)

    def test_financing_inherits_operating_omissions(self):
        self.plan["complete"]["unfunded"] = False
        for path in evaluate(self.plan)["paths"].values():
            self.assertFalse(path["complete"])
            self.assertIsNone(path["gap"])
            self.assertIsNone(path["closing"])

    def test_unknown_cash_and_known_prefix_breach(self):
        self.plan["events"][-1]["amount"] = None
        r = evaluate(self.plan)["paths"]["unfunded"]
        self.assertEqual((r["gap"], r["closing"], r["first_breach"]), (None, None, "jig"))
        self.assertIsNone(r["monthly"][-1]["payments"])

    def test_unknown_floor_preserves_cash(self):
        self.plan["floor"] = None
        r = evaluate(self.plan)["paths"]["committed"]
        self.assertEqual((r["gap"], r["closing"], r["minimum_cash"]), (None, 18, 18))

    def test_unknown_opening(self):
        self.plan["opening"] = None
        r = evaluate(self.plan)["paths"]["committed"]
        self.assertEqual((r["gap"], r["closing"], r["first_breach"]), (None, None, None))

    def test_unsigned_and_malformed_inputs(self):
        mutations = [("floor", -1), ("opening", True), ("events", {}),
                     ("currency", 12), ("units_per_major", 1.0), ("end", "2031-02-30"),
                     ("end", "2030-01-01"), ("start", "bad"), ("complete", {})]
        for key, value in mutations:
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                evaluate(self.plan | {key:value})

    def test_bad_event_fields_and_order(self):
        for key, bad in [("date","2031-05-01"), ("order",0), ("amount",-3), ("id","opening"),
                         ("scope","offered"), ("source",""), ("amount",1.2),
                         ("kind","receipt"), ("id","test"), ("order",True)]:
            candidate = deepcopy(self.plan)
            candidate["events"][0][key] = bad
            with self.subTest(key=key, bad=bad), self.assertRaises(ValueError):
                evaluate(candidate)
        self.plan["events"][1]["date"] = self.plan["events"][0]["date"]
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            evaluate(self.plan)

    def test_input_order_is_irrelevant(self):
        self.assertEqual(evaluate(self.plan), evaluate(self.plan | {"events":self.plan["events"][::-1]}))

    def test_cli_rejects_duplicate_keys_without_writing(self):
        with TemporaryDirectory() as d:
            p = Path(d) / "bad.json"
            data = '{"opening":1,"opening":2}'
            p.write_text(data)
            result = subprocess.run([sys.executable, ROOT / "tools/cash_path.py", p],
                                    capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(result.stdout)
            self.assertIn("duplicate", result.stderr)
            self.assertEqual(p.read_text(), data)
