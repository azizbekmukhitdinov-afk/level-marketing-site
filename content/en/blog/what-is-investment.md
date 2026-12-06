---
title: What is investment: types, ROI formula and an example
description: What investment is, its types, and how to calculate payback, ROI and NPV on a 120 million soum example, with a three-option comparison and six warning signs.
date: 2026-12-06
slug: what-is-investment
type: article
tags: investment, ROI, NPV, finance, small business
key: investitsiya-nima
rubric: biznes
---

Investment is money, property or rights that you commit today to earn a profit later, while accepting the risk of losing some or all of it. Buying a machine, a stake in a company or a bond, or training your staff are all investments. Payback period, ROI and NPV show whether one is worth making.

## Investment vs expense vs loan

An investment has three signs at once: future profit, time and risk. If one is missing, it is something else.

Uzbekistan's [Law on Investments and Investment Activity](https://lex.uz/uz/docs/-4664142) (in Uzbek) says much the same: tangible and intangible goods committed **at risk** in order to earn a profit. Its list includes money, shares, targeted bank deposits, buildings, equipment and intellectual property.

| Payment | What it is | Why |
|---|---|---|
| Shop rent | Expense | Used up in the same month |
| A new sewing machine | Investment | Earns for years, but demand may not come |
| An interest-free loan to a friend | Debt | No profit is expected |
| Courier fuel | Expense | Paid again on every order |
| Training the sales team | Investment | The effect lasts a year or more |
| A constant ad budget | Mostly an expense | Stop paying and the enquiries stop |

The last line is debatable. It is safer to treat a monthly ad budget as an expense and measure it with [ROMI](/en/blog/how-to-calculate-romi/). A website or a brand video works for years, so you can call it an investment.

## Types of investment

Uzbek law divides investments by object into three types: capital, financial and social. Business people use a few more labels.

| Type | What the money goes into | Small business example |
|---|---|---|
| **Capital (real)** | Buildings, equipment, construction, upgrades | A new line in the workshop |
| **Financial** | Shares, bonds and other securities | Bonds bought with spare cash |
| **Social** | People's potential, skills and experience | Training your craftsmen |
| **Direct** | A stake that gives you a say in management | 40% of a partner's cafe |
| **Portfolio** | Small stakes without control | Shares in several listed companies |
| **Venture** | An early-stage project | A share of an IT [startup](/en/blog/what-is-a-startup/) |

The types overlap: one deal can be both financial and portfolio. What matters more is that each has its own risk and its own exit speed. A bond is easy to sell; a half-built workshop is not.

### How an investment in a business is set up

Most often through a stake. Article 6 of the same law lists the main forms: founding a company or joining its charter capital, buying securities, and buying property, including intellectual property. If a foreign investor holds at least 15% of the shares or charter capital, the firm counts as one with foreign investment. Don't stop at a verbal deal: before any transfer, have a written contract that a lawyer has read.

## How to calculate the return: 3 formulas

Three measures are enough to judge an investment: payback period, ROI and NPV. Each answers a different question.

| Measure | Formula | The question it answers |
|---|---|---|
| Payback period | Money invested ÷ net monthly return | When do I get my money back? |
| ROI | (Total return − invested) ÷ invested × 100% | How much did each soum earn? |
| NPV | Today's value of future returns − invested | Is it better than the safe option? |

ROI has one weakness: it can't see time. To ROI, 80% in one year and 80% in five years look the same. [Profitability](/en/blog/what-is-profitability-ratio/) is different again: it measures a running business, while ROI measures one decision.

### Illustrative example: an embroidery machine for 120 million soums

A sewing workshop is thinking about a 120 million soum embroidery machine. It would add 10 million of gross profit a month; the operator and electricity take 4 million. The net return is 6 million a month, or 72 million a year. We count three years, assume no resale value and leave out taxes.

- **Payback period:** 120 ÷ 6 = 20 months.
- **ROI:** (216 − 120) ÷ 120 = 80% over three years.
- **NPV:** say the safe option pays 20% a year (an assumption). Bring the future money back to today: 72 ÷ 1.2 = 60; 72 ÷ 1.44 = 50; 72 ÷ 1.728 = 41.7. The sum, 151.7, minus 120 gives **+31.7 million**.

NPV is positive, so the machine beats the safe 20%. In Google Sheets it is one line: `=NPV(20%,72,72,72)-120`.

### Now calculate the bad case

If orders come in 30% lower, the yearly return drops to 50.4 million: 42 + 35 + 29.2 = 106.2, and NPV becomes **−13.8 million**. The limit is about 57 million a year. So if your plan is wrong by more than 21%, the money should have stayed in the bank. The question is now concrete: are you sure of at least 79% of those orders?

### A table to copy

Open an empty Google Sheet and fill in column B. You only change B1 to B5:

| Cell | What to enter | In the example |
|---|---|---|
| B1 | Base rate | 20% |
| B2 | Investment, with a minus sign | -120 |
| B3, B4, B5 | Net return in years 1, 2 and 3 | 72, 72, 72 |
| B6 | NPV: `=NPV(B1,B3:B5)+B2` | 31.7 |
| B7 | Bad case (−30%): `=NPV(B1,B3:B5)*70%+B2` | −13.8 |
| B8 | ROI: `=(SUM(B3:B5)+B2)/-B2` | 80% |
| B9 | IRR: `=IRR(B2:B5)` | 36% |

IRR is the project's own "interest rate", the rate at which NPV is zero. If it is above your base rate, the project is worth a look. If B6 is positive but B7 is negative, don't commit everything at once: start with a test or collect pre-orders.

## Your own business or somewhere else: a way to decide

First set the safe price of your spare money, then measure every option against it. There are five steps:

1. **Set aside a reserve.** Three months of fixed costs are not for investing. If you have no [cash flow statement](/en/blog/cash-flow-statement/), start there.
2. **Choose a base rate.** Take the real deposit rate at your bank. For reference, in December 2026 the Central Bank of Uzbekistan's site shows [a 14% base rate and 6.5% annual inflation](https://cbu.uz/en/).
3. **Take out inflation.** With a 20% nominal return and 6.5% inflation, the real return is 1.20 ÷ 1.065 − 1 = 12.7%.
4. **Calculate NPV and the bad-case NPV** for each option.
5. **Sort by NPV per soum invested**, because your money is limited.

Here are three options for the same workshop at a 20% base rate (illustrative example, million soums):

| Option | Invest | Return, year 1/2/3 | Payback | ROI | NPV | NPV per soum |
|---|---|---|---|---|---|---|
| Train the sales team | 20 | 18 / 18 / 18 | ≈ 13 months | 170% | +17.9 | **0.90** |
| Embroidery machine | 120 | 72 / 72 / 72 | 20 months | 80% | +31.7 | **0.26** |
| A second sales point | 120 | 20 / 60 / 80 | 30 months | 33% | −15.4 | −0.13 |

The second sales point earns 33% and looks fine on paper. But 120 million at 20%, with interest added each year, would grow to 207 million in three years, while the sales point returns 160 million. The cheapest option comes first. In a small business the best investment is often the least impressive one.

The table answers a question; it doesn't decide for you, so put in your own numbers. This article is for learning and is not personal financial advice.

## Six warning signs in an investment offer

If someone asks you to invest, one of these is enough to say no:

- **A guaranteed high return.** Risk is part of the legal definition; there is no high return without it.
- **A bonus for bringing friends.** The money comes from the next participant, not from a product.
- **Payment to a personal card.** There is no contract and no company account.
- **"Only today."** A real project gives you time to read the documents.
- **Nobody can explain in one sentence where the profit comes from.**
- **No exit terms.** It is unclear who returns the money and when.

If you are the one looking for an investor, use the same list in reverse and prepare written answers. Our guide to the [investor pitch](/en/blog/investor-pitch/) gives the structure.

## Questions and answers

### What is the difference between an investment and a loan?

You repay a loan even if you make no profit. An investor shares the risk but takes a stake or part of the profit. A loan looks cheaper, yet it asks for a payment in a bad month too.

### What is a good ROI?

There is no single norm. A good ROI is above the safe return over the same period, by enough to be worth the risk. So always write the period next to the percentage: "80% over three years".

### Is a bank deposit an investment?

The law's list includes targeted bank deposits, so it can be. In your calculations, use the deposit as the base option: every other offer has to prove that it is better.

### Where should I start with little money?

Start at the narrowest point of your business. If you get many enquiries and few sales, train the sales team. If your [conversion rate](/en/blog/what-is-conversion-rate/) is good but capacity is short, buy equipment. Test small first and measure the result with one [KPI](/en/blog/what-is-kpi/).

## Conclusion

Investment is money that may grow in exchange for risk. Look at payback, ROI and NPV together, calculate the bad case and compare it with the safe option. If your next investment is in marketing, first use Level Marketing's free audit to see what your current ads return.

## More on this topic

- [ROMI: is your marketing paying off, and how to calculate it](/en/blog/how-to-calculate-romi/)
- [Investor pitch: structure, slides and business valuation](/en/blog/investor-pitch/)
- [Cash flow statement: why profit is not money in the bank](/en/blog/cash-flow-statement/)
