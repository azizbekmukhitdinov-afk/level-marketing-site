---
title: How to create a drop down list in Excel step by step
description: Create a drop-down list in Excel and Google Sheets with data validation: the steps, a ready lead-status list, updating it and common issues.
date: 2026-12-27
slug: how-to-create-a-drop-down-list-in-excel
type: article
tags: excel, drop down list, data validation, google sheets
key: excel-da-ochiladigan-royxat-yasash
rubric: biznes
cohort: biz3
---

To create a drop-down list in Excel, select the cells, open Data and then Data Validation, choose List under Allow and point the Source box at the range holding your options. An arrow appears in the cell, so people pick a ready value instead of typing it. This keeps spelling consistent and makes later counting reliable.

## Steps to create the list

First type the options on a separate sheet, then connect them to the cells.

1. On a sheet called “Lists”, enter the options in A2:A6.
2. Turn the list into a table: click any cell in it and press Ctrl+T.
3. On the main sheet select the target cells, for example D2:D500.
4. Data → Data Validation → Settings tab: set Allow to List.
5. Choose the range in Source and keep In-cell dropdown checked.

A very short list can be typed straight into Source, such as `Yes,No`; some regional settings expect a semicolon. The steps are also on the [Microsoft support page](https://support.microsoft.com/en-us/excel/get-started/create-a-drop-down-list).

## Ready example: lead statuses

This set is a starting point for a small sales team. Copy it and adjust.

| Status | When to set it | Next step |
|---|---|---|
| New | enquiry arrived | call |
| No answer | nobody picked up | call again |
| Interested | price and terms given | send an offer |
| Sold | payment received | deliver |
| Declined | will not buy | record the reason |

With the status in column D, `=COUNTIF(D2:D500,"Sold")` counts sales. Without a list you end up with “sold”, “Sold it” and “ok” mixed together, and the report falls apart.

## Adding an option later

If the options sit inside an Excel table (Ctrl+T), a new row at the bottom shows up in every linked list automatically. With a plain range you have to reopen Data Validation and extend the source. To apply a change to all cells that share the rule, tick the matching box in that window.

## From Level Marketing's experience: why status names must match

We are a marketing agency in Tashkent and run projects in six steps: point A, strategy, content, launch, optimisation and a report at point B. Comparing plan with actual in that report needs the outcome of each enquiry to be written down.

An ad account shows cost only up to the enquiry: across our accounts a lead-form lead in real estate and construction averages $2.02. What happened next is known only from the status a manager sets. We suggest a second drop-down for the reason of refusal (price, timing, location, bought elsewhere). After a month the most frequent reason tells you what to change in the ad text.

An example from that niche is the [Global Avenue case](/en/blog/case-global-avenue/). To review your path from enquiry to deal, [ask for a free audit](/en/request/).

Another tip: if you add an “Other” option, open a note column next to it. When “Other” becomes frequent within a month, a status is missing from the list.

Review the status list monthly and remove unused items.

Tell the team before renaming statuses.

## Drop-down list in Google Sheets

Select the cells and choose Insert → Dropdown, or Data → Data validation → Add rule. The criteria can be items you type or values from a range. You can give each option a colour, which makes statuses easy to scan. A value outside the list is rejected by default; to accept it with a warning, change the setting under Advanced options. See the [Google help page](https://support.google.com/docs/answer/186103?hl=en).

## Common problems

If Data Validation is greyed out, the sheet may be protected or shared, so check the [protection settings](/en/blog/how-to-protect-an-excel-sheet-with-a-password/) first. Pasting a value from elsewhere can bypass the check, so filter the column from time to time. Do not include the header in the source range, or the word “Status” becomes an option too.

## Two dependent lists

If the first list picks a region and the second should show only its branches, build a dependent list. The simplest way uses named ranges: name the branch list for Tashkent “Tashkent” in the name box, do the same for Samarkand and Bukhara, put the region drop-down in A2 and enter `=INDIRECT(A2)` as the source for B2. Names cannot contain spaces. An old value in B2 does not clear itself when the region changes, so check for that.

## A daily summary by status

Because statuses are spelled the same way, a report takes only a few formulas. List the statuses in column F and add `=COUNTIF($D$2:$D$500,F2)` beside them. An illustrative day: New 14, No answer 9, Interested 11, Sold 4, Declined 6. A high number of unanswered calls suggests trying a different time.

## Hide the list sheet

Hiding or protecting the “Lists” sheet stops accidental edits: right-click its tab and choose Hide, and use Unhide to bring it back.

## Writing good options

Options should not overlap and each should mean one thing. If “Interested”, “Thinking” and “Later” mean the same, every manager chooses differently and the report loses its meaning. Let each status suggest the next action, keep final statuses apart from intermediate ones and order them as the work flows. Old entries do not change by themselves, so after renaming update them with Ctrl+H.

## How to see that the list works

After two weeks count blank status cells with `=COUNTBLANK(D2:D500)` over the filled rows. Many blanks mean the list is awkward or forgotten. One status holding almost everything is too broad and should be split.

## Questions and answers

### How do I remove a drop-down list?

Select the cells and click Clear All in the Data Validation window.

### Can I write my own error message?

Yes, set a title and message on the Error Alert tab.

### Can the colour change with the status?

In Excel use [conditional formatting](/en/blog/excel-conditional-formatting-for-due-dates/).

### Does it work on a phone?

You can pick from an existing list in mobile apps; setting it up is easier on a computer.

## Summary

Keep options on their own sheet, make them a table and stay within five to seven statuses. If the sheet is ready to become a CRM, we can discuss it in a [free audit](/en/request/).

## More on this topic

- [Excel conditional formatting for due dates](/en/blog/excel-conditional-formatting-for-due-dates/)
- [How to use COUNTIF in Excel to count duplicates](/en/blog/how-to-use-countif-in-excel/)
- [CRM template in Google Sheets: columns, formulas, routine](/en/blog/crm-template-in-google-sheets/)
