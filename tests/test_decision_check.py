import unittest
from tools.cash_path import evaluate


class Settlement(unittest.TestCase):
    def test_order(self):
        date = "2030-01-01"
        events = [dict(id=kind, date=date, order=n, scope="operating", kind=kind,
                       amount=amount, source="example") for n, (kind, amount) in
                  enumerate([("payment", 105), ("receipt", 50)], 1)]
        plan = dict(currency="USD", units_per_major=1, start=date, end=date,
                    opening=90, floor=20, events=events,
                    complete=dict(unfunded=True, committed=True, illustrative=True))
        def path():
            return evaluate(plan)["paths"]["unfunded"]
        self.assertEqual((path()["gap"], path()["first_breach"]), (35, "payment"))
        events[0]["order"], events[1]["order"] = 2, 1
        self.assertEqual((path()["gap"], path()["first_breach"]), (0, None))
        events[0]["receipt"] = 50
        with self.assertRaises(ValueError):
            path()
        del events[0]["receipt"]
        for i in range(3, 103):
            events.append(dict(events[0], id=str(i), order=i, amount=1))
        self.assertEqual(len(path()["checkpoints"]), 103)
        self.assertEqual(path()["gap"], 85)
        plan["complete"]["unfunded"] = False
        self.assertIsNone(path()["gap"])
