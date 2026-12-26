---
title: What is Google Apps Script and how to use it: examples
description: What is Google Apps Script and how to use it: your first script, triggers, official quotas, a ready code sample and a business scenario.
date: 2026-12-26
slug: what-is-google-apps-script-and-how-to-use-it
type: article
tags: Google Apps Script, automation, Google Sheets, business
key: google-apps-script-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Google Apps Script is a platform for automating Google Workspace services with code: Sheets, Docs, Forms, Gmail, Calendar and Drive. It uses modern JavaScript, the editor opens in a browser with nothing to install, and scripts run on Google’s servers to do repetitive work for you.

## Why use Apps Script

It helps where built-in functions stop: emailing on a new enquiry, creating a document from a template, collecting a daily report. According to the [official overview](https://developers.google.com/apps-script/overview), you can add custom functions to Sheets, Docs and Forms, build web apps and make add-ons.

You do not need to be a professional developer, but you do need to follow the logic and check the code.

## Types of scripts

| Type | Example | When it fits |
|---|---|---|
| Bound to a file | a menu button in a sheet | work on one file |
| Standalone project | a separate project in Drive | several files |
| Web app | an address that receives enquiries | linking an outside service |
| Add-on | an extension others install | a team or a product |

## Writing your first script

1. Open a Google Sheets file.
2. From the Extensions menu choose Apps Script.
3. Paste the code below and save.
4. Run the function, read the permissions and approve them.
5. Check the result in the sheet.

```javascript
function markNewLeads() {
  const sheet = SpreadsheetApp.getActiveSheet();
  const data = sheet.getDataRange().getValues();
  for (let i = 1; i < data.length; i++) {
    if (data[i][0] && !data[i][3]) {
      sheet.getRange(i + 1, 4).setValue('new');
    }
  }
}
```

It writes “new” in rows that have a name in column A and an empty column D. Try it on a copy first.

## Triggers and limits

A trigger runs a script on a schedule or on an event, such as a form submission. From the [official quota page](https://developers.google.com/apps-script/guides/services/quotas), as of December 2026:

| Limit | Consumer gmail account | Google Workspace |
|---|---|---|
| Email recipients (MailApp) | 100 a day | 1,500 a day |
| Total trigger runtime | 90 minutes a day | 6 hours a day |
| URL Fetch calls | 20,000 a day | 100,000 a day |
| Single execution | 6 minutes | 6 minutes |

Quotas can change. When exceeded, the script stops with an error.

## From Level Marketing's experience: a lead sheet and a reminder

Level Marketing is a marketing agency in Tashkent with more than 25 specialists and over 30 brands as clients. We check ad results with a plan-versus-actual report and present the monthly report in person at the client’s office, which needs a clean sheet.

We suggest lead sheet columns for date, source, owner, status and time of first reply. If a script flags rows unanswered for more than 30 minutes, the half-hour reply rule starts to work in practice. Across our ad accounts, B2B and production leads average $1.89, and losing one is a pity. To check how your ads and sheet connect, [book a free audit](/en/request/). After a week, compare unanswered leads by source to see where the reminder matters most, and start there.

## Example: a Telegram alert (illustrative)

A furniture showroom in Tashkent collects measurement requests by form. On each new response a script messages the responsible person in Telegram. You need a bot token and chat ID; keep the token in Script Properties, not in the code. [What is an API](/en/blog/what-is-an-api/) explains how such links work.

Time estimate (illustrative): 12 requests a day at 2 minutes each is 24 minutes, about 10 hours over 26 working days.

## A script review checklist

- Which files and data does it ask to access?
- Are any tokens or passwords written into the code?
- Was it tried on a copy?
- Who is told when it fails?
- What happens if the employee who owns it leaves?

Never run code found online that you do not understand, especially if it sends mail or deletes files.

## When another tool is better

If you do not want to code, a ready chain such as [Zapier AI](/en/blog/zapier-ai-for-business/) is easier. In a Microsoft setup [Power Automate](/en/blog/what-is-power-automate-and-how-to-use-it/) fits. With a lot of data and several people working at once, consider a CRM or database instead of a sheet.

## Three more ideas

| Idea | Trigger | Result |
|---|---|---|
| Contract from a template | row added | a Docs file |
| Daily report | every morning | yesterday’s sales by email |
| Meeting | date from a form | Calendar event |

Each is a small script, but watch the quotas: a consumer account is limited to 100 email recipients a day. This route does not suit mass messaging to customers, which needs a separate channel with consent.

## Writing code with AI

You can ask an AI assistant for a script. A ready prompt:

> Write Apps Script for Google Sheets. Column A is name, B phone, C arrival date, D status. Highlight rows with no status for more than 24 hours in yellow and email me one summary. Comment each step.

Test on a copy, check it does not request unnecessary permissions and never paste real customer data into the prompt. Ask about lines you do not understand so you know where to change them later.

## When something fails

The executions history in the editor shows the error text. Frequent causes are a deleted column, a revoked permission, an exhausted quota or a run over 6 minutes. Process large data in chunks.

## Questions and answers

### Is Apps Script paid?

You use it with a Google account and the limits show in the quotas. Workspace plan prices are separate.

### Which language do I need?

JavaScript; basic syntax is enough.

### Can I write it on a phone?

The editor runs in a browser, but a computer is far easier.

### Who does a script give my data to?

It acts within the permissions you grant; check any line that sends data to an outside address.

## Conclusion

Google Apps Script cheaply automates spreadsheet routine. Start small, mind the quotas and test on a copy. If ad enquiries slip away, a [free audit](/en/request/) helps.

## More on this topic

- [Google Sheets for marketers: 6 tools around one leads table](/en/blog/google-sheets-for-marketers/)
- [What is Power Automate and how to use it: first flow](/en/blog/what-is-power-automate-and-how-to-use-it/)
- [Google Workspace pricing: plans, 8-user cost and admin basics](/en/blog/google-workspace-for-business/)
