---
title: Copilot in Excel: which plan, languages and 3 business tasks
description: Which Microsoft 365 plan Copilot in Excel needs, how it handles non-English prompts, three owner tasks with prompts, and a checklist of errors to verify.
date: 2026-12-11
slug: copilot-in-excel-for-business
type: article
tags: Copilot, Excel, Microsoft 365, AI, sales analysis
key: excel-copilot-biznes-uchun
rubric: biznes
---

Microsoft Copilot in Excel is an AI assistant built into the spreadsheet itself: it answers questions about your data, writes formulas and builds charts. As of December 2026, Microsoft says it works with Microsoft 365 Personal or Family (with an AI credits plan), Microsoft 365 Premium, and a commercial Copilot subscription. There is no separate app to download.

## Which plan does Copilot in Excel work on

Copilot is not a standalone product but a button inside the Excel you already have. Microsoft's [official Copilot in Excel FAQ](https://support.microsoft.com/en-us/excel/frequently-asked-questions-about-copilot-in-excel) lists these subscriptions:

| Subscription | Copilot in Excel |
|---|---|
| Microsoft 365 Personal / Family + AI credits | works |
| Microsoft 365 Premium | works, with a model switcher |
| Commercial Microsoft 365 Copilot | works, with a model switcher |
| Business Microsoft 365 / Office 365 plans eligible for Copilot Chat | possible, depends on the organisation's settings |

Prices differ by country and currency, so we give no figures: check the current price on microsoft.com for your region. An important caveat: whether you can buy and pay for Microsoft 365 from Uzbekistan is unclear. Check Microsoft's page and your payment method; we do not promise it will work.

By platform: Excel for Windows, Mac and the web have edit, plan and chat modes; iPhone and Android mostly have chat. For Copilot to edit formulas, Excel's calculation option must be set to Automatic.

## Copilot in Excel download, online and free

People often search "microsoft copilot for excel download" and "free download". There is no separate file: Copilot appears as a button on the ribbon, in Excel for the web and in the desktop app, if your subscription includes it.

Be wary of "Copilot for Excel installers" from unknown sites: these are usually malware or fakes. The only official route is a Microsoft account and a suitable subscription.

File requirements: a modern format (.xlsx, .xlsm, .xlsb); Strict Open XML is not supported. Earlier, Copilot only worked with files stored in OneDrive or SharePoint with AutoSave on. That may have changed in newer versions, so test it in your own account.

## Does Copilot in Excel work in Russian or Uzbek

Microsoft says Copilot understands many languages but was trained mostly on English sources, so prompts and data in other languages may give weaker results. Whether Uzbek is on Microsoft's official list of supported languages, check on that list yourself; we do not claim it.

In practice: write the prompt in English or Russian and keep column names short and clear ("Date", "Manager", "Amount"). Always verify the result.

## Data first: a table must be a table

Copilot reads clear structure better than scattered cells. Rules:

- headers in the first row, one type of value per column;
- no merged cells, no empty rows or columns inside the data;
- turn the range into a Table with Ctrl+T;
- dates formatted as dates, amounts as numbers, not text.

Microsoft's page does not state a separate table requirement, but in practice the cleaner the data, the more accurate the answer. Test this on your own file.

## Task 1: sales analysis (illustrative example)

The most useful job for an owner: answer "what happened this month" in two minutes. Suppose the sheet holds 600 sales: Date, Manager, Product, Amount.

A sample prompt:

> From this table show total sales by manager for the month, the average ticket and the change against the previous month. Name the 3 weakest products separately.

An illustrative result: Manager A, 148 million soums (120 million the month before); Manager B, 96 million (110 million). Copilot gives you a table and two or three sentences of conclusion. You still do one check: compare the grand total with a plain `=SUM()`. If they differ, Copilot skipped some rows.

Follow-up questions: "On which days did sales drop sharply?", "Are there duplicates?". Ready-made spreadsheet prompts are in [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/); we do not repeat them here.

## Task 2: a formula from a description

Handy for an accountant or a head of sales. Instead of nested IF and VLOOKUP you describe the job in words:

> Column E has the amount, column B the manager. Write a formula that sums amounts above 5 million soums for manager "Aziza" and explain it.

Copilot usually returns something like `=SUMIFS(E:E, B:B, "Aziza", E:E, ">5000000")` and offers to insert it in a new column. Note that depending on regional settings the argument separator may be a semicolon, and function names depend on Excel's language. Test the formula manually on 2–3 rows.

The main value is the explanation. You open an old file whose formulas were written by someone who left, and ask "what does this formula do". Do not take the answer on faith: check it on one test row.

## Task 3: a chart and quick visualisation

> Build a column chart of sales by month and highlight the strongest month.

Copilot will add a chart or a PivotTable. For a presentation you will still polish the look: axis labels, colours, order. Check that the chart covers the whole period; sometimes the last rows fall out.

## From Level Marketing's experience: how we treat AI when numbers matter

Level Marketing is a marketing agency in Tashkent, three years old: 25+ specialists, more than 200 projects, over $700,000 of ad budgets managed in Meta accounts. We present a report to every client in person in their office each month, so we are used to answering for every number in a table.

From that comes our rule: AI reads a table fast, but meaning is a human job. Across our ad accounts, the average cost of a lead depends heavily on the niche (these are ad numbers, not sales):

| Niche | Average cost per lead |
|---|---|
| Clinics and medicine | $0.49 |
| Electronics and tools stores | $0.39 |
| Education | $1.59 |
| Furniture and interior | $4.39 |

If you ask Copilot for the "average cost per lead" and it blends all niches into one average, the number means nothing. That is why the numbers above are shown per niche, and we look at Tashkent and the regions separately (e.g. education: Tashkent $1.27, regions $2.13). Ask the AI for the same: "group and show separately".

The second rule: hand calculation and cleanup to AI, keep conclusions and decisions with people. Our own CRM also has an AI assistant: it checks the quality of sales calls and reminds the team about leads without a call, but the team makes the decision. If you want to go through your spreadsheets and ad report with us, [leave a request for a free audit](/en/request/).

## Agent mode and the model switcher

"Microsoft copilot excel agent mode" is a frequent search. On Microsoft's Excel page we did not find a separate description of a mode with that name: it lists Edit, Plan and Chat modes. Whether an "agentic" mode exists and what it is called may differ in your account, so open the Copilot pane in Excel and look yourself. The model switcher is only available with commercial Copilot and Microsoft 365 Premium, and to use Claude in enterprise accounts an administrator must enable Anthropic as a Microsoft sub-processor.

## 7 Copilot mistakes in Excel: a checklist

| Mistake | How to check |
|---|---|
| Numbers stored as text | Set the format to Number and repeat the prompt |
| Merged cells | Unmerge and keep the header in one row |
| Some rows not counted | Compare the grand total with `=SUM()` |
| Wrong period | Look at the first and last date on the chart |
| Confidential data | Remove phones and salaries, or read the plan's terms |
| A formula right in one column, wrong in another | Recalculate 3 random rows by hand |
| Copilot guessed | Write: "use only the table data, do not assume" |

On privacy: in commercial Copilot, data stays under the organisation's protection, but personal subscriptions may have different terms. Before loading a client list or salaries, read the plan's terms. General rules: [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/).

## Is it free, and why "it does not work"

The Copilot button may be visible even in free Excel, but full functionality needs one of the subscriptions above. Most "Copilot in Excel not working" complaints on forums come down to three causes: the plan does not qualify, the file is in an old format, or calculation is set to manual. Microsoft's pages also change: older articles mention "Copilot Pro", while plans have since been reorganised. Go by the latest official page.

## Who it suits and who it does not

- **Suits:** Microsoft 365 is already paid for, tables are big, staff do not know formulas.
- **Does not suit:** you only work in Google Sheets (different tools there); your data is confidential and the plan's terms are unclear; you spend 10 minutes a day in Excel.
- **Alternative:** upload the table without confidential data to ChatGPT or Claude and give the same prompts; for a comparison see [AI tools comparison for business: which tool for which task](/en/blog/ai-tools-comparison/). All Microsoft options: [Microsoft Copilot for business: Word, Excel, Outlook and Teams](/en/blog/microsoft-copilot-for-business/).

## Questions and answers

### Is Copilot in Excel free?

Full functionality needs Microsoft 365 Personal/Family (with AI credits), Premium or commercial Copilot. Check current terms on Microsoft's site.

### Does Copilot understand prompts in Russian or Uzbek?

Microsoft claims support for many languages, but training was mostly in English. Test it on your file; if in doubt, write the prompt in English.

### Must the file be in OneDrive?

Earlier, yes, with AutoSave on. Newer versions may have changed the requirement; test it in your account.

### Can I load a cash report?

Read your plan's data policy and remove personal data: phones, passport numbers, salaries.

## Conclusion

Copilot does not replace Excel, but it speeds up "how do I write this formula" and "what happened this month". The order is: a clean table, a clear prompt, a check of the total with `SUM`. If you want to review sales and advertising together, ask Level Marketing for a free audit.

## More on this topic

- [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/)
- [Microsoft Copilot for business: Word, Excel, Outlook and Teams](/en/blog/microsoft-copilot-for-business/)
- [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/)
