---
title: How to combine text from cells in Excel: 5 ways
description: How to combine text from cells in Excel with &, TEXTJOIN and CONCAT, keep number and date formats with TEXT, or use Flash Fill. With a message example.
date: 2026-12-27
slug: how-to-combine-text-from-cells-in-excel
type: article
tags: excel, combine text, textjoin, formulas
key: excel-da-katakchalarni-birlashtirib-matn-qoshish
rubric: biznes
cohort: biz3
---

To combine text from cells in Excel, the simplest way is the ampersand: =A2&" "&B2 joins two cells with a space. For many cells with a separator, use TEXTJOIN. The Merge Cells button does something else: it changes the grid and keeps only one value, so it does not join text.

## Joining with &

Anything in quotes goes into the result as typed. An illustrative table (A1:D4):

| First name | Last name | Product | Amount |
|---|---|---|---|
| Dilnoza | Karimova | Sofa | 4200000 |
| Sardor | Aliyev | Table | 1350000 |
| Malika | Rahimova | Wardrobe | 3100000 |

- Full name: `=A2&" "&B2` → Dilnoza Karimova
- With a label: `="Client: "&A2&" "&B2`
- Two lines in one cell: `=A2&CHAR(10)&C2` with Wrap Text on

## TEXTJOIN and CONCAT

TEXTJOIN(delimiter, ignore_empty, range) puts one separator between all values: `=TEXTJOIN(", ",TRUE,C2:C4)` → "Sofa, Table, Wardrobe".

CONCAT also accepts a range but adds no separator: `=CONCAT(A2:B2)` → DilnozaKarimova. The older CONCATENATE works but needs each cell listed. See Microsoft on [combining text](https://support.microsoft.com/en-us/excel/get-started/combine-text-from-two-or-more-cells-into-one-cell-in-microsoft-excel) and the [CONCAT function](https://support.microsoft.com/en-us/excel/functions/concat-function). Russian and Uzbek regional settings usually expect semicolons instead of commas.

## Keep number and date formats

Joined numbers come out bare and dates turn into serial numbers. TEXT preserves the look:

- `=C2&" - "&TEXT(D2,"#,##0")&" soums"` → Sofa - 4,200,000 soums
- `="Date: "&TEXT(E2,"dd.mm.yyyy")`
- `=TEXT(F2,"0%")&" discount"`

## Flash Fill: no formula

Type the wanted result in the first row of the next column, then press Ctrl+E on the following one (Data > Flash Fill). Excel spots the pattern and fills the rest ([Flash Fill](https://support.microsoft.com/en-us/office/using-flash-fill-in-excel-3f9bcf1e-db93-4890-94a0-1578341f73f7)). The values are static and will not update.

## From Level Marketing's experience: one line per lead

Level Marketing is a marketing agency in Tashkent, three years old, with 30+ brands trusting us. A lead form export keeps name, phone and city in separate columns, while a sales manager wants one clear line: who, where from, asking about what.

A helper column such as `=A2&", "&B2&", "&C2` can be pasted straight into the team chat. Our standard is to answer a lead within 30 minutes, and fiddling with cells eats into that. In our ad accounts a furniture and interior lead-form lead averages 4.39 dollars, so a lost enquiry is a noticeable loss.

Our advice: store phone numbers as text so Excel does not alter them. To find where enquiries get lost, [request a free audit](/en/request/).

## Example: a ready message to a customer

To keep managers consistent, put this in E2:

`="Hello "&A2&"! Your "&C2&" order totals "&TEXT(D2,"#,##0")&" soums. Could you confirm a delivery day?"`

Result: "Hello Dilnoza! Your Sofa order totals 4,200,000 soums. Could you confirm a delivery day?" Fill it down and copy the texts. Glance over the names before sending, since exports contain nicknames and stray symbols.

## The reverse task: splitting text

To split "Karimova Dilnoza", use Data > Text to Columns with Space as delimiter. Microsoft 365 and Excel 2024 also offer TEXTBEFORE and TEXTAFTER: `=TEXTBEFORE(A2," ")`.

## Which method to pick

| Situation | Method |
|---|---|
| Two or three cells | & |
| Many cells, comma separated | TEXTJOIN |
| One-off clean-up | Flash Fill |
| Old Excel | & or CONCATENATE |
| Centred heading | Center Across Selection |

Merging keeps only the upper-left value and breaks sorting. Avoid it in lists: [filtering and sorting](/en/blog/how-to-filter-and-sort-data-in-excel/) need each value in its own cell.

## Product codes and file names

A code can be built from parts: =UPPER(LEFT(C2,3))&"-"&TEXT(ROW()-1,"000") gives "SOF-001". LEFT takes the first letters, UPPER capitalises and TEXT pads the number. Sorting changes ROW, so paste finished codes as values.

## Empty cells

If middle names are missing in some rows, joining with & leaves double spaces. TEXTJOIN solves it: =TEXTJOIN(" ",TRUE,A2:C2). In older versions use =TRIM(A2&" "&B2&" "&C2). For conditional text add IF: =A2&", "&IF(D2>3000000,"large order","standard order"), which tells a manager whom to call first.

## Clickable links

Joining can also build links. With a phone number in digits in D2, =HYPERLINK("tel:+"&D2,"Call") creates a call link (it opens only if the device has a calling app set up, so test one row first), and =A2&"_"&TEXT(B2,"yyyy-mm-dd") names files so they sort by date. A cell holds at most 32,767 characters, so split very long lists into groups.

If the text needs an amount spelled out, use the [numbers to words function](/en/blog/how-to-convert-numbers-to-words-in-excel/).

## Questions and answers

### Why do I see the formula instead of the result?

The cell is formatted as Text. Switch to General and enter the formula again.

### How do I remove double spaces?

Wrap the result in TRIM: =TRIM(A2&" "&B2).

### Can I keep the text without formulas?

Copy the column and paste as values, then delete the source columns if you like.

### I have no TEXTJOIN. What now?

It exists in newer versions. In older ones chain the cells with &.

## Conclusion

Use & for a couple of cells, TEXTJOIN for lists and TEXT for numbers and dates. Keep merged cells for headings only.

## More on this topic

- [How to filter and sort data in Excel: steps and formulas](/en/blog/how-to-filter-and-sort-data-in-excel/)
- [Converting prices by exchange rate in Excel](/en/blog/converting-prices-by-exchange-rate-in-excel/)
- [Excel prompts: 22 ready-made prompts and a formula check](/en/blog/excel-prompts/)
