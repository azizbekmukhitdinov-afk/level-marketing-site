---
title: Converting prices by exchange rate in Excel
description: Converting prices by exchange rate in Excel: dollars to soums, pulling the Central Bank of Uzbekistan rate automatically, markup and rounding.
date: 2026-12-27
slug: converting-prices-by-exchange-rate-in-excel
type: article
tags: excel, exchange rate, pricing, formulas
key: excel-da-valyuta-kursi-bilan-qayta-hisoblash
rubric: biznes
cohort: biz3
---

Converting prices by exchange rate in Excel takes one rate cell and one multiplication: =A4*$B$1, where A4 is the dollar price and B1 is the number of soums per dollar. To go from soums to dollars, divide: =A4/$B$1. When the rate moves, change B1 and the whole price list recalculates.

## Where to get the rate

The Central Bank publishes the official rate. On 26 December 2026, for instance, one US dollar was 12,186.46 soums ([cbu.uz data](https://cbu.uz/uz/arkhiv-kursov-valyut/json/USD/)). Bank cash buying and selling rates differ, so decide in advance which one your calculations use and record the date.

## Core formulas

B1 = 12186.46 (rate), B2 = date. An illustrative price list:

| Item | Price, $ | Price, soums | With markup |
|---|---|---|---|
| Headphones | 12 | =ROUND(B5*$B$1,0) → 146,238 | =CEILING(C5*1.25,1000) → 183,000 |
| Keyboard | 27.5 | =ROUND(B6*$B$1,0) → 335,128 | =CEILING(C6*1.25,1000) → 419,000 |
| Monitor | 118 | =ROUND(B7*$B$1,0) → 1,438,002 | =CEILING(C7*1.25,1000) → 1,798,000 |

$B$1 is an absolute reference, so it stays put when filled down. If you add a buffer for fluctuation, keep it separate (B3 = 2%): =B5*$B$1*(1+$B$3). Then anyone can see why the price differs from the plain rate.

## Loading the Central Bank rate automatically

The bank offers an [open JSON address for developers](https://cbu.uz/uz/arkhiv-kursov-valyut/veb-masteram/). In Microsoft 365 for Windows one formula does it:

```
=NUMBERVALUE(TEXTBEFORE(TEXTAFTER(WEBSERVICE("https://cbu.uz/uz/arkhiv-kursov-valyut/json/USD/"),"""Rate"":"""),""""),".")
```

WEBSERVICE returns nothing on a Mac ([Microsoft help](https://support.microsoft.com/en-us/office/webservice-function-0546a35a-ecc6-4739-aed7-c0b7ce1562c4)), and TEXTBEFORE and TEXTAFTER exist only in newer versions. Another route is Data > From Web, linking the same address through Power Query and pressing Refresh; see the [Power Query guide](/en/blog/what-is-power-query-and-how-to-use-it/). For a past day add the date to the address: .../json/USD/2026-12-01/.

## From Level Marketing's experience: dollar spend, soum revenue

Level Marketing is a Tashkent marketing agency that has managed more than 700,000 dollars of Meta ad budgets. Spend there is in dollars while a client's revenue is in soums, so without one stated rate a report confuses readers.

An example: in our ad accounts a lead-form lead in real estate and construction averages 2.02 dollars. In soums that is =2.02*$B$1, roughly 24,600 at the rate above. It is the price of an advertising lead, not of a sale. To know what one deal costs, divide spend in soums by the number of deals.

We advise showing the rate and its date where readers can see them. To check how your ad spend and revenue are compared, [request a free audit](/en/request/).

## Keeping a rate history

A single B1 suits a price list but is risky for past sales, because an update rewrites old totals. In a sales table store that day's rate as a value, or look it up by date on a separate Rates sheet: =XLOOKUP(A2,Rates!A:A,Rates!B:B). The same sheet shows how the rate moved over a month.

## Common mistakes

- Typing the rate inside formulas, so later you edit dozens of cells.
- Leaving a number with a decimal point as text.
- Rounding at every step.
- Ignoring the contract terms on payment currency and rate date.

Confirm internal pricing and contract wording with an accountant or lawyer. Rounding options are in [how to round numbers](/en/blog/how-to-round-numbers-in-excel/).

## Markup when the rate moves

Goods bought at an old rate and sold at a new one earn a different markup from the one you planned. Store the purchase rate per batch: cost in soums is =B2*C2, the replacement cost at today's rate is =B2*$B$1, and two markups follow, =E2/D2-1 against cost and =E2/F2-1 against replacement. The second shows whether the sale pays for the same goods today.

For scenarios add columns with =B2*$B$1*(1+3%). A 100 dollar item is 1,218,646 soums at the rate above and about 1,255,205 with 3% more. It is a what-if calculation, not a forecast.

## Questions and answers

### Does the rate update by itself?

With WEBSERVICE or Power Query it refreshes on opening or on demand. Without internet you keep the last value or see an error.

### Why does WEBSERVICE return #VALUE!?

It may be a Mac or the web version, or the server response changed. Type the rate by hand and check the address in a browser.

### How do I get roubles or euros?

Replace USD in the address with RUB or EUR and check the Nominal field.

### Which currency should customers see?

That is a legal question; check the current rules with a lawyer.

## Conclusion

Keep the rate in one cell, use an absolute reference and give past sales their own day's rate. A price list then updates in a minute.

## More on this topic

- [How to round numbers in Excel: functions and examples](/en/blog/how-to-round-numbers-in-excel/)
- [How to add and extract VAT in Excel: formulas](/en/blog/how-to-add-and-extract-vat-in-excel/)
- [What is Power Query and how to use it in Excel](/en/blog/what-is-power-query-and-how-to-use-it/)
