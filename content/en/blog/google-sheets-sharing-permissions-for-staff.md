---
title: Google Sheets sharing permissions for staff
description: Google Sheets sharing permissions for staff: viewer, commenter and editor roles, protecting sheets and ranges, and a sample scheme for a sales team.
date: 2026-12-27
slug: google-sheets-sharing-permissions-for-staff
type: article
tags: google sheets, permissions, staff, protection
key: google-sheets-da-jadvalni-birgalikda-tahrirlash-huquqlari
rubric: biznes
cohort: biz3
---

Google Sheets sharing permissions for staff come in three roles: a viewer only reads, a commenter adds notes and an editor changes data. You grant them with the Share button. To stop an editor changing everything, protect ranges or whole sheets under Data > Protect sheets and ranges.

## What each role allows

| Role | View | Comment | Edit | Add people |
|---|---|---|---|---|
| Viewer | Yes | No | No | No |
| Commenter | Yes | Yes | No | No |
| Editor | Yes | Yes | Yes | Yes, unless switched off |

The official description is in [Google Drive's sharing help](https://support.google.com/drive/answer/2494822?hl=en). Folder access is inherited by every file inside and cannot be lowered for a single one, so keep sensitive sheets out of shared folders.

## Giving an employee access

1. Open the spreadsheet and press Share.
2. Enter the person's email address.
3. Choose the role and send.
4. Check that General access says Restricted.

"Anyone with the link" lets anyone open the file, even without an account. Do not use it for client phone numbers, salaries or cost prices. To stop editors inviting others, untick that option in the share settings (the gear icon).

## Protecting sheets and ranges

Go to Data > Protect sheets and ranges > Add a sheet or range, for example F2:H500 with formulas. Choose Set permissions > Restrict who can edit this range, then Only you or Custom. A warning-only option exists too. You can protect a whole sheet except the cells staff must fill in ([Google: protect](https://support.google.com/docs/answer/1218656?hl=en)).

Google states this is not a security measure: anyone who can see a file can copy it. A hidden sheet is not protected either.

## A ready scheme for a sales team

An illustrative "Orders" file with three tabs.

| Who | Role | Limit |
|---|---|---|
| Owner | Editor (owner) | none |
| Manager | Editor | Columns A:F only, formulas and prices protected |
| Warehouse | Editor | Status column only |
| Accountant | Commenter | Leaves notes |
| Contractor | none | Separate file fed by IMPORTRANGE |

Do not give a contractor the whole file: in a new one, =IMPORTRANGE("url","Orders!A1:D200") shows only the columns needed ([IMPORTRANGE](https://support.google.com/docs/answer/3093340?hl=en)). Filter views let colleagues filter without disturbing each other.

## From Level Marketing's experience: who can see the leads

Level Marketing is a marketing agency in Tashkent, three years old, with 25+ specialists. A sheet collecting ad enquiries holds customers' personal data, so we advise against opening it to anyone with the link.

Each enquiry has a price: in our ad accounts an education lead from a Meta lead form averages 1.59 dollars. A row deleted by accident is money wasted. Our standard is to reply to a lead within 30 minutes, so a manager needs editing rights, but only in their own columns.

To check together who sees what and where enquiries stall, [request a free audit](/en/request/).

Limiting rights is not distrust of staff but care for customer data.

Explain to a new manager which columns are theirs before granting access.

## Tracking changes

Open version history from the last-edit indicator at the top right: you see who edited and when, and can restore an earlier state ([version history](https://support.google.com/docs/answer/190843?hl=en)). Name a version before a milestone such as "December close". Right-click a cell to see that cell's edit history.

## When someone leaves

Remove their address the same day and review protected ranges. Make a company account the owner of key files, not a personal one. When the sheet outgrows itself, start from a [CRM template](/en/blog/crm-template-in-google-sheets/).

## Controlling what gets typed

Permissions decide who writes, not what. Set Data > Data validation rules: a list for Status, numbers only for Amount, dates for Date. If staff need not see the whole sheet, collect entries through a Google Form that feeds a tab.

## A monthly access review

Open the share dialog and check every address, remove people who left, confirm General access is Restricted, review who may edit protected ranges and remember external files connected through IMPORTRANGE. Put a short guide on the first tab: who fills which column, what the statuses mean, do not delete rows, use filter views and whom to tell about mistakes.

## If the link leaks

Set General access to Restricted at once, review the address list and check version history for changes. Closing access does not take back a copy already made, so keep secret columns in a separate file from the start.

Write the scheme down on a tab: who, which role, which ranges.

Columns for an orders file are listed in the [order tracking guide](/en/blog/order-tracking-spreadsheet-in-excel/).

## Questions and answers

### Can an editor remove protection?

The owner always controls protection, and other editors cannot take the owner's rights away. Review who is allowed on each range.

### Can someone without a Google account edit?

Personal permissions go to accounts, so it is better to create one.

### Is hiding the cost column enough?

No, an editor can unhide it. Put secrets in a separate file.

### Does protection work on an Excel file?

Not in Office editing mode; convert it to Google Sheets first.

## Conclusion

Give the smallest sufficient role, protect formulas, keep secrets apart and revoke access promptly.

## More on this topic

- [CRM template in Google Sheets: columns, formulas, routine](/en/blog/crm-template-in-google-sheets/)
- [Order tracking spreadsheet in Excel: columns and formulas](/en/blog/order-tracking-spreadsheet-in-excel/)
- [Excel vs Google Sheets: which one for business](/en/blog/excel-vs-google-sheets/)
