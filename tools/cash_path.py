"""Evaluate one explicitly dated operating scenario. Stdlib only, reads JSON, writes stdout."""
import argparse
from calendar import monthrange
from datetime import date, timedelta
import json
from pathlib import Path
import re
import sys

PATHS = {
    "unfunded": {"operating"},
    "committed": {"operating", "committed"},
    "illustrative": {"operating", "committed", "indicative"},
}
KINDS = {"operating": {"receipt", "payment", "floor"},
         "committed": {"draw", "fee", "service"},
         "indicative": {"draw", "fee", "service"}}
INFLOWS = {"receipt", "draw"}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON field: {key}")
        result[key] = value
    return result


def fields(value, names, label):
    if not isinstance(value, dict) or set(value) != set(names):
        raise ValueError(f"{label} requires exactly: {', '.join(names)}")


def amount(value, name, signed=False):
    if value is not None and (type(value) is not int or (value < 0 and not signed)):
        raise ValueError(f"{name} must be integer cash units or null")


def day(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        raise ValueError("dates must use YYYY-MM-DD")
    return date.fromisoformat(value)


def validate(plan):
    fields(plan, ("currency", "units_per_major", "start", "end", "opening", "floor",
                  "complete", "events"), "scenario")
    if not isinstance(plan["currency"], str) or not re.fullmatch("[A-Z]{3}", plan["currency"]):
        raise ValueError("use one three-letter currency code")
    if type(plan["units_per_major"]) is not int or plan["units_per_major"] not in (1, 10, 100, 1000):
        raise ValueError("units_per_major must be 1, 10, 100 or 1000")
    start, end = day(plan["start"]), day(plan["end"])
    if end < start:
        raise ValueError("end precedes start")
    amount(plan["opening"], "opening", signed=True)
    amount(plan["floor"], "floor")
    fields(plan["complete"], PATHS, "complete")
    if any(type(flag) is not bool for flag in plan["complete"].values()):
        raise ValueError("complete requires booleans")
    if not isinstance(plan["events"], list):
        raise ValueError("events must be an array")
    ids, checkpoints = {"opening"}, set()
    for event in plan["events"]:
        fields(event, ("id", "date", "order", "scope", "kind", "amount", "source"), "event")
        for name in ("id", "source", "scope", "kind"):
            if not isinstance(event[name], str) or not event[name].strip():
                raise ValueError(f"event {name} must be nonempty text")
        if event["id"] in ids:
            raise ValueError("duplicate/reserved event id")
        ids.add(event["id"])
        if not start <= day(event["date"]) <= end:
            raise ValueError("event outside scenario horizon")
        if type(event["order"]) is not int or event["order"] < 1:
            raise ValueError("order must be a positive integer")
        checkpoint = (event["date"], event["order"])
        if checkpoint in checkpoints:
            raise ValueError("ambiguous event order; model each plausible sequence")
        checkpoints.add(checkpoint)
        if event["kind"] not in KINDS.get(event["scope"], set()):
            raise ValueError("unsupported event kind or funding scope")
        amount(event["amount"], event["kind"])


def periods(start, end, records, weekly):
    """Partition the same ordered checkpoints at calendar boundaries, keeping empty periods."""
    result = []
    position = 1
    opening = records[0]["cash"]
    while start <= end:
        if weekly:
            days_left = 6 - start.weekday()
        else:
            days_left = monthrange(start.year, start.month)[1] - start.day
        close = start + timedelta(days=min(days_left, (end - start).days))
        last = position
        while last < len(records) and records[last]["date"] <= close.isoformat():
            last += 1
        rows = records[position:last]
        def total(sign):
            values = [row["flow"] for row in rows if row["direction"] == sign]
            return None if None in values else sum(abs(v) for v in values)
        closing = rows[-1]["cash"] if rows else opening
        result.append(dict(start=start.isoformat(), end=close.isoformat(), opening=opening,
                           receipts=total("in"), payments=total("out"), closing=closing))
        if close == end:
            break
        opening, position, start = closing, last, close + timedelta(days=1)
    return result


def evaluate(plan):
    validate(plan)
    events = sorted(plan["events"], key=lambda item: (item["date"], item["order"]))
    results = {}
    for name, scopes in PATHS.items():
        cash, floor = plan["opening"], plan["floor"]
        def checkpoint(event_id, on, order, direction, flow):
            headroom = None if cash is None or floor is None else cash - floor
            return dict(id=event_id, date=on, order=order, cash=cash, floor=floor,
                        headroom=headroom, direction=direction, flow=flow)
        records = [checkpoint("opening", plan["start"], 0, None, 0)]
        for event in events:
            if event["scope"] not in scopes:
                continue
            value, kind = event["amount"], event["kind"]
            direction, flow = None, 0
            if kind == "floor":
                floor = value
            else:
                direction = "in" if kind in INFLOWS else "out"
                flow = value if direction == "in" or value is None else -value
                cash = None if cash is None or flow is None else cash + flow
            records.append(checkpoint(event["id"], event["date"], event["order"], direction, flow))
        # If omitted obligations have unknown dates, only opening is a reliable checkpoint.
        exhaustive = all(plan["complete"][prior] for prior, prior_scopes in PATHS.items()
                         if prior_scopes <= scopes)
        evidence = records if exhaustive else records[:1]
        first = None
        for row in evidence:
            if row["headroom"] is None:
                break
            if row["headroom"] < 0:
                first = row["id"]
                break
        known_headrooms = [row for row in evidence if row["headroom"] is not None]
        first_known_floor_breach = next((row["id"] for row in known_headrooms if row["headroom"] < 0), None)
        known_floor_gap_lower_bound = max(0, -min(row["headroom"] for row in known_headrooms)) if known_headrooms else None
        complete = exhaustive and all(row["headroom"] is not None for row in records)
        trough = min(records, key=lambda row: row["headroom"]) if complete else None
        gap = max(0, -trough["headroom"]) if complete else None
        final = cash if exhaustive else None
        first_negative_cash = next((row["id"] for row in evidence
                                    if row["cash"] is not None and row["cash"] < 0), None)
        cash_low = (min(records, key=lambda row: row["cash"]) if exhaustive
                    and all(row["cash"] is not None for row in records) else None)
        bridge = None
        if complete:
            bridge, prior_need = [], 0
            for row in records:
                need = -row["headroom"]
                if need > prior_need:
                    bridge.append(dict(before=row["id"], date=row["date"], order=row["order"],
                                       additional=need - prior_need, cumulative=need))
                    prior_need = need
        results[name] = dict(complete=complete, closing=final, gap=gap, first_breach=first,
                             timing_bridge=bridge,
                             first_known_floor_breach=first_known_floor_breach,
                             known_floor_gap_lower_bound=known_floor_gap_lower_bound,
                             cash_complete=cash_low is not None,
                             first_negative_cash=first_negative_cash,
                             payment_gap=max(0, -cash_low["cash"]) if cash_low else None,
                             minimum_cash=cash_low["cash"] if cash_low else None,
                             minimum_cash_at=cash_low["id"] if cash_low else None,
                             least_headroom_at=trough["id"] if trough else None,
                             checkpoints=evidence, weekly=periods(day(plan["start"]), day(plan["end"]), records, True) if exhaustive else [],
                             monthly=periods(day(plan["start"]), day(plan["end"]), records, False) if exhaustive else [])
    return {key: plan[key] for key in ("currency", "units_per_major", "start", "end")} | {"paths": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenario", type=Path)
    args = parser.parse_args()
    try:
        plan = json.loads(args.scenario.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
        result = evaluate(plan)
    except (OSError, ValueError, RecursionError) as error:
        parser.exit(2, f"Invalid scenario: {error}\n")
    json.dump(result, sys.stdout, indent=2, allow_nan=False)
    print()


if __name__ == "__main__":
    main()
