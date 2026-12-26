---
title: How to add and extract VAT in Excel: formulas
description: How to add and extract VAT in Excel: formulas for Uzbekistan's 12% and 6% rates, a worked example in soums, an invoice table and common mistakes.
date: 2026-12-27
slug: how-to-add-and-extract-vat-in-excel
type: article
tags: excel, vat, formulas, tax
key: excel-da-qqs-ajratish-va-qoshish-formulasi
rubric: biznes
cohort: biz3
---

To add VAT in Excel multiply the net amount by 1.12: =A2*1.12. To extract VAT from a gross amount use =A2*12/112, and the net value is =A2/1.12. Here 12% is the general rate in Uzbekistan. Keep the rate in its own cell so that a change means editing one number.

## Which rate applies

Article 258 of the Tax Code sets the general rate at 12%, with 0% for certain turnovers ([lex.uz](https://lex.uz/docs/4674902), as of December 2026). Decree UP-100 of 26 May 2026 also lets some catering, trade and service businesses opt into a simplified regime at 6% ([decree text](https://lex.uz/docs/8237115)). Input VAT on purchases is then not offset. Ask your accountant which regime applies to you.

## The core formulas

Enter the rate, 12%, in B1.

| Task | What A4 holds | Formula |
|---|---|---|
| Add VAT | Net price | =A4*(1+$B$1) |
| Tax on top | Net price | =A4*$B$1 |
| Extract VAT | Gross price | =A4*$B$1/(1+$B$1) |
| Net price | Gross price | =A4/(1+$B$1) |

The dollar signs in $B$1 stop the rate reference from moving when you fill the formula down.

## Worked example in soums

Illustrative: goods cost 2,500,000 soums before tax. VAT is 300,000 and the total 2,800,000. In reverse, a contract says "2,800,000 soums including VAT". =2800000*12/112 gives 300,000, so the net value is 2,500,000.

The classic mistake is to find the tax inside by multiplying by 12%: that returns 336,000, which is 36,000 too much.

## A calculation table

Illustrative rows A8:E10, rate in B1:

| Item | Qty | Net price | Amount | VAT |
|---|---|---|---|---|
| Printer | 2 | 1,800,000 | =B8*C8 | =ROUND(D8*$B$1,2) |
| Paper | 20 | 55,000 | =B9*C9 | =ROUND(D9*$B$1,2) |
| Service | 1 | 400,000 | =B10*C10 | =ROUND(D10*$B$1,2) |

Net total =SUM(D8:D10) → 5,100,000, VAT =SUM(E8:E10) → 612,000, payable 5,712,000 soums. Locales that use a decimal comma separate arguments with semicolons. Use one rounding rule across documents; the options are in [how to round numbers in Excel](/en/blog/how-to-round-numbers-in-excel/).

## From Level Marketing's experience: say whether the price includes tax

Level Marketing is a three-year-old marketing agency in Tashkent with 25+ specialists. When the advertised price and the invoice total are read differently, a customer can drop out at the final step. We advise writing "including VAT" or "excluding VAT" openly in every offer.

This matters most in B2B. In our ad accounts a B2B and production lead from a Meta lead form averages 1.89 dollars. Losing an enquiry you paid for over a pricing misunderstanding is avoidable. Give the sales manager one table where both prices sit side by side and are calculated by formula.

To look at how your price is presented and where enquiries stall, [request a free audit](/en/request/).

A note built into the template is remembered every time.

## Lines with different rates

If one document mixes taxed and exempt items, add a rate column per line: =D8*F8. Totals by rate come from =SUMIFS(E8:E20,F8:F20,12%). An exempt line may need the wording "without VAT" rather than 0%, since the two differ legally; your accountant decides.

## Check before sending

- Net plus VAT equals the total to the last tiyin.
- The rate sits in one cell, with no hand-typed 0.12 in formulas.
- Rounding happens per line or on the total, always the same way.
- Excel is for calculation: the official [electronic invoice](/en/blog/electronic-invoices-uzbekistan/) is issued through an operator system.

## Calculating at the 6% rate

A business that opted into the simplified regime uses the same formulas with B1 = 6%. For a 1,060,000 soum receipt including tax, =1060000*6/106 returns 60,000 and the net value is 1,000,000. Compare the regimes with illustrative figures: on 100,000,000 of net sales the general rate charges 12,000,000 less input VAT, while the simplified one charges 6,000,000 with no offset. If input VAT exceeds 6,000,000, the general regime pays less. Let your accountant weigh profit tax and other conditions.

## When only the gross figure is known

A supplier sends one number, say 4,480,000 including VAT. In column C write =ROUND(A2*12/112,2) for 480,000 and in D =A2-C2 for 4,000,000. A net value found by subtraction always reconciles with the total because rounding happens once.

## Questions and answers

### Do the formulas still work if the rate changes?

Yes, the rate comes from B1. Check the current figure on lex.uz.

### Why do I get 299,999.99?

Decimals are stored approximately. Round to two places.

### Should a turnover tax payer add VAT?

If you are not a VAT payer you normally do not add it and write "without VAT". Check your status in the tax cabinet.

### How do I handle a discount?

Calculate the discounted price first and apply VAT to it; confirm how to show it with your accountant.

## Conclusion

Adding means multiplying by 1.12, extracting means multiplying by 12/112. Keep the rate in one cell and fix your rounding rule.

## More on this topic

- [How to round numbers in Excel: functions and examples](/en/blog/how-to-round-numbers-in-excel/)
- [How to make an invoice in Excel: layout and formulas](/en/blog/how-to-make-an-invoice-in-excel/)
- [Electronic invoices in Uzbekistan: who issues them and when](/en/blog/electronic-invoices-uzbekistan/)
