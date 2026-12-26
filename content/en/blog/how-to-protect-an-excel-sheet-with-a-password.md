---
title: How to protect an Excel sheet with a password
description: Lock an Excel sheet with a password, leave input cells editable, encrypt the whole file and protect ranges in Google Sheets, with the limits.
date: 2026-12-27
slug: how-to-protect-an-excel-sheet-with-a-password
type: article
tags: excel, password, sheet protection, data security
key: excel-jadvalni-parol-bilan-himoyalash
rubric: biznes
cohort: biz3
---

To protect an Excel sheet with a password, go to Review → Protect Sheet and set one; locked cells can then no longer be changed. If nobody should even open the file without it, use File → Info → Protect Workbook → Encrypt with Password. These are two different kinds of protection with different purposes.

## Sheet, workbook and file protection

Sheet protection guards against accidental edits and is not a security feature, as Microsoft itself states.

| Method | What it blocks | When to use |
|---|---|---|
| Protect Sheet | editing locked cells | a formula template given to staff |
| Protect Workbook | adding, deleting or unhiding sheets | keeping a report's structure |
| Encrypt with Password | opening the file | confidential content |

## Lock a sheet but keep input cells open

All cells are marked as locked by default, so you unlock the input fields first.

1. Select the cells staff should fill in, for example B2:C200.
2. Ctrl+1 → Protection tab → clear Locked.
3. Review → Protect Sheet.
4. Tick what users may still do (sort, filter and so on).
5. Enter the password and confirm it.

An illustrative price calculator:

| Product (A) | Qty (B) | Discount (C) | Price (D) | Total (E) |
|---|---|---|---|---|
| Chair | 4 | 5% | 450,000 | `=B2*D2*(1-C2)` |

B and C stay open while D and E are locked: the manager enters quantity and discount but cannot break the price or formula. Remove protection with Review → Unprotect Sheet. More on the [Microsoft support page](https://support.microsoft.com/en-us/excel/protect-a-worksheet).

## Set a password to open the file

Choose File → Info → Protect Workbook → Encrypt with Password and type it twice. Passwords are case-sensitive. The key warning: Microsoft cannot retrieve a forgotten password, so the file stays closed. Keep it in a password manager and do not send it in the same message as the file. See [protect an Excel file](https://support.microsoft.com/en-us/excel/get-started/protect-an-excel-file).

## From Level Marketing's experience: who can touch the customer list

We are a marketing agency in Tashkent and have worked with more than $600,000 of budgets in Meta accounts. Enquiries from advertising are data you paid for: in education alone a lead-form lead averages $1.59 across our accounts. Every row deleted by accident throws that money away.

Our advice is to split rights instead of sharing one password: input cells for staff, formulas and prices for the owner. Close the access of anyone who leaves the same day and take a weekly copy. Even a protected sheet can be copied, so do not give the list at all to people who have no need for it.

We can look at how your enquiries are stored in a [free audit](/en/request/).

One more rule: keep the unprotected original of a template with the owner and hand out copies, so fixing a formula never stops work.

Review protection settings once a quarter.

Note who switched protection on and when.

## Protection in Google Sheets

Under Data → Protect sheets and ranges you pick a sheet or a range. You can restrict editing to yourself or chosen people, or only show a warning. There is no password option. [Google's help page](https://support.google.com/docs/answer/1218656?hl=en) says it should not be used as a security measure, since a protected spreadsheet can still be copied and exported.

## Common mistakes

Protecting a sheet without unlocking input cells leaves staff unable to type anything. Protecting without a password lets anyone remove it. To hide a formula, also tick Hidden in the cell format. If filtering must work, switch the filter on before protecting and allow it in the list.

## Different ranges for different people

If each person should edit only their own columns, Excel offers Review → Allow Edit Ranges, where a range gets its own password before the sheet is protected. In Google Sheets you add a separate protection to each range and choose its editors. A typical split: an operator fills date, name and phone, a salesperson the status, an accountant the payment, and nobody edits the formula column.

## Checklist before you protect

- Are the input cells unlocked and shaded differently?
- Are filter and sort allowed if they are needed?
- Is the password stored in a password manager with a named owner?
- Is an unprotected copy saved elsewhere?
- Has someone tried entering data as an ordinary user?

## Files holding personal data

A password alone is not enough for a file with phone, passport or payment details. Ask how many people really need it, remove columns they do not, and keep track of copies, because each emailed version leaves your control.

## Choosing and storing the password

A short password wastes the protection. Use a long phrase not used elsewhere, keep it in a password manager and send it by a different channel from the file. Agree who knows it, that it changes when that person leaves and where a copy lives. Before relying on encryption, save the password, close the file and open it again.

## What protection does not replace

A password is no substitute for a backup: a file can still be deleted or corrupted. Keep a copy elsewhere and test that it opens now and then.

## Questions and answers

### What if I forget the password?

A password to open the file cannot be recovered. A copy and a password manager are your only safety net.

### Can I lock just one column?

Yes: unlock all other cells and then protect the sheet.

### Do drop-down lists work on a protected sheet?

If the cell is unlocked, a [drop-down list](/en/blog/how-to-create-a-drop-down-list-in-excel/) works.

### Is protection kept after moving to Google Sheets?

Not fully. Check the settings again after changing format.

## Summary

Sheet protection for templates, encryption for confidential files, access rights for shared tables. Whether it is time to move sales from a sheet to a CRM is something we can discuss in a [free audit](/en/request/).

## More on this topic

- [How to freeze rows and columns in Excel and Sheets](/en/blog/how-to-freeze-rows-and-columns-in-excel/)
- [How to create a drop down list in Excel step by step](/en/blog/how-to-create-a-drop-down-list-in-excel/)
- [Excel vs Google Sheets: which one for business](/en/blog/excel-vs-google-sheets/)
