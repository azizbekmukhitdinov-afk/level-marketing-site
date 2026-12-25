---
title: What is IRR? Internal rate of return, explained
description: What IRR is: the definition of internal rate of return, how to calculate it by hand and in Excel, compare it with loan cost, and where it can mislead.
date: 2026-12-25
slug: what-is-irr
type: article
tags: IRR, internal rate of return, investment, finance
key: irr-nima
rubric: biznes
cohort: biz
---

IRR (internal rate of return) is the annual discount rate at which a project's net present value (NPV) equals zero. Put simply, it shows the percentage your money earns inside the project. When IRR is higher than the cost of your loan or the return you require, the project deserves a closer look.

## The IRR formula

There is no direct formula. You look for the unknown r in this equation:

0 = −I0 + CF1 / (1 + r) + CF2 / (1 + r)² + … + CFn / (1 + r)ⁿ

I0 is the initial investment and CF is the annual net cash flow. The equation is solved by trial and error or by software. The idea of bringing future money back to today is explained under [discounting](/en/blog/what-is-discounting/).

## IRR example in soum

Illustrative example: 150 million soum goes into a coffee point, which is expected to return 60, 80 and 90 million soum of net cash over three years. Calculate NPV at two rates.

| Rate | Year 1 | Year 2 | Year 3 | NPV, million |
|---|---|---|---|---|
| 20% | 50.0 | 55.6 | 52.1 | +7.6 |
| 25% | 48.0 | 51.2 | 46.1 | −4.7 |

NPV changes sign, so IRR lies between 20% and 25%. A straight-line estimate gives 20 + 5 × 7.6 / (7.6 + 4.7) ≈ 23%, and software returns about 23% as well.

So an 18% loan leaves a cushion, while borrowing at 28% turns the project into a loss.

## Calculating IRR in Excel or Google Sheets

The IRR function needs the investment entered as a negative number. Put −150, 60, 80 and 90 in cells A1:D1 and type:

=IRR(A1:D1)

If payments fall on irregular dates, use XIRR, which takes the date of each amount into account. If you enter monthly flows, the result is a monthly rate, so do not read it as an annual one.

## From Level Marketing's experience: testing money spent on ads

IRR suits long projects, while advertising is usually expected to pay back within weeks. It makes more sense to check ads as a chain: spend → lead → sale → margin. Level Marketing is a Tashkent agency with more than 25 specialists, and we have managed over $600,000 of Meta ad budgets.

Across our accounts the average lead in education costs about $1.59, and in real estate and construction about $2.02. This is the price of a lead, not of a sale. When you estimate IRR for a new branch or service line, treat such a figure only as an assumption and take conversion from your own sales team. Our process starts strategy with a plan-versus-actual comparison, and we suggest adding an actual column beside the plan in your IRR sheet every month. We can go through your numbers in a [free audit](/en/request/).

## IRR vs NPV

IRR shows a percentage and [NPV](/en/blog/what-is-npv/) shows money, and they can rank two projects differently.

| Project | Investment | Year 1 | Year 2 | IRR | NPV at 20% |
|---|---|---|---|---|---|
| A: small | 50 million | 40 million | 35 million | ≈ 33% | 7.6 million |
| B: large (year 3: 150) | 300 million | 160 million | 170 million | ≈ 28% | 38.2 million |

Project A has the higher rate, but B adds five times as much value. If you can fund it and have no other use for the money, B may be the better choice.

## When IRR misleads

Take care in three situations:

1. The cash flow changes sign more than once, for example a major refit halfway through; several IRR values may exist.
2. Projects differ greatly in size, so a high percentage hides a small sum.
3. The method assumes interim income is reinvested at the IRR itself, which is unrealistic when the rate is high.

Put NPV and payback period next to IRR. For types of investment and simple return on investment, see [what is investment](/en/blog/what-is-investment/).

## A decision table for IRR

A percentage alone says little; read it against a comparison point.

| Situation | Meaning | Action |
|---|---|---|
| IRR well above the loan rate | There is a cushion | Check NPV and liquidity |
| IRR close to the loan rate | No cushion | Renegotiate the terms |
| IRR below the loan rate | The project destroys value | Reject or change the model |
| Two IRR values appear | The cash flow changed sign | Judge by NPV |

## Preparing the cash flows

The result depends on the quality of the inputs. Estimate sales by month or quarter, then subtract materials, rent, salaries, advertising and taxes. If equipment can be resold, add its residual value in the final period, and record the return of working capital there too.

The biggest risk is slow sales. Illustrative example: if the coffee point brings 40 rather than 60 million soum in year one, IRR drops noticeably, because early money carries the most weight. Verify the first-year forecast separately by watching the location, checking prices at similar outlets and running a trial sale. A delayed opening matters too: rent is due while revenue is zero, so enter that period as a negative flow.

## Questions and answers

### What counts as a good IRR?
There is no universal threshold. It should exceed your borrowing cost and the alternative return, allowing for the project's risk.

### Are IRR and ROI the same?
No. ROI divides total gain by the investment and ignores timing, while IRR accounts for when the money arrives.

### Can IRR be negative?
Yes, when total receipts do not even return the investment. In that case the business model needs to change, not the rate.

## Conclusion

IRR gives a quick view of a project's internal percentage and is handy for comparing with loan cost. Make the final decision together with NPV, payback and a hard look at the sales assumptions.

## More on this topic

- [What is investment: types, ROI formula and an example](/en/blog/what-is-investment/)
- [Investor pitch: structure, slides and business valuation](/en/blog/investor-pitch/)
- [Unit economics: how to know how much you can pay for ads](/en/blog/unit-economics-for-small-business/)
