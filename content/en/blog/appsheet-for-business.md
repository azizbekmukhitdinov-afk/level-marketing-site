---
title: What is AppSheet: an app from Google Sheets, price and steps
description: What AppSheet is, its December 2026 prices, what Google Workspace plans include and a step-by-step example of turning an orders spreadsheet into a courier app.
date: 2026-12-12
slug: appsheet-for-business
type: article
tags: appsheet, google sheets, no-code, internal app, google workspace
key: appsheet-biznes-uchun
rubric: biznes
---

AppSheet is Google's no-code service that turns the data in a Google Sheet (or another spreadsheet) into a phone app without programming. It suits internal tools best: couriers, warehouse, field sales. As of December 2026 a paid plan starts at $5 per user, and some Google Workspace plans already include the Core licence.

## What AppSheet is and why you would use it

AppSheet turns spreadsheet columns into app fields: text, number, date, photo, signature, GPS. A staff member fills in a form on the phone and the data lands in the sheet. Official site: [about.appsheet.com](https://about.appsheet.com/pricing).

The main difference from [FlutterFlow](/en/blog/flutterflow-for-business/), which builds polished customer-facing apps: AppSheet's design is plainer, but it sits directly on top of your sheet and launches fast. For those searching "AppSheet Google": yes, the service is part of Google Cloud.

## AppSheet download and language

There is no desktop program to download: you build the app in the browser, and staff install the AppSheet app on their phones and open yours inside it. As far as we can tell the editor is in English; no Russian or Uzbek interface is stated on the official page. The records inside your own app can be in any language. We do not promise payment or account opening from Uzbekistan, so check this with your Google Workspace account.

## AppSheet pricing, December 2026

From the [official pricing page](https://about.appsheet.com/pricing), per user per month:

| Plan | Price | What is included |
|---|---|---|
| Starter | $5 | basic apps and automation, spreadsheet and cloud storage connections, AppSheet database (5 databases, 2,500 rows each) |
| Core | $10 | advanced automation, security controls, email support, natural-language assistant (10 databases, 2,500 rows each) |
| Enterprise Plus | $20 | cloud databases, APIs, enterprise connectors, machine learning, 200 databases of 200,000 rows |
| Publisher Pro | $50 per app per month | a public app with no sign-in, unlimited users |

Details from the page:

- Building and testing apps is free, with up to 10 test users and no stated time limit.
- Offline use with background sync is listed on all three paid plans.
- Gemini is not named on the page. AI-assisted app creation is described as available to users with a paid Google Workspace licence.

## Does Google Workspace include AppSheet

According to [Google's help page](https://support.google.com/appsheet/answer/10105400), every domain-verified user gets a Core licence in these plans: Business (Starter, Standard, Plus), Enterprise (Starter, Standard, Plus), Frontline (Starter, Standard), Education (Standard, Plus), Enterprise Essentials Plus and Google Workspace for Nonprofits. So if you already pay for Workspace you may not need the extra $10 for Core. Check the exact terms for your plan in the admin console.

## Example: from an orders sheet to a courier app

This takes 1–2 hours. The data is illustrative.

1. Open a sheet called "Orders" in Google Sheets. Columns: ID, date, customer, phone, address, amount, status (new/on the way/delivered), courier, comment.
2. Connect AppSheet from the Extensions menu, or create a new app in AppSheet from this sheet.
3. AppSheet guesses the column types: set the phone to "Phone", the status to "Enum" (a list), the address to "Address". A phone-type field dials on tap.
4. A courier should see only their own orders: add a filter (courier column = signed-in user's email).
5. Add a "Delivered" button: tapping it changes the status and records the time.
6. Invite 10 test users and try it for one real working day.

The result: the manager sees every order status live in the sheet and the courier gets a simple app.

## 3 practical scenarios

| Scenario | Sheet columns | What staff do in the app |
|---|---|---|
| Warehouse count | item, stock (in the sheet), counted, difference | scan a barcode, enter the quantity |
| Inspection checklist | site, item, yes/no, photo, signature | take a photo, sign |
| Field orders | customer, item, quantity, price, representative | enter an order in the shop, saved offline |

Rule: in every scenario the first column should be a unique ID, otherwise the app mixes up two records. Keep calculated fields such as stock as formulas in the sheet and leave only data entry in the app.

## From Level Marketing's experience: field orders and leads in one sheet

Level Marketing is a marketing agency in Tashkent, 3 years old, with 25+ specialists, 30+ brands and more than 200 projects. Across our Meta ad accounts, the average lead-form lead in B2B and production costs about $1.89 ($1.33 in the regions, $2.18 in Tashkent). In B2B a lead is not cheap, so none can be lost.

That is where AppSheet has a role. If an order taken in the field by a sales rep and a lead from an ad land in one sheet, the manager sees who is stuck and where. Our rule is to reply to a lead within 30 minutes, so add "time received" and "time of first reply" columns and highlight in red any row where the gap exceeds 30 minutes.

Practical tip: for field orders, add a "source" column (ad, call, referral, visit). At the end of the month you can see how many orders each source brought and split the budget by the numbers.

Our experience with a power-tool wholesaler shows that in B2B a call button often works better than a form. More in the [TEH case](/en/blog/case-teh-power-tools/).

We present our monthly report in person at the client's office; if your internal sheet has the same monthly view, decisions come faster. To go through your internal processes and lead flow together, [request a free audit](/en/request/).

## Common mistakes in a first app

- Putting everything into one app. Orders, stock and staff records are better as separate apps, even if they draw from the same sheet.
- Renaming sheet headers. The app is tied to column names and breaks when they change, so give short, exact names from the start.
- Postponing roles. Add the filter that stops a courier seeing others' orders from day one.
- Skipping tests. Try one working day with the 10 free test users before giving the app to everyone.
- Having no backups. Copy the sheet in Google Sheets once a week.

Illustrative example: a company with 12 couriers handles 150 orders a day. If each status is checked by a phone call of 1 minute, that is 150 minutes, or 2.5 hours a day. In the app the status updates itself, and the manager spends those 2.5 hours on customers.

## AppSheet limits

- On Starter and Core an AppSheet database holds up to 2,500 rows. If a Google Sheet has very many rows the app may slow down; Enterprise Plus databases go up to 200,000 rows.
- Design is limited: for a brand-styled app, tools such as [FlutterFlow](/en/blog/flutterflow-for-business/) fit better.
- Access is tied to email, so remove a leaver straight away.
- A customer-facing app (Publisher Pro, $50 per app per month) usually costs more than an internal one, so start with internal.

## AppSheet, FlutterFlow and Google Forms

| Criterion | AppSheet | FlutterFlow | Google Forms |
|---|---|---|---|
| Purpose | internal staff app | customer app in the stores | simple form, survey |
| Offline | yes (paid plans) | depends on the project | no |
| Where data lives | Google Sheets and other tables | your own database | Google Sheets |
| Starting price | free testing, from $5 | $29/month (annual) | free |
| Difficulty | low | medium | very low |

Rule: if you only need to collect data, [Google Forms](/en/blog/google-forms-for-business/) is enough. If you must edit existing records, add photos, GPS or offline, use AppSheet. If a sheet is no longer enough, look at [Airtable](/en/blog/airtable-for-business/) and a CRM.

## Questions and answers

### Is AppSheet free?

Building and testing is free, with up to 10 test users. To give the app to real staff you need a paid licence or the Core licence in your Workspace plan.

### Does AppSheet work with Google Sheets?

Yes, the sheet is the main data source. The official page lists spreadsheet and cloud storage connections from Starter upward.

### Does AppSheet work offline?

Yes. The official page lists offline use with background sync on all three paid plans, handy for couriers where there is no connection.

### How many licences do my staff need?

A Core licence is per user. Count who will use the app: 5 couriers × $10 = $50 a month ($600 a year) if Core is not already in your Workspace plan.

## Conclusion

AppSheet is the fastest route to an internal app built on a spreadsheet. It is a work tool for staff, not a branded app for customers. Pick one process (orders, a stock count or a checklist) and test it with 10 test users. We will help you decide which process to automate first in a free audit at Level Marketing.

## More on this topic

- [Google Sheets for marketers: 6 tools around one leads table](/en/blog/google-sheets-for-marketers/)
- [What is Google Forms: surveys, quizzes and Telegram alerts](/en/blog/google-forms-for-business/)
- [Airtable explained: pricing, AI and alternatives for business](/en/blog/airtable-for-business/)
