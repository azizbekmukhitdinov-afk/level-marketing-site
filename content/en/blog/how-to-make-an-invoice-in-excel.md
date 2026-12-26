---
title: How to make an invoice in Excel: layout and formulas
description: How to make an invoice in Excel: cell-by-cell layout, prices pulled from a price list, VAT and total formulas, numbering and PDF export.
date: 2026-12-27
slug: how-to-make-an-invoice-in-excel
type: article
tags: excel, invoice, template, vat
key: excel-da-hisob-faktura-shakli-tayyorlash
rubric: biznes
cohort: biz3
---

To make an invoice in Excel, put company details at the top, a line-item table with quantity times price in the middle and totals, VAT and due date at the bottom, pulling prices from a price list by formula. This is a request for payment; the official electronic tax invoice is issued through an operator system.

## Two documents, not one

In Uzbekistan tax invoices are issued electronically ([electronic invoices](/en/blog/electronic-invoices-uzbekistan/)). An Excel form suits the document that tells a customer how much to pay and where. Title it "Invoice for payment".

## Cell layout

| Cells | Content |
|---|---|
| A1:F1 | "Invoice No. … dated …" |
| A3:F6 | Seller: name, tax ID, address, bank, account |
| A8:F9 | Buyer: name, tax ID, contract number |
| A11:F11 | No., Description, Unit, Qty, Price, Amount |
| A12:F21 | Items |
| E22:F24 | Subtotal, VAT, total due |
| A26:F28 | Due date, signature, note |

## Formulas

On a "Prices" sheet keep names in A, prices in B and units in C. Make the item name a [drop-down list](https://support.microsoft.com/en-us/excel/get-started/create-a-drop-down-list) through Data > Data Validation.

- Price (E12): `=IF(B12="","",XLOOKUP(B12,Prices!A:A,Prices!B:B))`
- Amount (F12): `=IF(B12="","",D12*E12)`
- Subtotal (F22): `=SUM(F12:F21)`
- VAT (F23): `=ROUND(F22*$H$1,2)`, rate in H1
- Total (F24): `=F22+F23`

Older Excel uses =VLOOKUP(B12,Prices!A:B,2,0). If you are not a VAT payer, drop F23 and write "without VAT"; rates are covered in [VAT in Excel](/en/blog/how-to-add-and-extract-vat-in-excel/). For the total in words use the function from [numbers to words](/en/blog/how-to-convert-numbers-to-words-in-excel/).

## Numbering and saving

Keep a "Register" sheet: A number, B customer, C amount, D due date, E status, F invoice date. The next number is =MAX(Register!A:A)+1. Send the finished invoice as PDF and save the blank form as an .xltx template so each one starts clean. Before printing, [fit it to one page](/en/blog/how-to-print-an-excel-sheet-on-one-page/).

## From Level Marketing's experience: do not keep the invoice waiting

Level Marketing is a marketing agency in Tashkent, three years old, with 30+ brands trusting us. Advertising brings an enquiry, and a sale ends with payment. A customer who asks for an invoice and waits cools on the decision. Our standard is to answer a lead within 30 minutes, and we advise sending the invoice the same day.

In our ad accounts a furniture and interior lead from a Meta lead form averages 4.39 dollars, and made-to-order work may be paid against an invoice. With the price list on one sheet, a manager will not send last season's price.

To review the path from enquiry to payment, [request a free audit](/en/request/).

Name who sends it and who covers when that person is away.

## A filled example

Illustrative figures, H1 = 12%:

| No. | Description | Unit | Qty | Price | Amount |
|---|---|---|---|---|---|
| 1 | Writing desk | pc | 4 | 950,000 | 3,800,000 |
| 2 | Office chair | pc | 4 | 620,000 | 2,480,000 |
| 3 | Delivery | service | 1 | 220,000 | 220,000 |

Subtotal 6,500,000, VAT 780,000, total due 7,280,000 soums.

## Check before sending

- Details and tax ID match the contract.
- Lines add up to the subtotal and empty rows show nothing.
- The number is unique and the date correct.
- Payment deadline and price validity are stated.
- Formula cells are locked: Review > Protect Sheet, after unticking Locked for the input cells.

## Protecting the template

Keep all cells locked, unlock only the inputs (buyer, item, quantity, date) and switch on Review > Protect Sheet, so nobody types over a formula. Then follow a routine: open a copy, take the next number from the register, fill in the order, check the total against what was agreed, export PDF and mark it sent, later paid.

## Watching unpaid invoices

In the register, with the due date in D and status in E, =IF(AND(E2<>"paid",D2<TODAY()),"overdue","") flags late ones and =SUMIFS(C:C,E:E,"<>paid") totals what you are waiting for. If the company has two bank accounts, store both on a Details sheet and choose from a list.

## Discounts and deposits

Show a discount as its own line, outside the summed range to avoid a circular reference: G22 = F22 (subtotal), G23 = G22*5% (discount), G24 = G22-G23, G25 = ROUND(G24*$H$1,2) (VAT on the discounted amount), G26 = G24+G25 (total due). For a deposit add a "Due now" line such as =ROUND(G26*50%,0); the percentages are examples.

## Questions and answers

### Where can I get a ready template?

Search "invoice" under File > New, then adapt the details and tax lines.

### Are signature and stamp required?

It depends on the contract and the buyer's accounting team, so agree in advance.

### Can I invoice in a foreign currency?

Check payment currency terms with a lawyer. For internal calculations see [exchange rate conversion](/en/blog/converting-prices-by-exchange-rate-in-excel/).

### What about very long orders?

Turn the range into a table with Ctrl+T so totals pick up new rows.

## Conclusion

Enter company details once, pull prices from a list, let formulas total and tax, number in a register and send a PDF.

## More on this topic

- [How to convert numbers to words in Excel: VBA code](/en/blog/how-to-convert-numbers-to-words-in-excel/)
- [How to add and extract VAT in Excel: formulas](/en/blog/how-to-add-and-extract-vat-in-excel/)
- [Payment invoice template for Uzbekistan](/en/blog/payment-invoice-template/)
