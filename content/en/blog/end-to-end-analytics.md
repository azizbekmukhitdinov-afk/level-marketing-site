---
title: End-to-end analytics: linking ad, lead, deal and payment
description: End-to-end analytics without expensive tools: link every payment back to the ad that brought it. The minimum stack (UTM, form, CRM, sheet), build steps and breaks.
date: 2026-12-01
slug: end-to-end-analytics
type: article
tags: end-to-end analytics, UTM, CRM, ROMI, attribution
key: uchdan-uchgacha-analitika
rubric: target
---

The ad account says "300 leads", the accountant says "106 million soums of revenue this month", and nobody can tell which campaign brought which money. End-to-end analytics closes exactly that gap: it traces every payment back to the ad that produced it. This article covers how the chain is linked, which minimum toolset is enough for a small business, the build order, and where the chain usually breaks.

## What the chain is made of

End-to-end analytics is not complex software. It is a rule that links four steps with one identifier. Each step has to pass a "label" to the next one.

| Step | Where it lives | What it passes on |
|---|---|---|
| Ad | Meta, Google Ads, Yandex, Telegram | UTM tags and click ID in the link |
| Lead | Website form, lead form, bot, phone call | Source, campaign and ad fields |
| Deal | CRM | Lead ID, source, campaign, amount |
| Payment | Till, bank, accounting | Deal ID or client phone number |

If the label is lost at any step, every number after it becomes "unknown". So the main job is not buying tools but checking each hand-off point.

For example, with auto-tagging on, Google Ads adds a gclid parameter to the link; Google's [help page](https://support.google.com/google-ads/answer/3095550) warns that redirects on your site must preserve that parameter. The same rule applies to UTM tags.

## The minimum stack: four tools

Many owners assume end-to-end analytics requires a paid service. In practice, a business with up to a few hundred leads a month can manage with this set.

| Tool | Job | Cost |
|---|---|---|
| UTM tags | Source, medium and campaign in every ad link | Free |
| Hidden form fields | Send UTM values to the CRM together with the lead | Free or built into the site builder |
| CRM | Lead → deal → payment statuses and amounts | CRM plan |
| Sheet (Google Sheets) | Join ad spend with the CRM export | Free |

You can later swap the sheet for a [Looker Studio report](/en/blog/looker-studio-report-template/), but the data discipline stays the same. Tagging rules are covered in detail in [UTM tags](/en/blog/utm-tags/).

## Step-by-step build

1. **Naming dictionary.** A list of allowed utm_source and utm_medium values and a campaign name pattern (for example channel_product_month). Everything lowercase.
2. **Tag the links.** Every ad, bio link, Telegram post and QR code carries UTM tags. In Google Ads, check that auto-tagging is on.
3. **Hidden form fields.** The website form reads the UTM values from the page address and writes them into hidden fields. If visitors move between pages, store the values in a cookie; [Google Tag Manager](/en/blog/google-tag-manager-basics/) is a convenient way to set this up.
4. **Lead forms and bots.** When connecting a Meta lead form, check that the campaign and ad names land in CRM fields; the options are in [connect a Meta lead form to your CRM](/en/blog/connect-meta-lead-form-to-crm/). In a bot, use a separate link with its own start parameter for each channel.
5. **Calls and DMs.** In the first conversation the sales rep asks for the source and picks it from a list. The field is required.
6. **Deal and payment.** The deal is created from the lead card, so the source carries over automatically. When the client pays, the amount and date are entered; with instalments, each payment is recorded separately.
7. **Join.** Every week, join ad spend (day, channel, campaign) and the CRM export (lead date, campaign, status, amount paid) in the sheet by campaign name. The result is CAC and ROMI per campaign.

An optional eighth step is sending sales back to the ad platform so the algorithm optimises for payments, not just leads. That is covered in [Meta offline conversions](/en/blog/meta-offline-conversions/).

## Illustrative example: results by campaign

The figures below are an illustrative example. Monthly ad spend is 30 million soums, gross margin is 40%.

| Campaign | Spend, m | Leads | Deals | Paid | Revenue, m | Gross profit, m | ROMI |
|---|---|---|---|---|---|---|---|
| Instagram lead form | 15 | 300 | 18 | 16 | 48 | 19.2 | 28% |
| Google Search | 10 | 120 | 15 | 14 | 49 | 19.6 | 96% |
| Telegram Ads | 5 | 80 | 3 | 3 | 9 | 3.6 | −28% |
| Total | 30 | 500 | 36 | 33 | 106 | 42.4 | 41% |

ROMI here is (gross profit − spend) ÷ spend; see [how to calculate ROMI](/en/blog/how-to-calculate-romi/) for details. In the ad account, Instagram looks like the leader with 60% of leads. The chain tells a different story: Google Search earns about three times more profit per soum of spend, and Telegram Ads is currently losing money. The decision: pause the Telegram campaign for a month, move its 5 million soums into search in steps, and watch CAC as the budget grows.

One detail worth noticing: without the "Paid" column, Instagram's 18 deals would look fine. Deals that never reach payment do not pay back the ad spend.

## Where the chain breaks

| Break | Symptom | Fix |
|---|---|---|
| A redirect or short link strips UTM tags | "Direct" traffic grows on the site | Link straight to the final address |
| The form does not send hidden fields | Empty source in the CRM | Submit a test lead and check the card |
| Visitors browse pages and lose the UTM | Leads from the home page have no source | Store UTM values in a cookie |
| Calls and DMs are entered by hand | "Unknown" source above 20% | Required field with a dropdown |
| Duplicates | More leads than the ad account | Merge by phone number |
| Deals created separately from leads | Deals have no source | Create deals only from leads |
| Payments not entered in the CRM | Revenue lower than the till | Weekly reconciliation with the accountant |
| Campaigns get renamed | Keys in the sheet stop matching | Never rename after launch |

How to reconcile the ad account with the CRM is explained in [Ads Manager leads don't match your CRM](/en/blog/ad-leads-vs-crm-mismatch/). Once a month, pick 20 random payments and trace each one back to an ad: if 17 out of 20 have a complete chain, the system works.

## Who owns each step

Chains break not because of technology but because a step belongs to nobody. Give each step an owner and a simple check.

| Step | Owner | Check | How often |
|---|---|---|---|
| Link tagging | Marketer | All live ads carry UTM tags from the dictionary | At every launch |
| Form and hidden fields | Marketer or developer | A test lead reaches the CRM with its source | Weekly and after site changes |
| Source for calls and DMs | Head of sales | "Unknown" share below 10–15% | Weekly |
| Deal and payment in the CRM | Head of sales and accountant | CRM revenue matches the till | Weekly |
| Sheet and conclusions | Marketer | CAC and ROMI per campaign updated | Weekly |

## What to expect in the first month

In the first weeks after launch, the numbers will look worse than before, and that is normal. Leads with no source used to stay out of the report; now they are visible. A typical first month: 25–40% of leads without a source, a few campaigns named differently in the ad account and the CRM, payments entered late. Do not make budget decisions until the "unknown" share drops below 15%.

The second thing to expect is lag. If three weeks pass on average between lead and payment, the full ROMI for November will only be clear at the end of December. So look at two versions of the report: a fast one (this week's leads and deals) and an accurate one (payments from last month's lead cohort).

## When a paid service is worth it

Ready-made end-to-end analytics services track calls with dynamic numbers and collect data automatically. They pay off when you handle hundreds of calls a month across many channels with a large budget. A small business should try the stack above first: if the sheet-based chain covers more than 80% of payments, a paid service adds little. Which reports you need inside the CRM is covered in [CRM marketing reports](/en/blog/crm-marketing-reports/).

## Questions and answers

### Is end-to-end analytics the same as attribution?

No. End-to-end analytics links the chain; attribution is the rule for splitting credit when one client came through several channels. You need the chain first, then you choose an attribution model.

### How do you link cash payments?

The cashier or sales rep attaches the payment to the deal in the CRM by phone number. What matters is that the payment is recorded in the CRM, whatever the payment method.

### How long does setup take?

If the website and CRM are already in place, the minimum stack takes 1–2 weeks to set up. The first reliable monthly result appears once a full sales cycle has passed.

### How do you count clients who visited the Instagram profile and then wrote in?

They carry no UTM tags, so the sales rep asks for the source. If a large share comes through the profile, put separate UTM tags on the bio link and add a source question to the first reply in DMs.

## Conclusion

End-to-end analytics is a discipline: ad, lead, deal and payment linked by one label. A UTM dictionary, hidden form fields, a required source field and a weekly sheet are enough for a small business to see which campaign makes money. Level Marketing starts each engagement with point A and a plan-versus-actual strategy, and at the end of the month presents the result as point B in the client's office. If you want to find where your chain breaks, book a free audit.

## More on this topic

- [Attribution models: from last click to data-driven](/en/blog/attribution-models/)
- [Ads running, no sales: how to find the problem step by step](/en/blog/why-ads-dont-bring-sales/)
- [Meta Pixel and Conversions API: 2026 setup guide and changes](/en/blog/meta-pixel-and-conversions-api/)
