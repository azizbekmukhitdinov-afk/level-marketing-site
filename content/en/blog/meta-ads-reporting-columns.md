---
title: Meta Ads reporting columns: sets for leads, messages and sales
description: How to build column presets in Ads Manager, write custom metrics and set up a saved report that lands in the business owner's inbox every week.
date: 2026-12-01
slug: meta-ads-reporting-columns
type: article
tags: Meta Ads, Ads Manager, reporting, metrics, paid social
key: meta-hisobot-ustunlari
rubric: target
---

A business owner who opens Ads Manager usually sees the same picture: dozens of columns, a number called "Results" and a table that does not say which of it matters. The problem is not missing data but too much of it. This guide shows how to build a separate column preset for three campaign types — leads, messages and sales — how to write custom metrics, and how to set up a report the owner receives automatically every week.

## Why the default "Performance" preset is not enough

The default preset is the same for everyone: results, reach, impressions, cost per result, amount spent. But the "Results" column counts something different in every campaign. In a lead campaign it is a submitted form, in a messages campaign a started conversation, in a traffic campaign a link click. When campaigns with different objectives sit side by side, you cannot add up "Results" — that is adding apples to pears.

The second problem is that the steps in between are invisible. You see that CPL went up, but why: fewer people click (low [CTR](/en/blog/what-is-ctr/)), people click and abandon the form, or impressions got more expensive? To answer that, every funnel step needs its own column.

The third problem is that the ad account does not know about sales. A lead in Ads Manager and a qualified lead in the CRM are different things. We covered why the numbers diverge in [Ads Manager leads vs CRM](/en/blog/ad-leads-vs-crm-mismatch/); here we look at what you can do inside the account.

## How to save a column preset

In the Ads Manager table, open the "Columns" menu and choose "Customize columns". Tick the metrics you need, drag them into order, check "Save as preset" and give it a name. The preset then stays in the menu. Official instructions: [Meta Business Help Center — customize columns](https://www.facebook.com/business/help/1452248935049010). Menu labels can differ slightly between interface versions.

A working rule: one preset per campaign type and no more than 10–14 columns. Columns run left to right in funnel order: spend → impressions → clicks → result → cost. Then the table reads itself.

## Preset for lead campaigns

| Column | Why | Decision rule |
|---|---|---|
| Amount spent | Main cost | Compare with planned daily spend |
| Impressions, CPM | Auction price | Sharp CPM rise — narrow audience or season |
| Link clicks, CTR (link) | Is the creative catching attention | CTR falling — creative is fatigued |
| Leads (form) | Main result | — |
| Cost per lead | CPL | 30% above target — investigate |
| Click-to-lead rate (custom) | Form or page quality | Falling — form, offer or page |
| Frequency | Times per person | Rising while CTR drops — new creative |
| Attribution setting | Which window the number uses | Must match across reports |

Many people ignore the last column, yet it settles arguments like "last month we had 120 leads and now 90". How the window works is explained in [Meta attribution window](/en/blog/meta-attribution-window/).

## Preset for messages campaigns

For ads that open Instagram Direct, Messenger or WhatsApp, the key columns differ: "Messaging conversations started", "Cost per messaging conversation started" and "New messaging contacts". The difference matters: if one person writes twice over a few days, conversations will exceed contacts. Judging the budget by cost per new contact is more honest.

The ad account knows nothing about conversation quality. So the sales manager marks "qualified conversation" in the CRM, and that number is added to the weekly report by hand. Otherwise a nice "cost per conversation of $0.50" can stay without a single sale.

## Preset for sales campaigns

If Pixel and Conversions API work correctly on the website or online store, the preset is: adds to cart, checkouts initiated, purchases, cost per purchase, purchase conversion value and purchase ROAS. With funnel steps side by side the leak is obvious: many adds to cart but few checkouts means the problem is the delivery price or the checkout page, not the ads.

If events are not being sent, these columns stay empty. Check the setup first: [Meta Pixel and Conversions API](/en/blog/meta-pixel-and-conversions-api/). How to calculate cost per order and find its ceiling is covered in [CPO: cost per order](/en/blog/cpo-cost-per-order/).

## Custom metrics: formulas inside the account

Meta lets you build your own formula from existing metrics. These are "custom metrics", and they work in both the Ads Manager table and Ads Reporting. According to the Help Center, a custom metric only performs basic arithmetic and does not alter the underlying metric; you can save it for one report or make it reusable, and once it is shared the formula can no longer be edited ([about custom metrics](https://www.facebook.com/business/help/439197323479039), [how to create them](https://en-gb.facebook.com/business/help/1061821114206847)). So test a formula on your own first and share it with the team afterwards.

The formulas we use most:

| Custom metric | Formula | What it shows |
|---|---|---|
| Click to lead | Leads ÷ link clicks × 100 | How well the form or page converts |
| Hook rate | 3-second video plays ÷ impressions × 100 | Whether the first seconds of video work |
| Hold rate | ThruPlays ÷ 3-second video plays × 100 | Whether the video holds attention |
| Conversation to contact | New contacts ÷ conversations started × 100 | Share of repeat messages |

A custom metric creates no new data — it only lets you read existing numbers on one line. To see a CRM-qualified lead inside the account, that event first has to be sent back to Meta; a formula cannot replace it.

## Worked example

Illustrative example. A renovation company spent $600 on a lead campaign in a month. Ads Manager shows 200,000 impressions, 2,400 link clicks and 150 leads. The default table says only "150 results at $4".

With the preset and custom metrics the picture is sharper: CPM $3, link CTR 1.2%, click to lead 6.25%. Last month click to lead was 9% and CTR has not changed. So the ads bring people in fine, but the form got worse — and indeed, two new required questions were added to it this month. The fix is to simplify the form, not to replace the creative.

Then the CRM comes in: 60 of the 150 leads are qualified. Cost per qualified lead is 600 ÷ 60 = $10. That is the number the owner cares about, because it is tied to their [KPI](/en/blog/what-is-kpi/).

## A saved report for the owner

The owner should not have to open Ads Manager every day. In Ads Reporting you build a separate report: the needed columns, a filter by campaign type, the last 7 days. Then you turn on scheduled email in the report settings. Under Meta's rules recipients need access to the ad account, and cross-account reports cannot be scheduled for email ([Meta Business Help Center — recurring report](https://www.facebook.com/business/help/596403700379202)). If you would rather not grant access, export the report and send the file.

Six to eight columns are enough for the owner: spend, results, cost per result, CTR, frequency and campaign name. The rest is for the specialist. The weekly email is only a signal; conclusions and next steps are discussed separately. At Level Marketing the monthly report is presented in the client's office — we compare plan against actual and agree decisions for the next month. Which numbers a report must contain is covered in [What an advertising report should include](/en/blog/what-an-ad-report-should-include/).

## Common mistakes

- Adding up "Results" from campaigns with different objectives into one total.
- Changing the attribution window between reports and still comparing months.
- Putting everything into one 40-column preset that nobody reads.
- Sharing a custom metric without testing it, then being unable to fix the formula.
- Judging a messages campaign by cost per conversation and ignoring quality in the CRM.

## Questions and answers

### Can other team members see my saved column preset?

A saved preset is usually tied to the user who created it. For the whole team to see the same table, a shared report in Ads Reporting or shared custom metrics work better.

### Can a custom metric use CRM data?

Only if that data has been sent to Meta as an event. Formulas work on account metrics, standard events and custom events. If CRM sales are not sent back to the account, add them to the report manually.

### Why do Ads Manager and CRM numbers differ?

Ads Manager credits a lead to an ad within a click or view window, while the CRM may show duplicates and junk submissions, or merge them. Some gap is normal, but it should be stable; if it changes suddenly, check the integration.

## Conclusion

A good report is not a forty-column table but a short preset per campaign type in funnel order, a few custom formulas and a brief summary that reaches the owner on time. Then finding the cause of a drop takes ten minutes, not a week. If you want to know whether the reports in your account actually help you make decisions, book a free audit with Level Marketing.

## More on this topic

- [Cost per lead (CPL): what it is and how to lower it](/en/blog/cost-per-lead-cpl-how-to-lower/)
- [A/B testing ad creatives: how to run it](/en/blog/ab-testing-ad-creatives/)
- [Ad frequency: how many times should one person see your ad?](/en/blog/ad-frequency/)
