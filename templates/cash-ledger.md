# Dated cash ledger

Copy this table privately. Use one currency and one unit scale per scenario. Set start/end (inclusive), opening cleared unrestricted cash before any event, and opening floor. Record whether the entire interval is covered, separately for each financing path. Unknown is a blank explicitly labeled unknown. Zero needs evidence. Reconcile pending transactions to the starting bank balance.

| Event ID | Clearing date and order | Source ID / origin | Operating, committed or indicative | Kind | Amount and unit | Condition or change from base |
| --- | --- | --- | --- | --- | --- | --- |
| jig | 2031-04-06 / 1 | E-jig / supplier schedule | operating | payment | 30 whole USD | Due before inspection |
| [ID] | [date / sequence] | [evidence log ID] | [scope] | [kind] | [unsigned magnitude] | [eligibility, delay or restriction] |

For each event and each path, carry **prior cash + incoming − outgoing = cash**. Replace the floor at its effective checkpoint. Compute cash less that floor. Start with an opening row. Record first negative headroom, lowest cash, lowest headroom, closing cash and gap for the stated horizon; mark metrics unknown where incomplete. For a frictionless bridge, keep the running peak deficit and the increase since the last peak. Use incremental amounts for sources and uses. Never count a draw in the unfunded column. For a committed path include only operating and committed events. An illustrative path also includes the chosen indicative package. Model mutually exclusive offers in different input files.

### Optional offline calculation

Start with the editable [staged example](../examples/staged-base.json). Run from the repository root with Python 3.9 or later.

```sh
python tools/cash_path.py examples/staged-base.json
```

The command reads one file and prints JSON. It makes no network calls. It handles **dated checkpoints**. For period-close-only data use the manual schedule and state its timing limits. The calculator neither verifies the evidence nor determines eligibility.

| Input | Meaning |
| --- | --- |
| currency, units_per_major | One three-letter uppercase currency label. A value of 12345 at scale 100 means 123.45 currency units. Allowed integer scales are 1, 10, 100, 1000. All reported amounts use this scale. No FX conversion. |
| start, end | Inclusive ISO dates (YYYY-MM-DD). Undated amounts and amounts outside the horizon require separate assumptions or an extended schedule. |
| opening, floor | Integer units or JSON null. Opening may be signed. Floor is a nonnegative minimum in the same units. Existing liabilities belong on their due dates. |
| complete | Three booleans, one for unfunded, committed and illustrative. True means the dated ledger covers that path through the end date. A known event can still have a null amount. False means material events may be missing on unknown dates. Incompleteness carries forward into any path containing that scope, even when its own flag is true. |
| events | Array. Each event has a unique id, source ID, date, positive integer order unique on that date, scope, kind and amount. Use distinct IDs for a draw, fee and repayments. Validate availability and related instrument IDs in the terms register first. |
| scope / kind | Operating accepts receipt, payment or floor. New committed and indicative financing accept draw, fee or service. Existing debt payments are operating here. A floor event replaces the previous floor and moves no cash. |
| amount | Nonnegative integer magnitude or null. A receipt/draw adds cash. A payment/fee/service subtracts it. Different same-day orders are different assumptions; run each plausible sequence if unknown. |
| output | Three named paths with opening plus ordered checkpoints, first_breach (event ID or opening), gap, closing, minimum_cash, minimum_cash_at and least_headroom_at. timing_bridge lists incremental top-ups and cumulative support before each new peak deficit on a complete path. Null means the full bridge is unknown. Ties use the earliest checkpoint. Weekly rows end Sunday, monthly rows at calendar month-end; boundary periods are clipped to the supplied interval. |

If the first breach is null and complete is true, the path stayed at or above its floor at every supplied checkpoint. If complete is false, a null breach means unknown. A known breach before the first unknown can still be reported. An unknown cash flow propagates through later cash balances. With an unknown floor the cash balance can still be known. If coverage itself is false, only opening and reliable opening exposure are shown, with empty period arrays. A negative projected balance represents an unmet cash need unless a verified facility covers it. Schedule actual financing and run again.

### Can the next payment settle?

For each scenario the calculator also returns **payment_gap**, the peak cumulative cash top-up needed to keep the modeled balance at or above zero, ignoring the management floor. **cash_complete** indicates whether the entire cash path is known. **first_negative_cash** identifies the first negative checkpoint supported by the available cash evidence, including opening. A null event with incomplete cash coverage leaves the full-horizon result unknown. A null floor can coexist with a known payment gap. A negative opening balance is an opening exposure; no particular invoice can be identified from it alone. For a later bill, the cumulative shortfall assumes earlier obligations were settled. Identify which past payment would actually have failed before attributing the entire shortfall to that bill.

### Reconciliation

At each boundary check that opening plus receipts minus payments equals closing, next opening equals previous close, and total receipts and payments across weekly and monthly views agree. Reconcile the cash path to the [sources and uses and decision record](decision-record.md). Carry unresolved restrictions, estimates and obligations beyond the horizon in the handoff.
