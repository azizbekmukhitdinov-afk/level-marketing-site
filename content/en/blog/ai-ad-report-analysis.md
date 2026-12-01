---
title: Analysing ad reports with AI: anomalies, CPL and decisions
description: How to export an Ads Manager report, ask AI to find anomalies and explain CPL changes, check its arithmetic and turn the findings into decisions with a simple table.
date: 2026-12-01
slug: ai-ad-report-analysis
type: article
tags: AI, ad reports, CPL, Meta Ads, analytics
key: ai-bilan-reklama-hisoboti-tahlili
rubric: target
---

An ad account with ten campaigns and forty ads produces more numbers than an owner can read on a Monday morning. AI can read the whole table in seconds and say where something changed. It can also confidently explain a change with a wrong calculation. This article shows how to export a report, which prompts to use, how to check the answer and how to turn it into decisions.

## What AI adds, and where it fails

AI is good at three things in an ad report: finding outliers among dozens of rows, comparing two periods, and explaining a change in plain language. It is weak at arithmetic over large tables (it may sum incorrectly), it doesn't know what happened outside the table (a price change, a sales manager on holiday, a site that was down), and it doesn't know your business's real goal. That's why AI gives hypotheses, while the decision is made by someone who knows the context.

Before using AI, make sure the report itself contains the right numbers; see [what an advertising report should include](/en/blog/what-an-ad-report-should-include/).

## Step 1. Export the right data

In Ads Manager you can export the table you see to a spreadsheet file (CSV or Excel; the export menu sits above the table). What gets exported is what is on screen, so prepare the view first.

- **Level:** ads, not campaigns. Problems usually sit in one creative or one ad set.
- **Period:** two equal periods, for example the last 7 days and the previous 7 days. Or one month broken down by day.
- **Columns:** spend, impressions, reach, frequency, CPM, link clicks, CTR (link), results, cost per result. For lead forms add leads; for messages, conversations started. Column sets are covered in [Meta Ads reporting columns](/en/blog/meta-ads-reporting-columns/).
- **Breakdown:** by day for trend analysis; by placement, age or region only when you need it ([Meta ads breakdowns](/en/blog/meta-ads-breakdowns/)).

An ad report usually contains no personal data of customers, but lead files do. Don't upload lead files with names and phone numbers into an AI tool; work with aggregated statistics.

## Step 2. Understand the CPL formula before asking AI

Cost per lead is not one number, it's a chain:

| Link | Formula | What moves it |
|---|---|---|
| CPM | Spend ÷ impressions × 1,000 | Auction, audience size, season, competition |
| CTR | Clicks ÷ impressions | Creative, offer, frequency, creative fatigue |
| Conversion to lead | Leads ÷ clicks | Form or landing page, offer, speed of loading |
| CPL | CPM ÷ (1,000 × CTR × conversion) | All three together |

If CPL rose, one of the three links got worse. AI's job is to show which one. The basics of lead cost are in [cost per lead (CPL)](/en/blog/cost-per-lead-cpl-how-to-lower/).

## Step 3. Prompts that work

Give AI context, the data and a strict format. Three prompts cover most weekly reviews.

**Anomalies.**

> Below is a Meta Ads export, ad level, two periods. Our goal: leads through a lead form, target CPL 30,000 soums. Find: 1) ads whose CPL is more than 50% above the account average; 2) ads with frequency above 3 and falling CTR; 3) ads that spent more than 10% of the budget with zero leads. For each, give the ad name, the numbers and one hypothesis. Show your calculations. Don't invent data that is not in the file.

**CPL change.**

> Compare period 1 and period 2 for the whole account and for each campaign. Decompose the change in CPL into changes in CPM, CTR and click-to-lead conversion. Present a table: metric, period 1, period 2, change in %. Then say which link explains most of the change.

**Decision draft.**

> Based on the analysis, suggest actions for each ad: keep, change creative, reduce budget, turn off, test. Rules: don't turn off an ad with fewer than 1,000 impressions; don't judge an ad set in the learning phase; budget changes no more than 20% at once. Mark each suggestion as "certain" or "needs checking".

The rules in the last prompt are your own; adjust the thresholds to your account. AI follows explicit rules much better than it invents them.

## Step 4. Sanity checks: 10 minutes that save the budget

Never act on AI's analysis without these checks.

- **Totals.** Total spend and total leads in AI's answer must match Ads Manager. If they differ, AI read the file wrong.
- **Spot recalculation.** Recalculate CPL for two or three ads yourself in the spreadsheet.
- **Small numbers.** An ad with 2 leads and a CPL of 90,000 isn't an anomaly; it's noise. Ask AI to ignore rows below a threshold.
- **Attribution.** Make sure both periods use the same attribution setting, otherwise the comparison is meaningless.
- **CRM.** Leads in the account and in CRM often differ. If the account says 120 and the CRM says 90, analyse the 90; see [Ads Manager leads don't match your CRM](/en/blog/ad-leads-vs-crm-mismatch/).
- **Outside events.** Ask the sales team: did prices change, did the phone line work, was there a holiday?

## Worked example

An illustrative example. One campaign, same budget in two weeks: 3,000,000 soums each.

| Metric | Week 1 | Week 2 | Change |
|---|---|---|---|
| CPM | 30,000 soums | 36,000 soums | +20% |
| Impressions | 100,000 | 83,333 | −17% |
| CTR | 1.2% | 0.9% | −25% |
| Clicks | 1,200 | 750 | −38% |
| Click-to-lead conversion | 10% | 10% | 0% |
| Leads | 120 | 75 | −38% |
| CPL | 25,000 soums | 40,000 soums | +60% |

Decomposition: CPL is CPM divided by CTR and conversion. CPM grew 1.2 times, CTR fell to 0.75 of its level, so CPL grew 1.2 ÷ 0.75 = 1.6 times, that is +60%. Conversion didn't change, so the form is not the problem. Most of the growth comes from CTR, and the frequency column showed 3.4 in week 2 against 1.9 in week 1. The likely cause is [creative fatigue](/en/blog/creative-fatigue/); the decision is to add two new creatives and check again in 5–7 days. The CPM growth is partly the season and partly the falling CTR, which the auction penalises.

An AI tool may produce exactly this conclusion. Your job is to check the arithmetic (it takes two minutes in a spreadsheet) and confirm with the sales team that nothing else changed.

## Step 5. The decision table

Turn the analysis into actions with clear triggers.

| Signal | Likely cause | Action |
|---|---|---|
| CTR falls, frequency above 3 | Creative fatigue | New creatives, keep the offer |
| CPM rises, CTR stable | Auction, season, narrow audience | Wider audience, check the season, don't panic for a week |
| CTR stable, conversion falls | Form, landing page, offer | Check form, page speed, the offer |
| CPL normal, CRM says leads are poor | Wrong audience or too easy a form | Add a qualifying question, check the targeting |
| One ad takes most of the budget without leads | Algorithm's choice failed | Turn off, test new variants |
| Everything stable | — | Don't touch; scale gradually |

The last row matters: AI tends to suggest changes even when none are needed. A stable campaign is a result.

## How we use reports

At Level Marketing, each month ends with a report presented in the client's office: plan against actual, from point A to point B. AI speeds up the preparation, but the conclusions are made by the specialist who knows the account, the client and the sales team.

## Questions and answers

### Which AI tool is best for analysing ad reports?

Any assistant that accepts spreadsheet files and can run calculations. The tool matters less than the prompt and the checks. If a tool can execute code over the file, its arithmetic is usually more reliable than "mental" calculation.

### How often should I analyse the report with AI?

Weekly for a quick anomaly check, monthly for a full review with plan versus actual. Daily analysis usually leads to too many changes and resets learning.

### Can AI manage the budget automatically?

Ad platforms already have their own automatic optimisation. Giving a separate AI direct control over budgets without human approval is risky: one wrong reading of the data can spend the month's budget. Use AI for analysis and suggestions, keep approval with a person.

### What if AI's numbers don't match Ads Manager?

Discard the analysis and find the reason: wrong file, mixed periods, merged columns, decimal commas. Then ask AI to show the formulas it used and recheck.

## Conclusion

AI turns a large ad table into a short list of anomalies and hypotheses in minutes. That's useful only with good data, a clear CPL formula, strict prompts and a 10-minute check of the arithmetic. The decision stays with a person who knows what happened outside the table. If you want a second look at your ad account, Level Marketing offers a free audit — we'll show where the budget is lost and what to change first.

## More on this topic

- [Ad frequency: how many times should one person see your ad?](/en/blog/ad-frequency/)
- [Meta attribution window: how to read results in your report](/en/blog/meta-attribution-window/)
- [What is CTR: how to calculate and improve click-through rate](/en/blog/what-is-ctr/)
