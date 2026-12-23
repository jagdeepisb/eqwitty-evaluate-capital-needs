<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" alt="eqwitty. Can we fund the next milestone? Trace the cash before each payment falls due." width="900">
  </picture>
</p>

# Evaluate Your Capital Needs

Decide whether you can pay for your next milestone, how much cash must clear, and by when. Start with your spendable bank balance, your next obligations and the minimum cash you need to keep. Use the method on your own or with an AI assistant.

Copy the [full prompt](prompts/website.md) into a private assistant and add your decision and available records. You can leave the version out. The assistant checks the latest published stable edition by default. If access or verification fails, it can still complete the supported work from the prompt and should explain the limits.

**[Prompt](prompts/master.md)** · **[Founder resource](resources/capital-needs.html)** · [Editable decision record](templates/decision-record.md)

Open the founder resource as an HTML file in your browser for the branded reading edition, workpapers and one-click prompt copy. To work in GitHub, read the [method](methodology.md) or open the prompt and use **Copy raw file**.

## Start with your decision

Paste the full prompt into your assistant, then add the details below. If you prefer to point the assistant to this repository, supply an accessible exact commit and ask it to read the master prompt, methodology, decision record and agent instructions there. Keep company records in a private working copy.

```text
My decision and deadline:
Milestone, cost and date:
Currency and spendable opening cash:
Minimum cash to keep and why:
Receipts and payments, with dates:
Committed funding and usable dates:
Conditions, unknowns and alternatives:
```

## What a closing balance can hide

A fictional workshop starts April with $28 and needs $10 available throughout. The planned loan and a delayed loan both leave $18 at month-end. Only one arrives before the test bill.

| April cash path | First floor breach | Additional cash needed in time |
| --- | --- | --- |
| No new financing | April 6, jig payment | $12 by the jig, then $30 more by the test |
| Both tranches clear on schedule | None through April 30 | $0 |
| Second tranche clears April 25 | April 22, test payment | $22 before the test |

[Follow both payments in the worked example](examples/worked-example.md) · [Edit the dated inputs](examples/staged-base.json)

## Choose your starting point

- **Missing cash information?** Start with the opening reconciliation and known obligations in the [decision record](templates/decision-record.md). You can identify the next evidence needed before sizing a gap.
- **Comparing dates or funding options?** Build a [cash ledger](templates/cash-ledger.md), then compare continuing, phasing, customer or supplier terms, grants, partnerships, debt and equity in the [methodology](methodology.md).
- **Ready to verify a calculation?** The offline calculator reads one dated scenario and prints the unfunded, committed and illustrative schedules. All amounts use the input's stated currency scale.

```sh
python tools/cash_path.py examples/staged-base.json
python -m unittest discover -s tests -v
```

## When the decision changes

- A credit line can cover a supplier payment and still leave a shortfall against the operating floor. Compare the authorized draw, fee, repayment and smallest feasible deferral. [Credit and order examples](examples/credit-and-orders.md)
- A partly paid invoice changes both today’s opening cash and what you can collect later. Reconcile the old forecast, bank close and remaining balance before committing the next payment. [Forecast-review workpaper](templates/forecast-review.md)

## Use the files

[Open the offline reader](resources/capital-needs.html) · [Sources and limits](validation/research.md) · [How to verify this edition](RELEASE.md)

Download and extract the repository first. Keep your completed work in a separate private folder. The examples are fictional. Review the evidence, timing and assumptions before relying on a conclusion.

## Licensing

Original methodology, educational content, prompts and instructional templates use [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Original code, scripts and automated tests use [MIT](LICENSES/MIT.txt). All rights reserved for Eqwitty branding, logos and visual identity. Fonts and other third-party material retain their own terms.

See the [licensing guide](LICENSE.md) for attribution and mixed files, and [notices](NOTICE.md) for credits and third-party rights.

**eqwitty.** · [tryeqwitty.com](https://tryeqwitty.com)

## Clearing order and reserve

With 90 available and a reserve of 20, paying 105 before receiving 50 needs 35 in support. Receiving first needs zero. A single net payment of 55 conceals the first risk.

Use this fictional check before relying on the editable [decision record](templates/decision-record.md). The [automated example](tests/test_decision_check.py) shows the inputs and expected result.
