# Fictional worked example

Fictional USD opening 50,000, monthly receipts 12,000/payments 22,000 for six months, floor 15,000. Closing cash 40k,30k,20k,10k,0,−10k. First breach month 4, gap 25,000 at month 6. Funding before breach of 25,000 restores floor only if no fees or changes. Downside receipts 9,000 yields closing −28,000, gap 43,000. Primary 50,000 at 450,000 pre-money means 10% new ownership; compare phased spend and prepayments rather than assume equity is best.

## Review
All inputs are fictional, not evidence about a real company. Recompute relationships; compare the status quo and alternative, record material missing inputs and select a conditional next action. No full engagement, independent validation or professional approval is claimed.

## Audit the six-month example

The base floor headroom at opening and each month-end (USD thousands) is 35, 25, 15, 5, −5, −15, −25. The gap grows by 5 before month 4 closes, then by 10 before each of months 5 and 6 closes. In downside, cash at the six closes is 37, 24, 11, −2, −15, −28. The first observed downside breach is month 3, headroom −4, and required cumulative support grows to 43. These are month-end checks only. A payroll earlier in the month could move the deadline. The 50,000 equity example illustrates ownership and does not establish the amount or availability of financing.

## A dated inspection decision

All dates and amounts below are invented. A hardware workshop needs a jig and a test to present an inspection sample on April 30, 2031. The April 1 reconciliation records 28 spendable whole USD before any transactions. Management requires 10 liquid throughout the inspection period. Its policy rationale is unverified. The supplier schedule calls for two payments of 30. In the base case, the lender schedule confirms two unconditional, usable tranches. Use the [editable event ledger](staged-base.json).

| Checkpoint | Event and source | Unfunded cash | With committed draws | With second draw delayed |
| --- | --- | ---: | ---: | ---: |
| Apr 1 opening | Reconciled bank balance | 28 | 28 | 28 |
| Apr 5 | First draw +20, E-first | 28 | 48 | 48 |
| Apr 6 | Jig −30, E-jig | −2 | 18 | 18 |
| Apr 21 | Second draw +30, E-second, base | −2 | 48 | 18 |
| Apr 22 | Test −30, E-test | −32 | 18 | −12 |
| Apr 25 | Second draw +30, E-second, late only | −32 | 18 | 18 |
| Apr 30 | Close / inspection due | −32 | 18 | 18 |

Unfunded, the first payment exceeds spendable cash by 2 and the floor by 12. A further 30 is required before the test, for a peak gap of 42. Base financing reconciles as 28 opening + 50 gross and net April draws − 60 uses = 18 close. Minimum funded headroom is 8. If tranche two moves to April 25, cash is 12 short of paying the test and 22 short of retaining the floor on April 22. Both funded scenarios finish at 18. A positive closing balance cannot cure the earlier missed settlement.

**Decision record.** The founder can authorize the jig after the first deposit clears. Before committing to the test, verify whether the second draw will clear by its settlement cutoff. If it slips, seek a written agreement for payment after the April 25 credit that preserves the inspection slot. Under that condition the revised payment takes cash from 48 to 18. Without that consent or 22 of timely usable support, defer a still-cancellable commitment or obtain urgent qualified advice about the payment already due. An inspection pass, lender waiver and supplier consent remain unverified.

**Handoff to financial modeling.** Import the supplied JSON, which carries IDs, currency, scale, dates, evidence locators and event order. For the delay case replace the date of event second with 2031-04-25, then re-run the same three paths. Reconcile April uses of 60 to the two purchase rows. Through April no fee or service is scheduled. Obtain the debt terms and extend the model through maturity before concluding repayment is affordable. Request the cost of reinspection before sizing any further capital.
