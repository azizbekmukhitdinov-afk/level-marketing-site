---
title: How to automate daily reporting with an AI agent
description: How to automate daily reporting with an AI agent: data sources, a sheet that does the maths, ready prompts, Telegram delivery and how to verify figures.
date: 2026-12-27
slug: how-to-automate-daily-reporting-with-an-ai-agent
type: article
tags: AI agent, reporting, automation, business
key: ai-agent-bilan-har-kunlik-hisobot-yigishni-avtomatlashtirish
rubric: biznes
cohort: biz3
---

To automate daily reporting with an AI agent, collect figures from your CRM, ad account and till into a sheet, let formulas calculate the differences, and have the agent write a short summary that is sent to Telegram at a set time. The spreadsheet counts, the agent explains and flags what needs attention.

## Decide the report first

Before any agent, write down what the manager should see. Five to seven figures readable in a minute are enough. More numbers mean less use.

| Figure | Source | Compare with |
|---|---|---|
| New leads | CRM | yesterday and 7-day average |
| Leads with no call | CRM | should be 0 |
| Sales count and value | till or CRM | plan |
| Ad spend | ad account | budget |
| Cost per lead | spend / leads | monthly average |
| Issues | staff notes | open questions |

For a ready form, take [the weekly report template](/en/blog/weekly-report-template/) and cut it to a daily version.

## How the flow works

There are five links.

1. **Sources:** CRM, ad account, till and team notes.
2. **Sheet:** each source writes to its own tab with a date.
3. **Calculation tab:** formulas work out changes and averages.
4. **Agent:** reads the finished figures and writes a five-line summary.
5. **Delivery:** to Telegram on schedule.

Tools include Google Sheets with Apps Script, n8n or Make. Delivery is covered in [sending spreadsheet reports to Telegram](/en/blog/how-to-send-spreadsheet-reports-to-telegram-automatically/), and the platform in [n8n explained](/en/blog/n8n-for-business/).

## Prompts for the agent

**Prompt 1, daily summary:** "Below are today's figures, yesterday's and the 7-day average. In five lines say what is good, what is bad and who does what today. Use only these numbers and do not invent causes."

**Prompt 2, anomalies:** "Which figures differ from average by more than 30%? Ask one checking question for each."

**Prompt 3, completeness:** "Are there blank or impossible values (negative numbers, future dates)? List them."

**Prompt 4, notes:** "Extract unresolved problems and owners from the notes. If no deadline is given, write no deadline."

## Sample input and output

Illustrative example: input is 18 leads against an average of 25, 4 with no call, 600,000 soums spent and a cost per lead of 33,300 soums against 24,000.

Output: "Leads are 28% below average and cost per lead is up. Four enquiries have no call, so the manager should reach them by 11:00. Before changing ads, check whether one of them has stopped."

If the agent offers a cause anyway, require the word "assumption".

## Verifying the numbers

A model can slip on arithmetic, so the sheet calculates totals and percentages and the agent only reads them. For two weeks compare the report with the source by hand. Put the data date and time in every message. If a source fails, the report should say "no data", not zero, because those differ.

Do not send customer names or phone numbers to the model; totals are enough. Give the agent no edit rights: see [permissions not to give an AI agent](/en/blog/what-permissions-not-to-give-an-ai-agent/).

## Structure of the sheet

One row per day, with column names you never change, because formulas and the agent rely on them: date, leads, uncalled leads, ad spend, sales, note. Calculate the 7-day average with AVERAGE over the last seven rows, and add a condition so cost per lead does not break on a zero. If ads are billed in dollars and the till is in soums, keep a rate column and say which day it belongs to.

## Where it breaks

A source key expires, someone renames a column, data arrives late or a limit is hit. The report can then be silently wrong, so end each message with "last updated" and a time.

## From Level Marketing's experience: a report should lead to a decision

Level Marketing is a marketing agency in Tashkent with three years of work. We present the monthly report in person at the client's office, and a specialist's bonus depends on the client renewing.

Our advice from that: an automatic daily note does not replace a monthly review, it surfaces problems sooner. End each report with one action. Read cost per lead by niche: across our accounts the average is $1.59 in education, $4.39 in furniture and interiors and $0.39 for electronics stores.

Our standard is to reply to a lead within 30 minutes, so put "leads with no call" on the first line. To set up the chain from ad to report, [request a free audit](/en/request/).

Show ad figures and sales side by side, so a gap in handling leads is visible.

## Rollout by week

Week one, fill the report by hand and watch which lines the manager reads. Week two, connect automatic loading. Week three, add the agent's summary. Week four, delete unused figures. You end up automating a report people actually read.

Name an owner who checks the source and investigates when no message arrives. Send error alerts to a separate chat, or silence will look like "all fine".

## Questions and answers

### Do I need an agent, or is plain automation enough?

A simple script can forward numbers. An agent helps when you need explanations and text analysis.

### When should it be sent?

Before the manager decides things, usually in the morning or at day's end.

### What if there is no CRM?

Have staff fill in one daily form first, then automate.

### What does it cost?

It depends on the tool plan and model requests; a short daily summary uses few tokens, so check the official price.

## The short version

The sheet calculates, the agent explains, a person decides. Start with a short format, a reliable source and an error alert. A free audit can help choose which figures to track.

## More on this topic

- [Weekly report template: one page that gets read](/en/blog/weekly-report-template/)
- [AI for business reports: a weekly owner report template](/en/blog/ai-for-reports/)
- [n8n explained: business automation, pricing and lead → CRM flow](/en/blog/n8n-for-business/)
