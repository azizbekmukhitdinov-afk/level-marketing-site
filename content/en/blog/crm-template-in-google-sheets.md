---
title: CRM template in Google Sheets: columns, formulas, routine
description: CRM template in Google Sheets: ready columns, status and overdue formulas, protection, filters and when it is time to move to a CRM.
date: 2026-12-26
slug: crm-template-in-google-sheets
type: article
tags: Google Sheets, CRM template, lead tracker, small business, sales
key: google-sheetsda-crm-shablon
rubric: sotuv
cohort: biz2
---

A CRM template in Google Sheets is a table where each enquiry is one row: date, source, name, phone, status, owner, next contact date and amount. For a small business with 10–20 enquiries a day that is enough, and formulas show overdue follow-ups and conversion for you.

## Sheets the template needs

Three are enough: leads, lists and report. More sheets confuse.

| Sheet | Contents |
|---|---|
| Leads | One row per lead |
| Lists | Statuses, sources, staff |
| Report | Totals and conversion formulas |

## Columns of the leads sheet

Put this set in row one (A to K).

| Column | Name | Example |
|---|---|---|
| A | Date | 05.12.2026 |
| B | Source | Instagram |
| C | Name | Sardor |
| D | Phone | +998 90 000 00 00 |
| E | Need | Service wanted |
| F | Owner | Nigora |
| G | Status | New |
| H | Next contact | 07.12.2026 |
| I | Amount | 1,500,000 |
| J | Loss reason | price |
| K | Note | "call in the evening" |

Statuses: New, Contacted, Meeting, Offer, Won, Lost. To agree what each means, see [CRM lead statuses](/en/blog/crm-lead-statuses/).

## Lists, protection and filters

Don't type status or source by hand, or "Instagram", "instagram" and "insta" become three sources. Making a drop-down is explained in the [official help](https://support.google.com/docs/answer/186103). You can [protect](https://support.google.com/docs/answer/1218656) formula sheets and columns, and [filter views](https://support.google.com/docs/answer/3540681) let staff see their own rows. Share only with those who need it and switch off "anyone with the link".

## Ready formulas

They assume the status and date columns above. If your locale uses semicolons, replace commas.

- New, not contacted: `=COUNTIFS(G:G,"New")`
- Number of sales: `=COUNTIF(G:G,"Won")`
- Conversion: `=COUNTIF(G:G,"Won")/(COUNTA(A:A)-1)`
- Overdue contacts: `=COUNTIFS(H:H,"<"&TODAY(),G:G,"<>Won",G:G,"<>Lost",H:H,"<>")`
- Sales amount by source: `=SUMIFS(I:I,B:B,"Instagram",G:G,"Won")`

Format the conversion cell as a percentage. To highlight overdue rows, use conditional formatting with `=AND($H2<>"",$H2<TODAY(),$G2<>"Won",$G2<>"Lost")`.

## From Level Marketing's experience: a sheet needs control too

Level Marketing is a Tashkent marketing agency, three years old with 25+ specialists. Our process has six steps: brief, strategy, content, launch, optimisation and report; we advise showing ad results next to the sales path, which needs a source column. Our working rule is to reply to a lead within 30 minutes. We use a CRM with an AI assistant that reminds us about leads with no call; in a sheet, the overdue formula and a daily check do that job. To check that ad enquiries reach your sheet correctly, [request a free audit](/en/request/).

Our advice to small firms is to get the process working in a sheet before buying software, because software will not fix a messy process. After a month of complete statuses and dates you will also know which features you need.

## Daily routine

1. In the morning review "New" and overdue rows.
2. After every call write the status and next date.
3. By evening no active row should lack a date.
4. On Fridays review sales by source and loss reasons.
5. Back up the file monthly.

## Reading the report

Illustrative example: 180 enquiries a month, 54 meetings and 18 sales worth 36,000,000 soum. Conversion is 18 ÷ 180 = 10%; average ticket 36,000,000 ÷ 18 = 2,000,000. With 4,000,000 spent on ads, one sale cost about 222,000 soum. Trust these figures only when every row is filled.

## When to move to a CRM

Consider it if one of three things keeps happening: more than two or three people edit at once and data breaks; enquiries should arrive automatically from ads and messengers; tasks and reminders live only in people's heads. See [CRM for small business](/en/blog/crm-for-small-business/), [CRM cost](/en/blog/crm-cost/) and how to [connect a lead form](/en/blog/connect-meta-lead-form-to-crm/).

## Protecting client data

Client phone numbers are personal data. Don't email the file to personal addresses, remove access as soon as someone leaves, and check the [relevant law](https://lex.uz/docs/4396419) with a lawyer.

## Rules for staff

Five rules on the first sheet are enough.

1. Enter every enquiry the same day.
2. Never leave status or next date empty.
3. Write phones in +998 format.
4. Don't delete a colleague's row; mark it "Lost".
5. No disrespectful remarks about clients in notes.

## Building the report sheet

Put source names on the left and three columns for enquiries, sales and sales value. With a source in A2: `=COUNTIF(Leads!B:B,A2)`, `=COUNTIFS(Leads!B:B,A2,Leads!G:G,"Won")` and `=SUMIFS(Leads!I:I,Leads!B:B,A2,Leads!G:G,"Won")`, where "Leads" is the first sheet's name. Keep one currency.

## Test before launch

Enter ten test rows including a sale, a loss and an overdue contact, check the formulas, then delete them. Let one person make weekly changes.

## Questions and answers

### Can it be used on a phone?
Yes, there is a Google Sheets app, but large tables are awkward; give managers a filter view.

### How to find duplicate numbers?
Add conditional formatting `=COUNTIF($D:$D,$D2)>1` on the phone column and agree how to [handle duplicates](/en/blog/duplicate-leads-in-crm/).

### Can Google Forms feed it?
Yes, form responses go to a spreadsheet and you link them to the leads sheet.

### Formulas don't count?
Check that the status text matches the list exactly and check your separator.

## Conclusion

A good sheet CRM has eleven columns, drop-downs, dated reminders and a weekly review. When it gets cramped, move to a system. A free audit can show where ad enquiries get lost.

## More on this topic

- [What a CRM is and which one suits a small business](/en/blog/crm-for-small-business/)
- [CRM lead statuses: definitions, entry and exit rules](/en/blog/crm-lead-statuses/)
- [How much a CRM really costs: licences, setup and 12-month TCO](/en/blog/crm-cost/)
