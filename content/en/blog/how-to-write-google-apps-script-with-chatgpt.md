---
title: How to write Google Apps Script with ChatGPT: a guide
description: How to write Google Apps Script with ChatGPT: the brief, ready prompts, a code sample for Sheets, triggers, quotas and how to test safely.
date: 2026-12-27
slug: how-to-write-google-apps-script-with-chatgpt
type: article
tags: Apps Script, Google Sheets, ChatGPT, automation
key: suniy-intellekt-bilan-google-apps-script-yozish
rubric: biznes
cohort: biz3
---

To write Google Apps Script with ChatGPT, describe your sheet and column names, when the script should run and what result you expect. Paste the code into Extensions, then Apps Script, test it on a copy of the spreadsheet, read the permissions it requests and only then use it for real work.

## What Apps Script does and where AI helps

Apps Script links Google Sheets, Docs, Forms and Gmail using JavaScript. AI writes a first draft, explains errors and makes changes. For the service itself read [what Google Apps Script is](/en/blog/what-is-google-apps-script-and-how-to-use-it/).

| Task | Script type |
|---|---|
| Build a report from a menu button | Ordinary function |
| Send a reminder each morning | Time-driven trigger |
| Add a date when a cell changes | Simple `onEdit` trigger |
| Notify on a form answer | Installable trigger |

## How to write the brief

A full description leaves the model less to guess.

1. `Google Sheet, tab Requests: A is date, B is name, C is status. Write an Apps Script that finds rows marked New for more than one day and emails me one summary. Comment each step.`
2. `First make the script only log the email text without sending. Keep test mode in a separate variable.`
3. `Which permissions will this code ask for and why? Remove unnecessary ones.`
4. `The log shows this error: [text]. Explain the cause and give corrected code.`
5. `Speed it up by reading the whole range in one call.`

## Code sample: time stamp on status change

When column C changes on the Requests tab, the time is written to column D.

```
function onEdit(e) {
  const sh = e.range.getSheet();
  if (sh.getName() !== 'Requests') return;
  if (e.range.getColumn() !== 3 || e.range.getRow() === 1) return;
  sh.getRange(e.range.getRow(), 4).setValue(new Date());
}
```

Illustrative example: a manager changes row 5 to "Called", and D5 shows the current time, which lets you measure speed of first contact. If several cells are pasted at once, this simple code marks only the first row, so ask the AI to handle that case too.

## From Level Marketing's experience: a reminder is part of the process

Level Marketing is a three-year-old agency in Tashkent with more than 25 specialists and over $600,000 of ad budgets managed in Meta accounts. We work to a rule of replying to a lead within 30 minutes, and our own CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads with no call.

The takeaway for a small business: before you have a CRM, a time stamp and a daily reminder script can be a first step. Yet if nobody has agreed in writing who receives the email and what they do next, it just piles up. Set one owner, one deadline and one action. To review your lead flow together with advertising results, [request a free audit](/en/request/).

## Running the code

1. Make a copy of the spreadsheet.
2. Open Extensions, then Apps Script.
3. Paste the code, save, choose the function and press Run.
4. Read what the script asks to access in the permission window.
5. Check results and errors in the execution log.

There are two kinds of triggers: [simple triggers](https://developers.google.com/apps-script/guides/triggers) cannot use services that need authorisation, such as sending mail. Email needs an [installable trigger](https://developers.google.com/apps-script/guides/triggers/installable), which runs as the person who created it.

## Quotas and common mistakes

[Google's quotas](https://developers.google.com/apps-script/guides/services/quotas) as of December 2026 are below; they can change.

| Limit | gmail.com | Google Workspace |
|---|---|---|
| One execution | 6 minutes | 6 minutes |
| Custom function | 30 seconds | 30 seconds |
| Email recipients per day | 100 | 1,500 |
| Total trigger runtime per day | 90 minutes | 6 hours |

AI often writes loops that read cells one at a time. For large sheets ask it to read the range once with `getValues()`. Another common mistake is a guessed tab name, so supply it yourself.

## Safety

Keep passwords and API keys out of the code. Do not authorise a copied script you do not understand, since it may gain access to mail and files. Give the model column names and invented samples, not your customer list.

## Keeping the script working

A script rarely breaks on day one; it breaks when somebody renames a tab or inserts a column. Note on a service sheet which tab and column names the code relies on, and ask colleagues not to change them without telling you. Look at the execution history once a week, because errors show up there before anyone notices missing emails. Before a change, copy the working version of the code, then ask the AI to edit it and compare the two.

## Questions and answers

### Is Apps Script paid?

You can write and run scripts with a Google account, within quotas. Paid external APIs are billed separately.

### What if I do not understand the code?

Ask for a plain explanation of each line. Show any script that touches money or customer emails to a developer.

### Why does my script not run by itself?

The trigger may be missing, permissions not granted or the quota used up. Check the execution history.

### Will this code work in Excel?

No. Excel uses VBA or Office Scripts; see [VBA macros with AI](/en/blog/how-to-write-an-excel-vba-macro-with-ai/).

## Summary

Start small: one tab, one trigger, one result. Test in a dry-run mode, read the permissions and leave a short note in the sheet describing what the script does.

## More on this topic

- [What is Google Apps Script and how to use it: examples](/en/blog/what-is-google-apps-script-and-how-to-use-it/)
- [How to connect ChatGPT to Google Sheets: 3 methods](/en/blog/how-to-connect-chatgpt-to-google-sheets/)
- [How to write an Excel VBA macro with AI: prompts, code](/en/blog/how-to-write-an-excel-vba-macro-with-ai/)
