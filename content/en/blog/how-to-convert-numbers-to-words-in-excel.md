---
title: How to convert numbers to words in Excel: VBA code
description: How to convert numbers to words in Excel with a short VBA function that writes amounts in soums: install steps, test values, invoice use and limits.
date: 2026-12-27
slug: how-to-convert-numbers-to-words-in-excel
type: article
tags: excel, numbers to words, vba, invoice
key: excel-da-raqamni-soz-bilan-yozish
rubric: biznes
cohort: biz3
---

To convert numbers to words in Excel you need a small VBA function, because there is no built-in formula. Paste the code below into a module, save the file as .xlsm and type =NumWords(A1). The value 1,250,000 becomes "One million two hundred fifty thousand soums".

## Why a normal formula is not enough

TEXT changes how a number looks but does not spell it. Spelling needs a custom VBA function. Widely shared ones such as SpellNumber write dollars and cents; the version below is shorter and ends with soums.

## The code

Press Alt+F11, choose Insert > Module and paste:

```vba
Function NumWords(ByVal n As Double) As String
    Dim ones, tens, names
    Dim s As String, q As String
    Dim i As Integer, g As Integer, r As Integer
    ones = Array("", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", _
        "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen")
    tens = Array("", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety")
    names = Array("billion", "million", "thousand", "")
    If n < 0 Or n >= 1000000000000# Then NumWords = "out of range": Exit Function
    s = Format(Fix(n), "000000000000")
    For i = 0 To 3
        g = CInt(Mid(s, i * 3 + 1, 3))
        If g > 0 Then
            If g \ 100 > 0 Then q = q & ones(g \ 100) & " hundred "
            r = g Mod 100
            If r >= 20 Then
                q = q & tens(r \ 10)
                If r Mod 10 > 0 Then q = q & "-" & ones(r Mod 10)
                q = q & " "
            ElseIf r > 0 Then
                q = q & ones(r) & " "
            End If
            If names(i) <> "" Then q = q & names(i) & " "
        End If
    Next i
    If q = "" Then q = "zero "
    NumWords = UCase(Left(q, 1)) & Mid(q, 2) & "soums"
End Function
```

Return to the sheet and enter `=NumWords(B5)`.

## Test it before you rely on it

| Number | Expected result |
|---|---|
| 0 | Zero soums |
| 405 | Four hundred five soums |
| 1,250,000 | One million two hundred fifty thousand soums |
| 2,000,000,017 | Two billion seventeen soums |

The function keeps the whole part only, so write `=NumWords(ROUND(F12,0))` for fractional totals. See [how to round numbers in Excel](/en/blog/how-to-round-numbers-in-excel/) for the difference between rounding methods.

## Saving and macro warnings

In Save As pick Excel Macro-Enabled Workbook (*.xlsm); a plain .xlsx file drops the code. Another computer may block the macro. Enable only code you wrote or received from someone you trust. Excel for the web [does not run VBA](https://support.microsoft.com/en-us/excel/work-with-vba-macros-in-excel-for-the-web), so use the desktop app.

## From Level Marketing's experience: the paperwork after the lead

Level Marketing is a marketing agency in Tashkent, three years old, trusted by 30+ brands. Advertising brings the enquiry, yet money arrives only after the customer receives a payment document. Retyping amounts in words by hand delays that document and invites mismatches.

Across our ad accounts, a B2B and production lead from a Meta lead form averages 1.89 dollars. Losing an enquiry you have already paid for at the paperwork stage is a waste. Our standard is to reply to a lead within 30 minutes, and we advise setting an equally clear deadline for sending the invoice.

Build a template where company details are filled once and the manager types only items and quantities. To review the path from enquiry to payment, [request a free audit](/en/request/).

One checked template saves time on every later document.

## Putting it into an invoice

If the total sits in F12, write under the table:

`="Total: "&TEXT(F12,"#,##0")&" ("&NumWords(F12)&")"`

Digits and words come from one cell, so they cannot disagree. Merge A14:F14 and turn on Wrap Text for a long amount. For the whole layout read [how to make an invoice in Excel](/en/blog/how-to-make-an-invoice-in-excel/) and compare it with the [payment invoice template](/en/blog/payment-invoice-template/).

## How the code works

The function turns the number into a 12-digit string and splits it into four groups of three: billions, millions, thousands and units. Each group is read as hundreds, then tens and units, and an empty group is skipped together with its name, so 1,000,005 becomes "One million five soums".

Numbers below 20 come straight from the list, larger ones are joined with a hyphen, as in "twenty-one". The limit is 999,999,999,999. Negative values return an error text: on a refund document show the amount as positive and state separately that it is a refund.

## Keeping one copy for the whole team

If several people issue invoices, keep a single .xlsm template in a shared folder and let only one person edit the code. Colleagues open a copy, fill in items and export to PDF. When a mistake is found, it is fixed once rather than in dozens of old files. You can also save the module in your Personal Macro Workbook, but then you call it as =PERSONAL.XLSB!NumWords(A1), and it works only on your own computer, not for whoever receives the file.

## Questions and answers

### Why do I get #NAME?

The code is in another workbook or in a sheet window instead of a module. Insert a module, paste it there and enable macros.

### Does it work on a phone?

No, mobile apps do not calculate VBA functions. Send the finished invoice as a PDF.

### Can it show a different currency?

Change the last word in the code. Cents or tiyin need an extra block for the fractional part.

## Conclusion

Add the module, run the test values and save as .xlsm. From then on every invoice spells its own total.

## More on this topic

- [How to make an invoice in Excel: layout and formulas](/en/blog/how-to-make-an-invoice-in-excel/)
- [How to round numbers in Excel: functions and examples](/en/blog/how-to-round-numbers-in-excel/)
- [Payment invoice template for Uzbekistan](/en/blog/payment-invoice-template/)
