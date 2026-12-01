---
title: A business plan with AI: structure, financial model, errors
description: Writing a business plan with AI: section structure, caution with market sizing, a financial model in a spreadsheet, what investors and banks check, AI errors.
date: 2026-12-01
slug: ai-business-plan
type: article
tags: business plan, AI, financial model, investment
key: ai-bilan-biznes-reja
rubric: biznes
---

AI can write a polished business plan in an hour: sections, tables, a confident tone. The trouble is that the numbers in such a plan are often made up, and numbers are exactly what an investor or bank checks. This article covers where to use AI in a business plan, where to stop and which errors you must catch.

## What AI can and cannot do in a business plan

A business plan has two parts: text (idea, market, competition, team, marketing) and numbers (revenue, costs, investment, payback). AI is very useful for the text: it suggests a structure, organises your thinking, points out weak spots and asks questions. For the numbers it is only an assistant: it explains formulas and checks calculations, but the numbers themselves have to come from you.

| Task | Can go to AI | Done by a person |
|---|---|---|
| Structure and outline | Yes | Approves |
| Editing and shortening text | Yes | Checks facts |
| Ideas for a competitor list | Partly | Verifies in the market |
| Market size figure | No | Calculates with a source |
| Prices, costs, rent | No | Takes from real quotes |
| Financial model formulas | Yes, with checks | Re-checks the maths |
| Taxes and legal requirements | No | Accountant and official source |

## Business plan structure

The classic structure, and how to use AI in each section:

- **Executive summary.** Written last. AI condenses the whole plan into one page; you edit it.
- **Problem and solution.** Which customer problem do you solve? AI can sharpen your description and ask questions such as "why isn't the customer using another solution now?".
- **Market and customer.** Segments and customer profile. For segmentation methods, see [market segmentation](/en/blog/market-segmentation/).
- **Competition.** AI gives a framework, but you collect competitors' prices and offers yourself. A one-day plan: [competitor and market analysis with AI](/en/blog/ai-competitor-analysis/).
- **Marketing and sales.** Channels, budget, cost per lead. A detailed example: [the marketing section of a business plan](/en/blog/business-plan-marketing-section/).
- **Team and operations.** Who does what, which equipment is needed.
- **Financial model.** Investment, monthly revenue and costs, break-even point, cash flow.
- **Risks.** What could go wrong, and plan B.

Work on each section with a separate request: asking for the whole plan in one prompt produces generic text. For how to write the requests, see [how to write prompts](/en/blog/how-to-write-prompts/).

## Market size: the most dangerous part

Ask an AI "how big is the coffee market in Uzbekistan?" and it may give a precise figure that rests on no research at all. AI invents in a confident voice. An investor will knock that figure down with the first question: "What's the source?"

A more reliable route is to calculate bottom-up:

- How many potential customers you can actually reach (area, audience).
- What share of them could use your service (a reasoned assumption).
- Purchase frequency and average order value.

If you need official statistics, take them from government sources such as the [national statistics committee's website](https://stat.uz) and cite the link in the plan. Where AI helps: ask it "which assumptions in this calculation are weak?".

## Worked example: a coffee shop financial model

Illustrative example. A coffee shop in a residential area of Tashkent. All figures are assumptions used only to show the logic of the calculation.

| Metric | Value |
|---|---|
| Start-up investment | 400 million soums |
| Average check | 35,000 soums |
| Checks per day | 180 |
| Monthly revenue (30 days) | 189 million soums |
| Cost of goods (32%) | 60.5 million soums |
| Gross profit (68%) | 128.5 million soums |
| Rent | 25 million soums |
| Salaries | 45 million soums |
| Utilities and other | 15 million soums |
| Marketing | 10 million soums |
| Total fixed costs | 95 million soums |
| Operating profit (before tax) | 33.5 million soums |

Payback: 400 / 33.5 ≈ 12 months. The table looks good, but a bank or investor will immediately ask for a sensitivity analysis: what if it is 130 checks a day, not 180?

At 130 checks a day: revenue 136.5 million, gross profit 92.8 million, fixed costs 95 million, so a loss of about 2.2 million a month. Break-even: 95 million / (35,000 × 0.68 × 30) ≈ 134 checks a day. In other words, the plan does not depend on reaching 180 checks; it depends on staying above 134 a day. That is the most important number in the plan. For the method, see [break-even point](/en/blog/break-even-point/).

How AI helps here: it turns the table into Google Sheets or Excel formulas, puts "checks per day" and "average check" into separate input cells, and builds 3 scenarios (pessimistic, base, optimistic). Still, check every formula by hand on at least one row.

## Typical AI errors: a checklist

| Error | How to catch it |
|---|---|
| Invented market size and statistics | Ask for a source for every figure and open it yourself |
| Full capacity from month one | Add a ramp-up curve for the first months after opening |
| Taxes missing or at the wrong rate | Check with an accountant and on [soliq.uz](https://soliq.uz) |
| No seasonality | Look at revenue month by month |
| Profit confused with cash flow | Keep cash flow in a separate table |
| Working capital ignored | Add money for stock and delayed payments |
| Wrong cell reference in a formula | Calculate one row by hand and compare |

The gap between profit and money in the bank is its own topic, covered in detail in [cash flow statement](/en/blog/cash-flow-statement/).

## What investors and banks check

This describes general practice; each bank's specific requirements differ, so ask the bank itself.

- **Investors** look at growth and return: how big the market is, why you, who is on the team, what it costs to acquire a customer and what a customer brings in. Showing that your [unit economics](/en/blog/unit-economics-for-small-business/) are positive matters.
- **Banks** look at the ability to repay: stable cash flow, collateral, credit history, the owner's own share of funding, and whether repayments are covered even in the pessimistic scenario.
- **Both** will ask where the assumptions came from. "The AI said so" is not an answer.

For a meeting with an investor, the plan becomes a deck; see [investor pitch](/en/blog/investor-pitch/).

## Working with AI: 5 steps

The safest way to write a plan with AI goes from facts to text, and from text to critique:

- **1. A fact sheet.** First write one page yourself: product, price, location, team, available funds, real rent and supplier quotes. This becomes the AI's single source of truth.
- **2. Questions.** Ask the AI for 15–20 questions about the sheet: what you don't know, what hasn't been checked. Unanswered questions are your work for next week.
- **3. Sections.** Have the AI write each section separately, on the condition that it uses only the fact sheet. If a number appears that isn't on the sheet, delete it or find a source.
- **4. Numbers in a spreadsheet.** The financial model belongs in a spreadsheet, not in prose. The AI writes the formulas; you enter every assumption.
- **5. Critic mode.** Finally, give the AI a role: "You are an experienced bank credit analyst. Ask the 10 most uncomfortable questions about this plan and say which assumption is weakest." Prepare answers before the meeting.

In this order the AI is not the author but the editor and critic, which is exactly the role that helps a business plan.

## Common mistakes

- Submitting an AI-written plan without reading it: another city or currency turns up inside.
- Leaving all numbers in a single optimistic scenario.
- Setting the marketing budget as a "percentage of revenue" with no cost per lead or conversion rate.
- Confusing length with quality: 10–15 pages with precise numbers beat 40 pages.
- Putting confidential data (partners, contract terms) into public AI services.

## Questions and answers

### Can I submit an AI-written business plan to a bank?

You can write the text with AI's help, but you are responsible for every number and fact. If you cannot answer the bank's questions, the plan will not work, however polished it looks.

### Which software should I use for the financial model?

Google Sheets or Excel is enough. What matters is that the assumptions (price, checks per day, rent) sit in one place and the formulas reference them, so you can switch scenarios quickly.

### Do I have to show market size at all?

For investors, usually yes; for a small bank loan, it matters less. Either way, a bottom-up figure with sources is more convincing than a big top-down number.

### Where does AI save the most time?

On structure, editing, the summary and the "find the weak spots" review. Gathering the numbers remains your job.

## Conclusion

AI helps you write a business plan faster and more neatly, but it does not take responsibility for the numbers. Do the text with AI, the numbers with sources, and the review with an accountant and a sensitivity analysis. If you want to check whether the marketing section and cost per lead in your plan are realistic, book a free audit with Level Marketing and we will go through the advertising numbers together.

## More on this topic

- [Business plan: writing the marketing section, with an example](/en/blog/business-plan-marketing-section/)
- [Investor pitch: structure, slides and business valuation](/en/blog/investor-pitch/)
- [Unit economics: how to know how much you can pay for ads](/en/blog/unit-economics-for-small-business/)
