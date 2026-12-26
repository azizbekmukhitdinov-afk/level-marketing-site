---
title: How to send spreadsheet reports to Telegram automatically
description: How to send spreadsheet reports to Telegram automatically: Apps Script, Python and n8n methods, copyable code, scheduling and protection against failures.
date: 2026-12-27
slug: how-to-send-spreadsheet-reports-to-telegram-automatically
type: article
tags: spreadsheets, Telegram, reporting, automation
key: excel-dan-telegramga-hisobotni-avtomatik-yuborish
rubric: biznes
cohort: biz3
---

To send spreadsheet reports to Telegram automatically, move the file to Google Sheets and schedule Apps Script, run a Python script on a computer through a task scheduler, or build a flow in n8n. All three need a Telegram bot and the recipient's chat ID.

## Which method fits

| Method | Fits when | Limit |
|---|---|---|
| Google Sheets + Apps Script | the file can live in the cloud | check formulas after moving |
| Python + scheduler | the file stays on a computer | computer must be on |
| n8n or Make | several sources combine | setup and plan |

Without coding skills the first is easiest. If the file must not leave the office computer, take the second.

## Bot and chat ID

1. Create a bot with [@BotFather](https://core.telegram.org/bots/features#botfather) and get the token.
2. Add the bot to the report group or message it privately.
3. Take the chat ID from the `getUpdates` response or the Telegram Trigger output in n8n.

The token is a password, so never put it in a file you forward. Under the [Bot API documentation](https://core.telegram.org/bots/api) a text message holds up to 4096 characters and a bot can send files up to 50 MB.

## Method 1: Google Sheets and Apps Script

Upload the Excel file to Google Drive and open it as a Google Sheet. On a "Report" tab put figure names in column A and values in column B. Then open Extensions → Apps Script and paste:

```javascript
function sendReport() {
  const p = PropertiesService.getScriptProperties();
  const rows = SpreadsheetApp.getActive()
    .getSheetByName('Report').getDataRange().getDisplayValues();
  const text = 'Daily report\n' +
    rows.map(r => r[0] + ': ' + r[1]).join('\n');
  const res = UrlFetchApp.fetch('https://api.telegram.org/bot' +
    p.getProperty('TOKEN') + '/sendMessage', {
    method: 'post',
    payload: { chat_id: p.getProperty('CHAT_ID'), text: text },
    muteHttpExceptions: true
  });
  if (res.getResponseCode() !== 200) {
    throw new Error('Telegram: ' + res.getContentText());
  }
}
```

Put `TOKEN` and `CHAT_ID` in script properties in the project settings, not in the code. Run the function once by hand and grant access.

Scheduling: Triggers → Add Trigger → time-driven. [Google's guide](https://developers.google.com/apps-script/guides/triggers/installable) says start times shift slightly: a 9 a.m. trigger may fire between 9 and 10, then keeps that time. More in [what Apps Script is](/en/blog/what-is-google-apps-script-and-how-to-use-it/).

## Method 2: Python and a scheduler

The computer needs Python with `openpyxl` and `requests`.

```python
import os, requests, openpyxl

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'report.xlsx')
wb = openpyxl.load_workbook(path, data_only=True)
ws = wb['Report']
lines = [f'{a}: {"no data" if b is None else b}'
         for a, b in ws.iter_rows(max_col=2, values_only=True) if a]
try:
    r = requests.post(
        f"https://api.telegram.org/bot{os.environ['TG_TOKEN']}/sendMessage",
        data={'chat_id': os.environ['TG_CHAT'], 'text': '\n'.join(lines)},
        timeout=30)
except requests.RequestException:
    raise SystemExit('Telegram: network error') from None
if not r.ok:
    raise SystemExit(f'Telegram error: {r.status_code} {r.text}')
```

Save the script as `report.py` in the same folder as the spreadsheet. `data_only=True` reads the result Excel saved for each formula; a file never recalculated and saved in Excel may show blanks. To run it daily at 9:00 on Windows, use the [schtasks command](https://learn.microsoft.com/en-us/windows/win32/taskschd/schtasks) with your own paths: `schtasks /Create /SC DAILY /ST 09:00 /TN report /TR "C:\Python\python.exe C:\report\report.py"`. On macOS and Linux, add `0 9 * * * /usr/bin/python3 /home/user/report/report.py` through `crontab -e`. Set `TG_TOKEN` and `TG_CHAT` as user environment variables on Windows, or as `TG_TOKEN=...` lines above the schedule in cron, which does not see your terminal's variables. Point to the Python that has the libraries installed. A switched-off computer sends nothing. Use `sendDocument` to forward the file itself.

## Method 3: an n8n flow

Connect a schedule trigger, file reading (for example from OneDrive or Google Drive), text preparation and a Telegram node. It suits several sources. See [n8n explained](/en/blog/n8n-for-business/), and for AI summaries [daily reporting with an AI agent](/en/blog/how-to-automate-daily-reporting-with-an-ai-agent/).

## From Level Marketing's experience: short, with one action

Level Marketing is a marketing agency in Tashkent with three years of work, trusted by more than 30 brands. We present monthly reports in person at the client's office.

Our advice: do not cram the whole table into a daily message. Five figures and a summary line are enough, with detail kept in the file. In an ad report put spend, leads and cost per lead side by side. Across our accounts the average lead-form cost is $0.49 for clinics, $1.59 for education and $4.39 for furniture and interiors, so the same number is good in one niche and expensive in another.

Our standard is a reply to a lead within 30 minutes, so add a line for uncalled leads. To connect reporting with advertising, [request a free audit](/en/request/).

## Making the text readable

Separate large numbers, state units, skip empty rows, put the date first and mark gaps against plan. Illustrative example:

> Report 27.12
> Leads: 18 (plan 25)
> Uncalled: 4
> Sales: 3, 2,400,000 soums
> Action: call the uncalled by 11:00

## Errors and protection

- **401:** token wrong or revoked.
- **400 chat not found:** wrong chat ID or the bot is not in the group.
- **Blank values:** formula not recalculated or tab renamed.
- **No report:** trigger disabled or computer off.

To notice silence, ask an owner to speak up when nothing arrives. Sending script errors to a separate chat helps. Keep customer names and phones out of the group; totals are enough.

## Preparing the sheet

Make a separate "Report" tab that pulls only the rows to send with formulas. Reading working tabs directly is risky: someone adds a column and the report breaks. Agree that tab and column names stay fixed. Send to a test chat for a week before moving to the group.

## Questions and answers

### Does Excel have a built-in Telegram button?

We do not describe one; use one of the three methods.

### Can I send a chart?

Yes, as an image or file with `sendPhoto` or `sendDocument`, after preparing the image.

### Can it post to several groups?

Yes, loop over chat IDs, but check who should see which figures.

### Does a bot cost money?

Creating one is free; platform or server costs are separate.

## The short version

Apps Script for a small sheet, Python for a local file, n8n for several sources. Start with a test chat and an error alert. A free audit can help decide which figures matter.

## More on this topic

- [What is Google Apps Script and how to use it: examples](/en/blog/what-is-google-apps-script-and-how-to-use-it/)
- [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/)
- [Weekly report template: one page that gets read](/en/blog/weekly-report-template/)
