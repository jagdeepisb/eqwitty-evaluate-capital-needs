# Which change makes the milestone affordable?

These two fictional decisions use whole USD and trace each proposal to a payment date. Neither requires a valuation or a target round size.

## A credit line and a press reservation

On September 1, 2032, a bookbinder has 950 unrestricted cash and a 350 operating floor. A 1,600 supplier payment settles September 5 and 1,100 customer cash clears September 18. At the decision cutoff a signed facility and current certificate establish a limit of 4,200, eligible invoices of 3,000, a 60% advance rate, a 200 reserve and 900 already drawn. The agreement deducts the reserve after the advance calculation. All remaining capacity can clear on September 4. One fixed fee of 25 applies if drawn. A sales email suggesting a higher advance rate has no lender confirmation.

| Availability calculation | Whole USD |
| --- | ---: |
| Eligible collateral × contractual advance | 3,000 × 60% = 1,800 |
| Adjusted borrowing base | 1,800 − 200 = 1,600 |
| Lesser of adjusted base and commitment | 1,600 |
| Maximum additional gross draw after outstanding principal | 1,600 − 900 = 700 |
| Usable new cash after the fixed fee | 700 − 25 = 675 |

The new 700 draw and 35 interest fall due September 28. The existing 900 has no payment in the stated horizon. It still needs a later maturity review. These are case terms. A different agreement may apply reserves in a different order, exclude specific invoices, require a hard block, sweep collections or make a draw conditional. A changing borrowing base requires a fresh calculation at the draw date. Preserve negative excess availability as a possible overadvance requiring review even when further drawable cash is zero.

| Checkpoint | Without new money | Full permitted draw | Draw plus agreed deferral |
| --- | ---: | ---: | ---: |
| September 1 opening | 950 | 950 | 950 |
| September 4 after draw and fee | 950 | 1,625 | 1,625 |
| September 5 supplier settlement | −650 | 25 | 350 |
| September 18 customer receipt | 450 | 1,125 | 1,450 |
| September 20 deferred supplier amount | 450 | 1,125 | 1,125 |
| September 28 after service, through September 30 | 450 | 390 | 390 |

Without new money the first payment is short by 650, or 1,000 including the floor. A timely full draw covers the bill and still leaves a floor gap of 325. With written supplier consent, moving **325** of the original invoice to September 20 keeps cash at or above 350 through repayment. The two supplier debits sum to 1,600. Until the supplier confirms, report the 325 gap and the date by which consent must be obtained. If a draw request misses its cutoff, revert to the unfunded path for the September 5 payment. A positive September close cannot undo it.

**A change to test.** If only 2,000 of invoices stay eligible, the same terms allow 100 gross (2,000 × 60% − 200 − 900) and 75 net after the fee. Cash after the supplier debit would be −575, with a 925 floor gap. The repayment of a smaller draw must be rebuilt under its actual terms before calling that alternative feasible.

## A profitable order that consumes cash first

A printer has 460 on June 1, 2032, needs to keep 160 and owes 210 on June 2. A buyer requests 30 units at 14 each. Each unit requires 9 cash for materials on June 3. Customer payment clears June 20. Assume the stated variable costs are complete, the fixed payment is unavoidable, and no financing is available.

The order earns 5 contribution per unit or 150 in total. After the fixed payment, only 90 is available above the floor. At 9 per unit the printer can buy materials for **10 whole units**. Buying for all 30 costs 270, takes cash to −20 and breaches the floor by 180. Collecting 420 later takes the projected close to 400.

| Proposal | Cash after materials | Later customer cash | Closing cash | Decision condition |
| --- | ---: | ---: | ---: | --- |
| Full order on existing terms | −20 | 420 | 400 | First payment lacks 20, floor lacks 180 |
| Ten units on revised terms | 160 | 140 | 300 | Buyer must accept the smaller delivery |
| Full order with minimum 180 net deposit | 160 | 240 | 400 | Deposit must clear before materials and credit against final invoice |

The deposit threshold is 180/420, or 3/7 of the sale price. If it carries a fee, refund reserve or different fulfillment cost, compute the net usable amount and replay the whole schedule. If the buyer declines both proposals, positive unit contribution alone gives no evidence the full order can be financed.

The [dated credit-line input](credit-line.json) reproduces the first two columns of the bookbinder’s schedule. To test an agreed 325 deferral, reduce the September 5 debit to 1,275 and add one operating debit of 325 on September 20 with its own event ID and evidence locator.
