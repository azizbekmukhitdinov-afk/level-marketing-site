---
title: How to connect ChatGPT to Google Sheets: 3 methods
description: Connect ChatGPT to Google Sheets with the official add-on, a file upload or Apps Script and the API. Setup steps, costs and data safety for small teams.
date: 2026-12-27
slug: how-to-connect-chatgpt-to-google-sheets
type: article
tags: ChatGPT, Google Sheets, Apps Script, automation
key: google-sheets-ga-chatgpt-ni-ulash-yollari
rubric: biznes
cohort: biz3
---

There are three ways to connect ChatGPT to Google Sheets: install the official ChatGPT add-on from OpenAI, export the sheet and upload the file to a chat, or send requests to the OpenAI API with Apps Script. The add-on is enough for most people; the API is for repeated automated processing.

## Which method to choose

It depends on how often the task repeats.

| Method | Good for | Separate payment | Code |
|---|---|---|---|
| Official add-on | Questions inside the sheet, formulas, cleanup | Within ChatGPT plan limits | No |
| File upload | One-off analysis | Within ChatGPT plan limits | No |
| API with Apps Script | Hundreds of rows under one rule | API billed separately | Yes |

## Installing the official add-on

The add-on is listed in Google Workspace Marketplace [under OpenAI](https://workspace.google.com/marketplace/app/chatgpt/870214997678) and, per the [help article](https://help.openai.com/en/articles/20001063-chatgpt-for-excel-and-google-sheets), works on Free, Go, Plus, Pro and business plans as of December 2026. Free and Go have limited usage.

1. Install ChatGPT from the Marketplace and read the permissions it asks for.
2. Open a Google Sheet.
3. Open ChatGPT from the Extensions menu.
4. Sign in with your OpenAI account and type requests in the side panel.

Many add-ons have similar names, so confirm that the developer is OpenAI. Note that spreadsheet chats do not appear in your ChatGPT history and do not use its memory. In a company account an administrator may need to enable it.

## What to ask in the side panel

Name the sheet, the columns and where the result should go.

- `On the Leads sheet, write a formula in column D that puts the phones from column C into one format.`
- `From the Sales sheet, build a summary by month and branch on a new sheet. Leave the source data untouched.`
- `Explain the formula in F2 in plain words and list the cases where it would fail.`
- `Sort the comments in column B into price, delivery, quality and other.`

Make a copy of the sheet before letting anything edit it. More formula techniques are in [AI for spreadsheets](/en/blog/ai-for-spreadsheets/).

## From Level Marketing's experience: what a lead sheet can and cannot do

Level Marketing is a three-year-old marketing agency in Tashkent with more than 25 specialists, and over 30 brands trust us. Lead sheets are familiar ground, since replying to a lead within 30 minutes is a rule we work by. AI inside a sheet can categorise comments, but it will not call the customer.

So we advise creating columns for request time, first contact time, owner and status first, then asking for a formula that highlights rows delayed by more than half an hour. Our own CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads with no call, which reflects the same idea: do not leave follow-up to memory. To see where advertising enquiries get lost, [request a free audit](/en/request/).

## Connecting through the API and Apps Script

Here the sheet itself sends a request to OpenAI. The API is [billed separately](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform) from a ChatGPT subscription, so buying Plus does not make API calls free. Check payment options and availability in Uzbekistan on the official pages.

In the sheet open Extensions, then Apps Script, and paste the function below. Never write the key in the code: store it in Script Properties as `OPENAI_KEY`, and set `MODEL` to a current model name from the documentation.

```
function askAI(prompt) {
  const p = PropertiesService.getScriptProperties();
  const res = UrlFetchApp.fetch('https://api.openai.com/v1/responses', {
    method: 'post',
    contentType: 'application/json',
    headers: {Authorization: 'Bearer ' + p.getProperty('OPENAI_KEY')},
    payload: JSON.stringify({model: p.getProperty('MODEL'), input: prompt})
  });
  const data = JSON.parse(res.getContentText());
  return data.output.flatMap(o => o.content || []).map(c => c.text || '').join('');
}
```

Call it from a cell as `=askAI("Categorise this review: " & A2)`. A custom function may run for [no more than 30 seconds](https://developers.google.com/apps-script/guides/services/quotas), and every recalculation can become a new paid request. Paste finished answers as values. For hundreds of rows, a script started from a menu works better than a function in each cell.

## Keeping cost and data under control

- Set a spending limit in the API account and test on 10 rows first.
- Do not give outsiders edit access to a sheet with a key, because anyone who can see the script can use it.
- Leave phones, passport data and card numbers out of prompts.
- Spot-check answers by hand.

See [AI data privacy](/en/blog/ai-data-privacy/) for the rules on sensitive information.

## Questions and answers

### Can I use ChatGPT in Google Sheets for free?

The official add-on works on the free plan with limits. The API route costs money.

### Are third-party add-ons risky?

Each has its own permissions and pricing. Before installing, check the developer, where data is sent and the privacy policy.

### Can the add-on see my spreadsheet?

Yes. To work, it may send the relevant content to OpenAI and Google. Get permission before using it on confidential sheets.

### Can I set up the API without coding skills?

ChatGPT can explain a short function, but one named person should own the key and the costs.

## Summary

Start with the official add-on on a copy of your sheet. If the same operation repeats daily across hundreds of rows, consider the API and cap spending in advance. To understand the scripting side, read [what Google Apps Script is](/en/blog/what-is-google-apps-script-and-how-to-use-it/).

## More on this topic

- [What is Google Apps Script and how to use it: examples](/en/blog/what-is-google-apps-script-and-how-to-use-it/)
- [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/)
- [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/)
