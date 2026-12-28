---
title: Why is Excel so slow and how to fix it
description: Why is Excel so slow and how to fix it: find the cause, remove excess formatting and volatile formulas, try the .xlsb format and verify your totals.
date: 2026-12-27
slug: why-is-excel-so-slow-and-how-to-fix
type: article
tags: excel, slow, performance, formulas
key: excel-fayl-juda-sekin-ochilsa-nima-qilish-kerak
rubric: biznes
cohort: biz3
---

Excel is usually slow on a large file for four reasons: formatting that stretches far beyond the data, formulas recalculated after every action, links to other workbooks and heavy images. Save a copy first, then check these. Manual calculation and the .xlsb format give quick temporary relief.

## Find the cause in five minutes

Press Ctrl+End on every sheet. If the cursor jumps thousands of rows below your data, Excel treats that empty area as used. Check the file size and number of sheets as well.

| Symptom | Likely cause | First step |
|---|---|---|
| Freezes after each entry | Volatile functions | Use less TODAY, NOW, OFFSET, INDIRECT |
| Opens slowly | External links, size | Replace links with values |
| Scrolls slowly | Conditional formatting, images | Clean rules, compress pictures |
| Ctrl+End goes far | Excess formatting | Delete empty rows and columns |
| Calculation never ends | Circular reference | Formulas > Error Checking |

## Remove excess formatting

Select the first row below your data, press Ctrl+Shift+Down and delete the rows through the right-click menu. Do the same for columns, then save and reopen. Under Home > Conditional Formatting > Manage Rules, look for one rule duplicated dozens of times by copy and paste.

## Lighten the formulas

Microsoft's [calculation performance guide](https://learn.microsoft.com/en-us/office/vba/excel/concepts/excel-performance/excel-improving-calculation-performance) notes that volatile functions such as RAND, NOW, TODAY, OFFSET, INDIRECT and CELL run at every recalculation. Practical steps:

- keep =TODAY() in one cell and refer to it;
- turn closed past months into values with Paste Special;
- use an exact range or a table instead of whole columns like A:A;
- do not repeat the same lookup in every column, use a helper column.

Links between workbooks also [slow things down and break](https://learn.microsoft.com/en-us/office/vba/excel/concepts/excel-performance/excel-tips-for-optimizing-performance-obstructions). Find them under Data > Workbook Links (Edit Links in older versions).

## Temporary mode and file format

Formulas > Calculation Options > Manual means Excel calculates only on F9. Switch back to Automatic afterwards, or you may send a report with stale numbers. Saving as Excel Binary Workbook (.xlsb) often makes a large file smaller and faster. If Excel will not start, run `excel /safe` from Win+R to load it without add-ins.

## From Level Marketing's experience: where data should live

Level Marketing is a marketing agency in Tashkent, three years old, with more than 200 projects behind it. A single workbook collecting leads, ad spend and sales for years will get heavy. We have our own CRM, and its AI assistant reminds the team about leads with no call.

Volume grows quickly. In our ad accounts a medicine lead from a Meta lead form averages 0.49 dollars, so even a small budget produces many rows a month. We advise keeping raw enquiries in a CRM or a separate file and only monthly summaries in the report workbook.

To sort out how you track enquiries, [request a free audit](/en/request/).

A light report file is also easier to open and discuss: the owner reads a summary instead of waiting for thousands of rows to load.

## Check after cleaning

Compare three totals in the old and new files: revenue, order count and balance. A difference means something was lost while converting or deleting. Note the new size and opening time.

For large data sets [Power Query](/en/blog/what-is-power-query-and-how-to-use-it/) connects to sources and loads only the result to the sheet.

## Lighter lookups

A common cause is the same lookup repeated on thousands of rows, such as three VLOOKUPs for one product's price, name and category. Find the position once with =MATCH(B2,Prices!$A$2:$A$2000,0) and then pull values with =INDEX(Prices!$B$2:$B$2000,G2). Give SUMIFS exact ranges, and replace heavy SUMPRODUCT formulas with a helper column where you can.

## Split the file by year

Move old rows as values into an "Archive_2025" workbook, keep only the current year and a summary of the last one, and compare totals before deleting. Do not link the archive with live formulas, or the slowness returns.

## When the file is not to blame

Copy the workbook to the local disk and open it. If it is fast there, the network folder or cloud sync is the cause. If even a blank workbook starts slowly, check add-ins, antivirus scanning and free disk space. Time the opening before and after each change so you know what actually helped.

If Excel closes during the clean-up, try to [recover the unsaved workbook](/en/blog/how-to-recover-an-unsaved-excel-file/).

## Questions and answers

### Does moving to a new workbook help?

Often it does: copying only the needed range leaves hidden formatting and stray names behind.

### Should I install a speed-up tool?

No. Avoid unknown utilities and do not upload work files to unfamiliar websites.

### Do I need a new computer?

Clean the file first. The 32-bit Excel can run out of memory on very large workbooks, so check for the 64-bit version.

### What about pictures?

Select one, choose Picture Format > Compress Pictures, or keep photos in a folder and store links.

## Conclusion

Copy the file, press Ctrl+End, clean formatting and volatile formulas, and use .xlsb if needed. Separate raw data from reporting and the slowness stays away.

## More on this topic

- [How to recover an unsaved Excel file](/en/blog/how-to-recover-an-unsaved-excel-file/)
- [Excel vs Google Sheets: which one for business](/en/blog/excel-vs-google-sheets/)
- [What is Power Query and how to use it in Excel](/en/blog/what-is-power-query-and-how-to-use-it/)
