# How to quote a multi-part FDM print order

Price an order for 13 cable guides and 8 mounting clips, each with its own slicer plate. The worked example comes to **$122.78 in modeled costs**, a **$133.79 break-even quote**, and a **$183.71 quote at a 25% target contribution rate**. All amounts are in USD and before sales tax.

[Download the free two-page worked example (PDF)](how-to-quote-a-multi-part-fdm-print-order.pdf)

**Author disclosure.** Benchfold Studio wrote this free guide and sells the optional [FDM Batch Quote Calculator spreadsheet on Whop](https://whop.com/benchfold-studio/fdm-batch-quote-calculator-for-3d-printing/?utm_source=github&utm_medium=readme&utm_campaign=fdm_quote_worked_example) for **US$7.50**. The guide and checker below can be used on their own.

## Start with slicer and shop figures

| Input | Cable guide | Mounting clip |
| --- | ---: | ---: |
| Good units required | 13 | 8 |
| Units per full plate | 6 | 4 |
| Filament per full plate | 180 g | 90 g |
| Print time per full plate | 4 h | 2 h |
| Filament per kg | $20.00 | $20.00 |
| Hands-on loading per attempt | 10 min | 5 min |
| Finishing per delivered unit | 5 min | 2.5 min |
| Hardware per delivered unit | $0.80 | $0.25 |
| Estimated whole-plate failure rate | 10% | 20% |

Both jobs use $24/hour for labor, $1.20/hour for printer wear and overhead, and 150 W of average printing power at $0.20/kWh. The combined order has $4.25 in packaging, $8.75 in carrier shipping, and 15 minutes of one-time setup ($6). The example applies an 8% fee to the entire pre-tax total and adds $0.30 once per order. Substitute your own rates and the full-plate estimates from your slicer.

## Calculate the order cost

1. **Plan full plates and account for reprints.** Divide good units by units per full plate, then round up to a whole plate. Divide that count by (1 − failure rate) to estimate runs for costing. The cable guides need 3 planned plates and 3 ÷ 0.90 expected runs. The clips need 2 planned plates and 2 ÷ 0.80 expected runs. The model assumes every attempt costs as much as a full plate. Cost the last partial plate on a separate line if you slice it separately.
2. **Price each attempt.** Include the filament, printer wear, electricity, and hands-on loading. For a cable-guide plate the cost is $12.52 from `0.18 × 20 + 4 × (1.20 + 0.150 × 0.20) + (10 ÷ 60) × 24`. The clip plate costs $6.26.
3. **Finish the order.** Multiply each plate cost by its expected runs. Add finishing and hardware for the delivered quantity only. Cable guides cost about $78.13 and clips $25.65. Add packaging, shipping, and one-time setup for an order cost of **$122.78**. Keep full precision through the calculations and round for display.

Expected runs are for pricing. Schedule whole plates for production.

## Turn costs into a quote

| Quote | Calculation before rounding | Round up to cents |
| --- | --- | ---: |
| Break even | (Order cost + flat fee) ÷ (1 − percentage fee) | **$133.79** |
| Meet the 25% target in this model | (Order cost + flat fee) ÷ (1 − percentage fee − target rate) | **$183.71** |

At $183.71, modeled fees are $15.00 when displayed to cents. Estimated contribution is $45.93, or 25.0013% with the percentage fee carried at full precision. If a processor instead rounds the fee itself to the nearest cent, **$183.72** meets the 25% target in this example. Enter the fee rules that apply to your order and leave room for variance in reprints.

For this example, the customer-facing quote contains 13 cable guides, 8 mounting clips, an estimated lead time of 5 business days, and the pre-tax total of $183.71 including shipping.

## Reproduce it locally

Run the checker with Python 3. It uses the standard library and needs no installation beyond Python.

```sh
python3 quote_check.py
```

For a different order, supply its total cost and your rates. The percentage arguments use percent values, so `20` means 20%. The following example returns $100.00 at break-even and $125.00 at the target.

```sh
python3 quote_check.py --order-cost 100 --fee-percent 0 --flat-fee 0 --target-percent 20
```
