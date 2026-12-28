---
title: AI budget planner: categories, formulas and 8 prompts
description: AI budget planner: sort bank-export expenses into categories, get spreadsheet formulas from AI, use monthly review prompts and a marketing plan-vs-actual example.
date: 2026-12-12
slug: ai-budget-planner
type: article
tags: budget, ai budget planner, spreadsheet formulas, expenses, marketing budget
key: byudjet-uchun-neyroset
rubric: biznes
---

An AI budget planner is a chat assistant that sorts your list of expenses into categories, writes spreadsheet formulas and explains the month's result. It does not calculate your money; it speeds up bookkeeping: the spreadsheet shows the final numbers and you make the decisions. Investment advice is not part of its job.

## AI for spreadsheets: which tool type fits which budget step

A budget is four jobs: collect data, sort into categories, calculate in a sheet, decide. Product names and plans change quickly, so this section lists tool types only.

| Step | Tool type | What a human still checks |
|---|---|---|
| Collect data | a statement from your banking app (as a table) or a notebook | every account and cash payment included, no duplicates |
| Clean up | spreadsheet, chat assistant | date and amount formats, plus and minus signs |
| Categorise | chat assistant | which expense goes to which category is your call |
| Calculate | spreadsheet formula (SUMIFS, SUM) | does the total match the bank balance |
| Analyse | chat assistant | do the conclusions match the numbers |
| Plan vs actual | spreadsheet | what the plan was based on |

The core rule: **the spreadsheet calculates, not the AI**. On long lists an AI can slip when adding. So ask it for a formula, not a finished sum. General spreadsheet techniques are in [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/).

## AI for a family budget: from a bank export to categories

The most common job is sorting a month of spending into categories. Steps:

1. **Download the monthly statement as a table (CSV or Excel).** A table is easier than a PDF.
2. **Remove sensitive parts.** Card number, full name, account number: delete those columns (see the privacy section).
3. **Keep three columns:** date, description, amount.
4. **Give your own category list,** otherwise the AI invents new names each time: groceries, transport, housing, phone and internet, education, health, entertainment, clothing, other.
5. **Ask for a table:** a category for every row.
6. **Review "other" by hand.** The AI dumps unclear rows there, and that is where forgotten subscriptions and odd charges show up.

Paste the result back into the sheet and check the total: the sum of categories must equal total spending. If it does not, the AI dropped a row or counted one twice.

## 8 ready-made budget prompts

Rules for good requests are in [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/), and 20 more finance templates are in [Finance prompts: 20 ready templates and a manual check](/en/blog/finance-prompts/). Here are eight specifically for budgets.

1. **Categories.** "Below is a list of this month's expenses (date, description, amount). Assign each row exactly one category from this list: [list]. If unclear, write 'check'. Output a table: date, description, amount, category. Do not skip any row."
2. **Sheet structure.** "Design the structure of a family-budget spreadsheet: sheets 'Income', 'Expenses', 'Month summary'. Describe the columns and the purpose of each sheet."
3. **Total by category.** "On the 'Expenses' sheet: A is date, B is category, C is amount. On 'Month summary' write a formula that gives the monthly total for each category. Explain it for Google Sheets and Excel."
4. **Balance.** "Write a formula for the end-of-month balance from income and expenses and tell me how to check it."
5. **Plan vs actual.** "Here is a plan-vs-actual table: [table]. Which category has the biggest deviation? Write a formula for percentage deviation and give 3 likely causes."
6. **Monthly review.** "Here are this month's expenses by category: [table]. Write 3 observations: what grew, what fell, what was one-off. Give no advice, observations only."
7. **Saving options.** "To save [___] soums a month, suggest 3 options in the [___] category. Write the downside of each."
8. **Small business.** "Monthly budget table for a small shop: income (sales, other), fixed costs (rent, salaries, utilities), variable costs (purchases, advertising). Write the formulas that calculate profit."

A note on prompt eight: the AI cannot answer "which expenses are necessary". It does not know your family or your business.

## AI for Excel formulas: how to get a working formula

When asking for a formula, describe how the sheet looks, not just what you need: column letters, the first row, an example result. Then the formula fits your sheet.

| Task | Sample formula | Note |
|---|---|---|
| Monthly total by category | `=SUMIFS(C:C;B:B;"Transport")` | "Transport" is the category name and must match exactly |
| Category by keyword | `=IF(ISNUMBER(SEARCH("taxi";B2));"Transport";"Other")` | for simple rules; for complex ones an AI is better |
| Deviation from plan, % | `=(actual-plan)/plan` | errors when the plan is 0: wrap in IFERROR |
| Total spending | `=SUM(C2:C500)` | compare with the bank balance |

In some locale settings arguments are separated by a comma instead of a semicolon: if a formula errors, try the other separator. Test an AI-written formula by hand on 3 or 4 rows before applying it to the whole sheet.

## From Level Marketing's experience: an ad budget is calculated from the cost per lead

We work with advertising budgets every day: Level Marketing is a marketing agency in Tashkent with more than 200 projects and more than $700,000 of budgets managed in Meta accounts. That taught us to write a budget with a formula, not by feel.

Average lead cost across our ad accounts (lead-form ads, period up to November 2026; these are ad numbers, not sales):

| Niche | Average cost per lead |
|---|---|
| Electronics and tool stores | $0.39 |
| Clinics and medicine | $0.49 |
| Education | $1.59 |
| B2B and production | $1.89 |
| Real estate and construction | $2.02 |
| Furniture and interior | $4.39 |

What follows for your calculation:

- **Start the budget from the goal.** Number of customers needed ÷ share of leads that become customers × cost per lead. A niche average is only a starting point: your own figures settle after a month or two.
- **Tashkent and the whole country cost differently.** In our accounts, a lead for Tashkent alone is more expensive in many niches (for example courses $1.58 versus $0.55). Give geography its own line in the calculation.
- **Compare plan and actual every month.** The second step of our process is strategy, where plan and actual sit in one table; once a month we present the report to the client in person at their office. Your sheet should also have three columns: plan, actual, deviation.
- **A lead is not a sale.** A cheap lead can be useless. Judge the budget by customers and the CRM stage, not by lead count.

On splitting a budget across channels: [Budget allocation by channel: core, tests and the marginal rule](/en/blog/budget-allocation-by-channel/). If you want to go through your ad budget and enquiries together, [leave a request for a free audit](/en/request/).

## Worked example 1: a family budget for one month (illustrative example)

An illustrative example, not real figures. A family's income is 9,000,000 soums a month. The bank statement has 74 expense rows. The result of categorising:

| Category | Amount, soums | Share of income |
|---|---|---|
| Groceries | 2,700,000 | 30% |
| Housing and utilities | 2,000,000 | 22% |
| Transport | 900,000 | 10% |
| Phone and internet | 250,000 | 3% |
| Education | 1,000,000 | 11% |
| Health | 300,000 | 3% |
| Other (to check) | 1,100,000 | 12% |
| Total spending | 8,250,000 | 92% |
| Balance | 750,000 | 8% |

"Other" is 12%: too much, which means unclear rows are hiding in it. Reviewed by hand, it might turn out that, say, 450,000 soums are online subscriptions and 300,000 are cash withdrawals (also illustrative). Then "other" falls to about 4% and the budget shows the real picture. Illustrative time: 2 hours by hand, about 30 minutes with AI and formulas, of which 15 minutes go on reviewing "other".

## Worked example 2: a marketing budget, plan vs actual (illustrative example)

Illustrative example. A small company wants 20 new customers a month. The share of leads that become customers is assumed at about 10%, cost per lead $2 (all illustrative). Rate: 1 dollar = 12,500 soums (illustrative; use your own).

| Calculation | Result |
|---|---|
| Leads needed: 20 ÷ 0.10 | 200 leads |
| Ad budget: 200 × $2 | $400 ≈ 5,000,000 soums |
| Daily budget in the plan | ≈ 167,000 soums |

Actual at month end: 4,600,000 soums spent, 150 leads, 12 customers. The calculation:

| Metric | Plan | Actual | Deviation |
|---|---|---|---|
| Spend | 5,000,000 | 4,600,000 | −8% |
| Leads | 200 | 150 | −25% |
| Cost per lead | 25,000 soums | 30,667 soums | +23% |
| Customers | 20 | 12 | −40% |

You can give this table to an AI and ask for "3 hypotheses for the deviation": ad copy, audience or reply speed. Testing the hypotheses is your job. On reading ad reports: [Analysing ad reports with AI: anomalies, CPL and decisions](/en/blog/ai-ad-report-analysis/). On percent of revenue versus goal-based calculation: [How to plan a marketing budget: share of revenue vs goal-based](/en/blog/planning-a-marketing-budget/).

## What AI gets wrong in budgeting

- **It slips in arithmetic.** Adding long lists is not its strength. Check totals with a formula and the bank balance.
- **It loses or duplicates rows.** After categorising, compare the row counts.
- **It "guesses" unclear payments.** A description like "Payment 4455" it will confidently call "groceries". Ask for a "check" group.
- **It ignores system settings.** Comma or semicolon, local or English function names: if it errors, tell the AI your setting.
- **It invents facts.** A tax rate, bank interest, a law or an exchange rate in its answer may be outdated or wrong: [AI hallucinations: why AI invents facts and how to check them](/en/blog/ai-hallucinations/). For taxes and accounting, use the official source or ask an accountant.
- **It gives no investment advice.** An answer to "where should I invest" is not a personal financial recommendation. Take such decisions with a licensed professional.

On what not to hand to AI at all: [What not to delegate to AI: 7 costly business mistakes](/en/blog/what-not-to-delegate-to-ai/).

## Privacy: how to send bank data to a chatbot

A bank statement is one of the most sensitive documents. Rules:

- Delete columns with card number, account number, passport and personal ID, phone and full name.
- Replace counterparty names with codes ("Supplier A").
- Passwords, SMS codes and a card's CVV never go into a chat.
- Where possible, send no data at all: give only the sheet structure and 5 sample rows, then apply the formula to the full list yourself.
- For business data, the company needs a rule: [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/).

Check the current personal-data requirements on the official site lex.uz.

## When to hire a specialist

If the budget involves taxes, loans, a company's financial statements or investment decisions, you need an accountant or a financial adviser. AI speeds up counting but takes no responsibility. For a marketing budget, reviewing plan and actual together is useful: that is an agency's daily work.

## Questions and answers

### Which AI is best for keeping a budget?

There is no single best one: most people use a general chat assistant together with a spreadsheet. Products and plans change fast, so before choosing, check current terms on the official site and whether the service works from Uzbekistan.

### Can AI write an Excel formula?

Yes, if you name the column letters and give an example. Test the formula on 3 or 4 rows and mind the argument separator (comma or semicolon).

### Can I upload a bank statement to an AI?

Not in full. Remove card and account numbers, names and phones, and keep date, description and amount.

### Does AI make budget decisions?

No. It sorts into categories, writes formulas and makes observations. Decisions and responsibility for investments stay with you.

## Conclusion

AI speeds up cleaning, categorising and formulas in a budget, but the spreadsheet calculates and you decide. To review the plan-vs-actual gap in your marketing budget together, Level Marketing runs a free audit: [/en/request/](/en/request/).

## More on this topic

- [How to plan a marketing budget: share of revenue vs goal-based](/en/blog/planning-a-marketing-budget/)
- [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/)
- [Finance prompts: 20 ready templates and a manual check](/en/blog/finance-prompts/)
