# Update a funding decision after cash clears

Use this sheet when a collection, cost, facility certificate or milestone date has changed. Copy the last approved forecast before replacing any input. Record the old and new decision cutoffs, entity, currency, unit, opening source and who can authorize changes.

## 1. Reconcile the new opening

| Event ID | Planned cash by cutoff | Cleared cash by cutoff | Signed difference | Reason and disposition | Evidence available by cutoff |
| --- | ---: | ---: | ---: | --- | --- |
| Customer invoice | +620 | +450 | −170 | Move 130 to the supported settlement date. Keep 40 disputed in a separate scenario. | Bank line, remittance advice and dispute at cutoff |
| Payroll | −460 | −490 | −30 | Recognize the 30 cost increase once | Payroll debit |
| **Net change** | **+160** | **−40** | **−200** | Opening 800 → planned close 960 or bank close 760 | Reconciled unrestricted close |

All amounts above are invented whole USD. Use signed inflows and outflows. An increase in an outgoing payment reduces cash. The check is **previous opening + actual settled net flows = new spendable opening**, after reconciling changes in restrictions or perimeter. If the bank differs, carry the difference explicitly, investigate and limit conclusions. An unexplained difference is never a balancing receipt.

Split each variance into timing, permanent amount, scope/restriction or unresolved. Keep the original event ID, split partially settled items, and reconcile the original gross balance to cleared, outstanding and disputed amounts. Mark the last included settlement. Start the revised forecast immediately after that cutoff. Keep a dated record of what was knowable then, even if a later document claims an earlier effective date.

## 2. Re-run and record the decision change

| Decision field | Original plan | New forecast | Action and reversal evidence |
| --- | --- | --- | --- |
| First uncovered obligation and settlement cutoff | [ID / date] | [ID / date, amount the bill lacks] | [owner / latest actionable date] |
| First floor breach and peak support | [date / amount] | [date / amount] | [policy floor and who can amend it] |
| Financing | [usable amount and clearing date] | [revised eligibility, fee, reserve and settlement] | [remaining condition, valid-until, source] |
| Milestone | [scope / completion date] | [scope and evidence still achievable] | [what settles first if assumptions fail] |

For the invoice above, start the new forecast at 760. A vendor debit of 900 before the remaining 130 clears produces −140. With a 250 floor the peak cash requirement is 390. When the 130 clears the projected closing balance is −10. It would take 140 to settle the vendor payment assuming all earlier items cleared, or 390 to retain the floor. A disputed 40 that later clears cannot cure the earlier debit. Carry both the variance and the earliest actionable date into the [decision record](decision-record.md).
