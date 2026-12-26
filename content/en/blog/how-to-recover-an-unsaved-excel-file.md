---
title: How to recover an unsaved Excel file
description: How to recover an unsaved Excel file: Recover Unsaved Workbooks, AutoRecover settings, OneDrive version history, the temporary folder and prevention.
date: 2026-12-27
slug: how-to-recover-an-unsaved-excel-file
type: article
tags: excel, recovery, autorecover, onedrive
key: excel-da-saqlanmagan-faylni-tiklash
rubric: biznes
cohort: biz3
---

To recover an unsaved Excel file, open Excel, go to File > Info > Manage Workbook > Recover Unsaved Workbooks, choose the file and immediately save it under a new name. If the workbook had been saved before, check its versions there, and for OneDrive files use version history.

## Pick the route for your case

| What happened | Where to look | Chances |
|---|---|---|
| A new file closed without saving | Recover Unsaved Workbooks | Fair if AutoRecover was on |
| Excel or the computer shut down | Document Recovery pane on restart | High |
| Edits to a saved file are gone | Info > Manage Workbook | Medium |
| The file was overwritten wrongly | OneDrive or SharePoint version history | High if in the cloud |
| The file was deleted | Recycle Bin, OneDrive bin | While the bin is not emptied |

## A new workbook never saved

1. Open Excel and, under Open, use Recover Unsaved Workbooks at the bottom of the recent list, or Manage Workbook under Info.
2. Choose the file by date and time.
3. Press Save As on the yellow bar and name it.

On Windows these copies usually sit in %LocalAppData%\Microsoft\Office\UnsavedFiles. They are temporary, so search soon.

## An earlier version of a saved workbook

For a file in OneDrive or SharePoint open File > Info > Version History, pick the copy and restore it ([Microsoft: recover an earlier version](https://support.microsoft.com/en-us/office/collab-files/view-previous-versions-of-office-files)). Save the current state separately first. Google Sheets has a similar version history ([Google help](https://support.google.com/docs/answer/190843?hl=en)).

## Set up AutoRecover now

Under File > Options > Save, check two boxes: save AutoRecover information every few minutes, and keep the last autorecovered version if you close without saving ([Microsoft's guide](https://support.microsoft.com/en-us/office/collab-files/help-protect-your-files-in-case-of-a-crash)). Use 1 to 5 minutes for important work. It is a safety net, not a backup; Ctrl+S and cloud AutoSave protect you better.

## From Level Marketing's experience: keep data off a single laptop

Level Marketing is a marketing agency in Tashkent, three years old, trusted by 30+ brands. When a lead list, price list or ad report lives unsaved on one computer, one crash erases a week of work. In our own CRM an AI assistant reminds the team about leads with no call.

Lost enquiries cost money: in our ad accounts a furniture and interior lead from a Meta lead form averages 4.39 dollars. Losing a file with hundreds of rows means losing the result of advertising you paid for.

We advise storing working files in a shared cloud folder, naming an owner and taking a weekly copy. To review how you keep and follow up enquiries, [request a free audit](/en/request/).

## After recovery

The copy may be incomplete, because changes after the last autosave are missing. Check the latest rows, totals and formulas and fill gaps from receipts, chats or CRM records. Save with a clear name such as "Sales_2026-12-27".

If the workbook keeps crashing because it is heavy, see [why Excel is slow](/en/blog/why-is-excel-so-slow-and-how-to-fix/).

## What not to do

Do not install unknown "file recovery" programs or upload confidential sheets to third-party sites. If an important file was deleted from disk, stop writing new data and ask an IT specialist.

## Rules that prevent the loss

Name and save a new workbook at once, keep working files in a shared cloud folder, take a dated copy before big changes and have one person move a weekly archive elsewhere.

## A file that exists but is damaged

This is a different case. Under File > Open > Browse select the workbook, click the arrow next to Open and choose Open and Repair. Try Repair first and Extract Data second, working on a copy. Check whether formulas turned into values. If you once sent the file to a colleague, the copy in email or a messenger can also save retyping.

## Mac, web and a last search

The menu paths above are for the Windows desktop app; on a Mac check Microsoft's help for your version, and in Excel for the web look for version history. As a last try, search Windows for *.asd AutoRecover files sorted by date. If nothing turns up, rebuild from receipts and messages while memory is fresh.

Check the file name and folder before closing: many "lost" workbooks were simply saved elsewhere.

If several people edit one file, consider [shared Google Sheets](/en/blog/google-sheets-sharing-permissions-for-staff/) with a running version history.

## Questions and answers

### I clicked Don't Save. Is it gone?

With the keep-last-version box ticked it may appear among unsaved workbooks. There is no guarantee.

### Can I recover on a phone?

The mobile app usually saves to the cloud by itself. Check the file and its versions in OneDrive.

### How do AutoSave and AutoRecover differ?

AutoSave writes changes to a cloud file as you work, AutoRecover keeps a temporary copy for crashes.

### What if the workbook had a password?

A recovered copy still asks for it.

## Conclusion

Check unsaved workbooks and version history first, save what you find under a new name, then turn AutoRecover on and move work to the cloud.

## More on this topic

- [Why is Excel so slow and how to fix it](/en/blog/why-is-excel-so-slow-and-how-to-fix/)
- [Google Sheets sharing permissions for staff](/en/blog/google-sheets-sharing-permissions-for-staff/)
- [Excel vs Google Sheets: which one for business](/en/blog/excel-vs-google-sheets/)
