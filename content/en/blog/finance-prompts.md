---
title: Finance prompts: 20 ready templates and a manual check
description: Finance prompts for cash flow, profit, break-even, loans and a personal budget: 20 copy-paste templates with a manual check for each, in soums.
date: 2026-12-11
slug: finance-prompts
type: article
tags: finance prompts, personal finance, cash flow, break-even, budget
key: moliya-uchun-promptlar
rubric: biznes
---

Finance prompts are ready-made instructions for ChatGPT, Gemini or Claude: you paste a table of figures and ask for analysis, a calculation and a conclusion. AI speeds up the analysis but is not a financial adviser, so every number must be recalculated on a calculator or in Excel. Below are 20 prompts, each with its own check.

## How to write a finance prompt

A finance prompt needs three things: numbers, a period and a question. "How are my finances?" gets generic talk. "Here is revenue and spending for 3 months, which items grow faster than revenue?" gets a concrete answer. General prompt-building rules are in [How to write prompts](/en/blog/how-to-write-prompts/); here is only the finance-specific part.

A structure that works:

- **Role:** "You are a small-business financial analyst."
- **Data:** paste the table as text or CSV and name the columns.
- **Unit:** all amounts in soums, not rounded to thousands.
- **Constraint:** "Show the calculation step by step, do not assume anything, ask if data is missing."
- **Format:** a table and a 3-line conclusion.

The key line is "show the calculation step by step". It exposes the formula so you can spot a mistake: language models are strong at text and sometimes wrong at arithmetic. That is why every prompt below has a "Check" line.

## Which task, which tool

| Task | Tool type | What a human checks |
|---|---|---|
| Grouping expenses | Chat assistant | Group totals add up to the overall total |
| Break-even point | Chat + Excel | Recalculate the formula yourself |
| Cash-flow table | Chat + spreadsheet | Each month's balance equals the previous month's closing |
| Loan comparison | Chat + loan calculator | Compare with the bank's official schedule |
| Report commentary | Chat assistant | Every percentage and growth figure |
| Reading documents and receipts | Text recognition (OCR) | Amount and date by hand |

## Cash-flow prompts (1–4)

For an owner this is the most useful direction. We explained why profit is not money in the bank in [Cash flow statement](/en/blog/cash-flow-statement/); the prompts below follow the same logic.

**Prompt 1. Monthly cash-flow table.**

> You are a small-business financial analyst. Here are receipts and payments for [month] (in soums): [table]. Opening balance: [amount]. Build a cash-flow table: inflow, outflow, net flow, closing balance. Show the calculation step by step.

Check: add inflows and outflows yourself; the closing balance must match the bank and the cash box.

**Prompt 2. Cash-gap forecast.**

> Here is cash flow for the last [3] months: [table]. Estimate the weekly balance for the next 8 weeks. In which week does the balance fall below [minimum amount]? List your assumptions separately.

Check: this is a forecast, not a promise. Compare the assumptions (revenue unchanged, same payment terms) with your own payment calendar.

**Prompt 3. Receivables analysis.**

> Here is a list of client debts: [client, amount, due date]. Group the overdue ones into 0–15, 16–30 and 30+ days and give each group's total. Flag the 3 riskiest debts.

Check: group totals must equal the total debt.

**Prompt 4. Reminder text.**

> Client [name] is [N] days late paying [amount] soums. Write a short Telegram reminder in 3 tones: soft, clear, firm. No threats.

Check: type the amount and the date into the message yourself before sending.

## Profit and expense prompts (5–8)

**Prompt 5. Expense audit.**

> Here are monthly expenses: [item, amount]. Split them into fixed and variable. Show the 5 items with the biggest share of revenue. Write what could be cut as a hypothesis, not a decision.

Check: for each "cuttable" item, talk to its owner or read the contract.

**Prompt 6. P&L commentary.**

> Here is a two-month report: [table]. Explain the changes: revenue, cost of goods, gross profit, expenses, net profit. Give each change in percent, 5 lines maximum. If you do not know the cause, write "cause unknown".

Check: recalculate the percentages. You know the causes, the AI does not. Report structure: [Profit and loss statement](/en/blog/profit-and-loss-statement/).

**Prompt 7. Margin calculation.**

> Products: [name, selling price, cost]. For each, calculate margin in soums and percent. Show products with margin below 30%.

Check: add delivery, packaging and payment commission by hand if they are not in the cost.

**Prompt 8. Categorising expenses.**

> Here is expense text from a bank statement: [text]. Assign each line a category: rent, salary, advertising, tax, goods, other. Mark unclear lines with "?".

Check: resolve the "?" lines manually; before pasting a statement, remove account numbers and company details.

## Price and break-even prompts (9–12)

**Prompt 9. Break-even point.**

> Fixed costs per month: [amount] soums. Average check: [amount]. Variable cost share: [%]. Calculate the break-even point with the formula: how many checks per month and per day.

Check: formula is fixed costs ÷ (average check − variable cost per check). The calculation is in the example below.

**Prompt 10. Price scenarios.**

> Current price [amount], [N] sales a month, cost [amount]. How does gross profit change if the price rises 5%, 10%, 15% and sales fall 3%, 8%, 15%? Give a table.

Check: the sales drop is an assumption; only a small test shows reality: [Price testing](/en/blog/price-test/).

**Prompt 11. Service price.**

> Service: [name]. Specialist time [hours], rate [amount] soums per hour, materials [amount], rent share [amount], target margin [%]. Calculate the minimum price and show the working.

Check: do not ask the AI to "find" competitor prices, look at the market yourself; methods are in [How to set prices](/en/blog/how-to-set-prices/).

**Prompt 12. The cost of a discount.**

> Margin [%]. If I give a [X]% discount, by what percent must sales grow to keep profit unchanged? Show the formula and the calculation.

Check: the result is very sensitive to margin; if the margin is wrong, so is the answer.

## Loan and debt prompts (13–15)

**Prompt 13. Comparing two offers.**

> Offer A: [amount] soums, [annual %], [term] months, annuity. Offer B: [amount], [%], [term], fee [%]. Calculate the monthly payment, total repayment and overpayment for both. Compare the effective cost.

Check: compare with the bank's schedule; the contract may hide extra charges.

**Prompt 14. Repayment order.**

> My debts: [name, balance, rate, minimum payment]. I have an extra [amount] soums a month. Compare two methods: highest rate first, smallest balance first. Which saves more interest?

Check: ask the bank whether early repayment carries a penalty.

**Prompt 15. Questions for the bank.**

> I want a loan of [amount] for [purpose]. Make a list of questions for the bank: effective rate, fees, insurance, early repayment.

Check: get the answers from the bank in writing.

## Budget and personal finance prompts (16–18)

**Prompt 16. Monthly budget.**

> My income is [amount] soums. Mandatory costs: [list]. Split the rest by the 50/30/20 rule and give 2 variants adapted to my family. Remind me this is not official advice.

Check: 50/30/20 is a general rule, adapt it to your family.

**Prompt 17. Emergency reserve.**

> My mandatory monthly costs are [amount]. How much is a 3-month and a 6-month reserve? If I save [amount] a month, how many months until I have it?

Check: simple division, verify it on a calculator.

**Prompt 18. Financial literacy trainer.**

> Explain [topic: interest, inflation, deposit] as if I were 12, then ask me 5 test questions and check my answers.

Check: deposit rates and tax rules change; check current terms with the bank or on soliq.uz.

## From Level Marketing's experience: working with numbers

Level Marketing is a marketing agency in Tashkent, 3 years old. Our team has more than 25 specialists (targeting, SMM, video, analytics), more than 30 brands trust us, we have run more than 200 projects and managed over $700,000 of ad budgets in Meta. Our practical rule for finance is simple: no number, no decision.

Every month we present the report to the client in person at their office, and our work follows 6 steps: brief and "point A", strategy (plan versus actual), content, launch, optimisation, report and "point B". In advertising we measure lead cost, but that figure alone is not enough: it must be read together with the selling price and margin. With a thin margin even a cheap lead will not make a profit.

That is why we suggest running prompts 9–12 before planning an ad budget: first the break-even point and the cost of a discount, then how much can be spent on advertising.

We keep the same order when we work with AI. Our own CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads that were not called. We also transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost. The conclusion: AI speeds up work and brings order, while checking and deciding stay with a human. As does the rule of answering a lead within 30 minutes.

| What is worth measuring | Which financial question it answers |
|---|---|
| Lead cost | What one enquiry costs |
| Conversion to sale | What share of enquiries turns into money |
| Margin | What is left from a sale |

If you want to review your number table and ad budget together, [request a free audit](/en/request/).

## Example: break-even for a small coffee bar (illustrative example)

The numbers below are an illustrative example, not data from a real company. Imagine a small coffee bar:

| Indicator | Value |
|---|---|
| Fixed costs per month (rent, salaries, utilities) | 18,000,000 soums |
| Average check | 85,000 soums |
| Variable cost share | 40% |
| Contribution of one check | 85,000 × 0.6 = 51,000 soums |
| Break-even point | 18,000,000 ÷ 51,000 ≈ 353 checks a month |
| Per day (30 days) | ≈ 12 checks |

AI gives this result with prompt 9 in a minute. Your job is to check whether "40%" is true. If coffee and milk got more expensive and the share becomes 45%, the break-even rises to 18,000,000 ÷ 46,750 ≈ 385 checks. One assumption makes a 32-check difference.

Loans work the same way. 60,000,000 soums for 24 months, annuity (illustrative). Offer A: 28% a year, payment ≈ 3,293,000, overpayment ≈ 19.04 million. Offer B: 26% a year plus a 2% fee (1.2 million), payment ≈ 3,232,000, overpayment ≈ 17.58 million + 1.2 million = 18.78 million. The difference is only ≈ 0.26 million soums: the lower rate catches the eye while the fee eats most of the advantage. AI shows this with prompt 13, but the real terms you get only from the bank.

## What not to give AI

- **Personal and commercial data.** Passport, card number, bank account, tax ID, client names and phones do not belong in a prompt; follow the rules in [AI and data privacy](/en/blog/ai-data-privacy/). Before pasting a table, replace clients with "Client 1, Client 2".
- **The final price and the loan decision.** AI calculates options, you choose and you are responsible.
- **Tax and law.** Rates and deadlines change, and AI may quote outdated ones. Check the current rule on soliq.uz and lex.uz; for complex cases see an accountant. Rules on personal data: [the law text](https://lex.uz/docs/4396419).
- **Investment advice.** To "which shares or crypto should I buy?" AI cannot answer reliably. This is not financial advice.
- **Invented facts.** A "rate" or "law article" without a source is probably invented: [AI hallucinations](/en/blog/ai-hallucinations/). More on what to keep human: [What not to delegate to AI](/en/blog/what-not-to-delegate-to-ai/).

## A 7-day start plan

1. **Day 1.** Put the last 3 months of expenses into one table (no names).
2. **Day 2.** Run prompt 5 and write down the 5 biggest items.
3. **Day 3.** Calculate your break-even with prompt 9 and confirm it on a calculator.
4. **Day 4.** Build the cash-flow table with prompt 1.
5. **Day 5.** Write commentary on last month's report with prompt 6 and fill in the causes yourself.
6. **Day 6.** Show the table to your accountant; if needed see [Prompts for accountants](/en/blog/prompts-for-accountants/).
7. **Day 7.** Save the prompts in a "Finance" folder and use the same table every month.

For keeping figures in spreadsheets, see [AI for Excel and Google Sheets](/en/blog/ai-for-spreadsheets/). The full direction for a finance department: [AI for finance managers](/en/blog/ai-for-finance-managers/).

## Questions and answers

### Can finance prompts be used for a personal budget?

Yes, for a budget, a reserve and debt calculations. But it is not official advice: do not enter personal data and check the result on a calculator.

### Does ChatGPT calculate a financial report correctly?

Sometimes it makes mistakes, especially in long tables. Ask for step-by-step calculation and recheck totals yourself or with an Excel formula.

### Which prompt is good for financial literacy?

Prompt 18: the concept, an explanation "as for a 12-year-old" and 5 test questions. It works well for interest, inflation and deposits, but check current rates with the bank.

### What data should an owner never give AI?

Account and card numbers, tax IDs, personal data and client lists. Replace numbers and names with placeholders.

## Conclusion

Finance prompts do not give you numbers, they give you order: a table, a comparison, formulas and a list of questions. The decision and the check stay with you. Marketing costs are counted the same way; to review your ad budget and lead cost together, ask Level Marketing for a free audit.

## More on this topic

- [AI for finance managers: P&L commentary, cash flow, prompts](/en/blog/ai-for-finance-managers/)
- [Prompts for accountants: 25 ready templates and checks](/en/blog/prompts-for-accountants/)
- [Cash flow statement: why profit is not money in the bank](/en/blog/cash-flow-statement/)
