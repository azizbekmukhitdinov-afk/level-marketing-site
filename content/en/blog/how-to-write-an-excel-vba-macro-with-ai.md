---
title: How to write an Excel VBA macro with AI: prompts, code
description: How to write an Excel VBA macro with AI: a precise brief, ready prompts, a working code example, how to add it to Excel, testing and safety rules.
date: 2026-12-27
slug: how-to-write-an-excel-vba-macro-with-ai
type: article
tags: VBA, Excel, macros, artificial intelligence
key: ai-yordamida-vba-makros-yozdirish
rubric: biznes
cohort: biz3
---

To write an Excel VBA macro with AI, describe your sheet, the starting state and the result you want to ChatGPT, Gemini or another assistant, ask for short commented code, test it on a copy of the file and only then use it on a real report. Do not run code you do not understand.

## Which tasks suit a macro

If you repeat the same chain of clicks every week, a macro saves time.

| Task | Macro needed |
|---|---|
| Combine several sheets into one | Yes |
| Monthly formatting and print preparation | Yes |
| Calculate one column | No, a formula is enough |
| One-off cleanup | Usually not |

When a formula or pivot table solves it, skip the code. See [AI for spreadsheets](/en/blog/ai-for-spreadsheets/).

## How to brief the AI

A good brief names four things: sheets and columns, the action, where the result goes and what happens on errors.

1. `Excel 365, Windows. On the Sales sheet A is date, B is branch, C is amount, headers in row 1. Write a VBA macro that creates a sheet per branch and copies its rows there. Do not change the source sheet. Add short comments.`
2. `Make the macro check that the sheet exists and show a clear message if it does not.`
3. `Which data could this code delete or overwrite? Show every such line.`
4. `I got this error: [text], highlighted line: [line]. What causes it and how do I fix it?`

## Ready example: highlight empty amounts without deleting

The code below colours rows of the Sales sheet where column C is empty. It deletes nothing, which makes it easy to test.

```
Sub HighlightEmptyAmounts()
    Dim ws As Worksheet, r As Long, lastRow As Long, n As Long
    Set ws = ThisWorkbook.Worksheets("Sales")
    lastRow = ws.Cells(ws.Rows.Count, "A").End(xlUp).Row
    For r = 2 To lastRow
        If ws.Cells(r, "C").Value = "" Then
            ws.Rows(r).Interior.Color = vbYellow
            n = n + 1
        End If
    Next r
    MsgBox "Rows highlighted: " & n
End Sub
```

Illustrative example: if a 240-row report has 7 missing amounts, the macro colours 7 rows and shows 7. Compare that with a filter.

## From Level Marketing's experience: put things in order before automating

Level Marketing has worked in Tashkent for three years, with more than 25 specialists and over 200 projects. Our process has six steps: point A, strategy with plan and actual, content, launch, optimisation and a point B report. The same logic fits macros: record how things stand now, then change them.

A practical tip: before asking for code, do the job by hand once and write every step as a list. That list will be your best prompt. For a plan-versus-actual report, let the macro only move and format data while formulas on the source sheet do the arithmetic, so figures stay easy to check. If your advertising and sales reporting needs order, [request a free audit](/en/request/). That also makes a code error easier to tell apart from a data error.

## Adding the code to Excel

1. Make a copy of the file.
2. Press Alt + F11 to open the Visual Basic Editor.
3. Choose Insert, then Module, and paste the code.
4. Put the cursor inside the procedure and press F5.
5. Save as a macro-enabled `.xlsm` workbook, because [a plain xlsx does not keep code](https://support.microsoft.com/en-us/excel/save-a-macro).

You may not be able to undo a macro with Ctrl + Z, so the copy is essential. Excel can block macros in files from the internet or email; read the official [macro settings page](https://support.microsoft.com/en-us/office/enable-or-disable-macros-in-microsoft-365-files-12b036fd-d140-4e74-b45e-16fed1a7e5c6) and do not enable all macros wholesale.

## What to check before running

AI can invent a method that does not exist or guess a sheet name. Look for the following.

- `Delete`, `Clear`, `Kill` and `SaveAs`, which affect data or files.
- `Shell`, web addresses or email sending, which a reporting macro rarely needs.
- Sheet and column names that match your real file.
- Behaviour on an empty table, a single row and a very large one.

Ask for a plain-language explanation of any line you do not follow. Do not paste company data as a sample: column names and five invented rows are enough.

## A sample brief: branch summary

You can copy this full brief and adapt it to your columns. The names are illustrative.

`I use Excel 365 on Windows. The Sales sheet has columns A date, B branch (Chilonzor, Yunusabad, Samarkand), C product, D quantity, E amount in soum, with headers in row 1. On a new sheet called Summary show total quantity and amount per branch. If the sheet already exists, ask me before clearing it. Do not change the source sheet. Comment the code and explain how to run it.`

Then check three things: the grand total matches `=SUM(E:E)` on the source sheet, every branch is present and a second run does not double the figures. If something differs, give an example of the expected and actual number instead of saying it does not work.

## Questions and answers

### Can I do this without knowing VBA?

For small tasks yes, but test every step on a copy. Show code for an important financial report to someone who can read it.

### Do macros run in Excel for the web?

VBA is meant for the desktop app. If you work in a browser, look up Office Scripts or another tool in the official help.

### What if there is an error?

Send the AI the error text and the line where the code stopped, not the whole file. Test on a copy after every fix.

### Does VBA work in Google Sheets?

No, Sheets uses Apps Script. See [how to write Apps Script with ChatGPT](/en/blog/how-to-write-google-apps-script-with-chatgpt/).

## Summary

A precise brief, a test on a copy and reading the code are the basis of a safe macro. Start with the smallest task, compare the result by hand and keep the working code with its comments.

## More on this topic

- [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/)
- [How to upload an Excel file to ChatGPT and analyze it](/en/blog/how-to-upload-an-excel-file-to-chatgpt/)
- [How to write Google Apps Script with ChatGPT: a guide](/en/blog/how-to-write-google-apps-script-with-chatgpt/)
