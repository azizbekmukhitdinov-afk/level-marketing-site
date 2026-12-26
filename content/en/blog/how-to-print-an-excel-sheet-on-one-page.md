---
title: How to print an Excel sheet on one page
description: How to print an Excel sheet on one page: Scale to Fit, landscape orientation, print area, repeating header rows and a worked price list example.
date: 2026-12-27
slug: how-to-print-an-excel-sheet-on-one-page
type: article
tags: excel, printing, page setup, price list
key: excel-jadvalni-bir-sahifaga-sigdirib-chop-etish
rubric: biznes
cohort: biz3
---

To print an Excel sheet on one page, open Page Layout and set both Width and Height in the Scale to Fit group to 1 page, then check the preview with Ctrl+P. With many columns, switch to landscape. With many rows, fit only the width so the text stays readable.

## Scale to Fit: the quickest way

The Page Layout tab holds two drop-downs. According to [Microsoft's scaling guide](https://support.microsoft.com/en-us/excel/scale-a-worksheet), Width 1 page with Height Automatic puts all columns across one page while rows continue onto further pages. Set Height to 1 page too and the whole table shrinks onto a single sheet.

The Scale box shows how hard it is being squeezed. If the number is very low, the printout becomes unreadable and two pages are the better choice.

## Page Setup: an exact number of pages

Open the small launcher in the corner of the Scale to Fit group. On the Page tab choose Fit to and enter 1 page wide by 1 tall. A long report can be 1 wide by 3 tall. Two things to remember: manual page breaks are ignored in this mode, and a small table is not stretched to fill the sheet. To enlarge it, type a value above 100% under Adjust to.

Excel for the web does not offer this option ([Microsoft: Fit to one page](https://support.microsoft.com/en-us/excel/fit-to-one-page-in-excel)), so open the file in the desktop app.

## Free up space first

| Problem | Action | Result |
|---|---|---|
| Wide columns | Wrap Text and narrow them | Less width |
| Unneeded columns | Right-click > Hide | Not printed |
| Portrait page too narrow | Orientation > Landscape | More columns fit |
| Large margins | Margins > Narrow | Bigger working area |
| Blank pages appear | Print Area > Set Print Area | Only the range you need |

## Repeat the header on every page

On a multi-page printout the column names vanish after page one. Under Page Layout > Print Titles, enter $1:$1 in "Rows to repeat at top". Page numbers go in the Header/Footer tab of Page Setup. View > Page Break Preview shows where the breaks fall, and you can drag the blue lines.

## From Level Marketing's experience: what stays on the report page

Level Marketing is a three-year-old marketing agency in Tashkent with 25+ specialists. We present the monthly report in person at the client's office, so we value a table that fits one page and can be read without leafing through it.

What should stay? Spend, number of leads, cost per lead and the change on last month. A niche reference point helps: across our ad accounts a lead-form lead averages 0.49 dollars in medicine and 1.59 in education. Move the ad-by-ad detail to an appendix sheet.

Our advice is to end the page with one line of conclusion and one decision for next month. If you want to go through your numbers together, [request a free audit](/en/request/).

## Example: a seven-column price list

In this illustrative case A1:G120 holds code, name, size, colour, wholesale price, retail price and stock. On a portrait page the last two columns spill onto page two. Do this:

1. Orientation > Landscape.
2. Margins > Narrow.
3. Width 1 page, Height Automatic.
4. Print Titles > $1:$1.
5. Press Ctrl+P, check and print.

The columns now fit across, and the 119 product rows run over several pages with the header repeated. To send it to a customer, save as PDF through Save As so the layout survives on another computer. For one product group only, [filter the list first](/en/blog/how-to-filter-and-sort-data-in-excel/): hidden rows are not printed.

## Check before printing

The Ctrl+P preview shows what will reach the paper. Look at the page count, make sure no edge column is cut off and that the date and total row are there. Colour marks may disappear on a black and white printer, so write important statuses in words as well. Print settings are saved with the file, so next time you only update the data.

## Grid lines and readability

Grid lines do not print by default. You can switch them on under Page Layout in the Sheet Options group, but plain cell borders around the table alone look tidier. Right-align numbers and check column widths: hash signs instead of a sum mean the column is too narrow, and that is what will appear on paper. Keep the header shading light, since dark fills waste toner and read badly in black and white.

If the report page carries a graphic, first [pick the right chart type](/en/blog/how-to-make-a-chart-in-excel/).

## Questions and answers

### Why does Excel print blank pages?

A stray space or formatting sits far from your table. Set a print area or delete the extra rows and columns.

### Can I print only a selection?

Yes. Select the range, press Ctrl+P and choose Print Selection in the settings.

### Can two sheets share one page?

Fit to works sheet by sheet. Move both tables to one sheet, or pick two pages per sheet in your printer settings.

### How do I centre the table?

In Page Setup, on the Margins tab, tick Center on page horizontally.

## Conclusion

Hide what you do not need, set orientation and margins, then scale. Do not force a long table onto one sheet: fitting the width and repeating the header reads better.

## More on this topic

- [How to filter and sort data in Excel: steps and formulas](/en/blog/how-to-filter-and-sort-data-in-excel/)
- [How to make a chart in Excel: pick the type, step by step](/en/blog/how-to-make-a-chart-in-excel/)
- [Excel vs Google Sheets: which one for business](/en/blog/excel-vs-google-sheets/)
