---
title: Media mix basics: channel roles for a small business
description: What a media mix is: channels that create demand vs capture it, judging the mix with a simple weekly sheet instead of MMM, a worked example, limits and mistakes.
date: 2026-12-01
slug: media-mix-basics
type: article
tags: media mix, ad budget, marketing channels, marketing analytics, MMM
key: media-miks-asoslari
rubric: target
---

Many business owners open their ad account, find the channel with the cheapest lead and move most of the budget there. A month or two later that "cheap" channel gets more expensive and total enquiries drop. The reason is simple: channels do not work in isolation, they are parts of one system. This article explains what a media mix is, the two roles channels play, and how to judge your mix with an ordinary spreadsheet instead of a complex model.

## What a media mix is and why it is not "the cheapest channel"

A media mix is how the ad budget is split between channels and what job each channel is given. A [media plan](/en/blog/media-plan/) answers "where, when and how much"; the media mix answers the question before it: "what does each channel do for the business, and what do they deliver together?"

The key idea: a channel's result in its own report is not its real contribution. Search ads can show a cheap lead because the person saw you in an Instagram video and then typed your name into Google. In the reports the video looks "expensive" and search looks "cheap", but switch the video off and search leads fall as well.

## Two channel roles: creating demand and capturing it

For a small business the most useful split is two groups.

**Demand-creating channels** reach people who do not know you yet or are not thinking about buying right now. Their job is to be remembered and give a reason for a future purchase. **Demand-capturing channels** turn people who are already searching, comparing or know you into enquiries.

| Channel | Main role | How to measure it | When the effect shows |
|---|---|---|---|
| Reach and video ads on Instagram/Facebook | Create demand | Reach, view depth, growth in branded searches | 2–8 weeks |
| Bloggers, posts in Telegram channels | Create demand | New followers, "how did you hear about us" answers | 1–6 weeks |
| Outdoor ads, banners | Create demand | Branded searches, direct enquiries | 4–12 weeks |
| Google and Yandex search | Capture demand | CPL, lead-to-sale conversion | Immediately |
| Retargeting | Capture demand | Cost per sale, returning users | Immediately |
| Maps and directories | Capture demand | Calls, direction requests | Immediately |
| Meta lead form ads | Both | CPL, share of qualified leads | 1–3 weeks |

Some channels do both: Meta lead form ads are shown to cold audiences too, yet results come quickly. For a general overview of marketing types, see [types of marketing](/en/blog/types-of-marketing/).

The core rule: capture channels only collect demand that already exists. If nobody creates demand, they hit a ceiling — search volume is limited and retargeting audiences are small. Demand-creating channels "fill the well" but bring few direct enquiries on their own.

## Why last-click reports distort the mix

Ad platforms and basic analytics often credit the result to the last channel clicked. That makes capture channels look better than they are and demand creators look worse. [Attribution models](/en/blog/attribution-models/) soften the problem, but in Uzbekistan many purchases happen through a phone call, a Telegram chat or a cash payment, so a large part of the customer journey is invisible.

The typical mistake follows: the business switches off video and reach ads as "ineffective", nothing changes for 3–6 weeks (the earlier effect is still working), then search and retargeting enquiries slowly decline. Because of the delay, nobody connects cause and effect.

## Judging the mix without MMM: a simple weekly sheet

Large companies judge their media mix with MMM (marketing mix modeling), a statistical model. A small business usually needs only a spreadsheet and discipline. Build a weekly table in Google Sheets:

| Column | Source |
|---|---|
| Week | — |
| Spend per channel | Ad accounts, invoices |
| Total leads (from the CRM) | CRM |
| Leads by "how did you hear about us" | CRM field |
| Searches for your brand name | Google Search Console, Yandex Wordstat |
| Direct enquiries (calls, Instagram DMs, Telegram) | CRM, phone |
| Sales and revenue | CRM, till |

Then calculate three indicators:

1. **Blended CPL** — all ad spend ÷ all leads in the CRM. Unlike channel reports, it sidesteps the argument about which channel "stole" whose lead. [MER](/en/blog/marketing-efficiency-ratio-mer/) uses the same logic.
2. **Brand demand** — searches for your name plus direct enquiries. If demand creation works, this line should rise a few weeks later.
3. **Capture efficiency** — how search and retargeting CPL moved after you changed demand-creation spend.

Draw no conclusions until you have at least 12–16 weeks of data: any single week is full of random noise.

## One change at a time: how to test the mix

A table only shows correlation. To find causes you need a controlled change:

- change the budget of one channel only, and noticeably (by 30–50% or more), leaving the rest as they are;
- hold the change for at least 4 weeks, because demand creators act with a delay;
- if possible, test by region: run video ads in one region and not in another, then compare total leads in both;
- clean the result of seasonality — without a [seasonality index](/en/blog/seasonality-index/) it is easy to credit a March rise to advertising.

This is a simplified version of the idea behind [incrementality and lift tests](/en/blog/incrementality-lift-test/): we want to know what would have happened without the channel.

## Worked example

*Illustrative example.* A training center in Tashkent spends 40 million soums a month on ads: search 18 million, Meta lead forms 16 million, Instagram reach video 6 million. In the ad accounts, search CPL is 60,000, lead forms 80,000, and video brings almost no leads. The owner proposes switching video off.

Instead, the team runs a 4-week test: video budget goes from 6 to 12 million, nothing else changes.

| Indicator (4 weeks) | Before the test | During the test |
|---|---|---|
| Total ad spend | 40 million | 46 million |
| Search leads | 300 | 345 |
| Lead form leads | 200 | 215 |
| Direct enquiries | 60 | 90 |
| Total leads (CRM) | 560 | 650 |
| Blended CPL | 71,400 | 70,800 |
| Cost per additional lead | — | 6 million ÷ 90 = 66,700 |

By the ad account, the extra 6 million on video would have produced just a handful of leads. In the CRM, 90 additional leads appeared, each cheaper than the average CPL. Conclusion: video brings few enquiries on its own but feeds search and direct enquiries. Next step: repeat the test in another month to rule out a seasonal effect.

## Practical rules for a starting mix

There is no universal "right" ratio, but a few rules help you decide:

- **Demand exists, brand is unknown** (for example, a new dental clinic) — start with capture channels: search, maps, lead forms. Keep a small share for demand creation until first sales are stable.
- **Little demand or a new product** — search volume is close to zero, so there is no growth without demand-creating channels.
- **Search CPL rises while volume stays flat** — often a sign you have hit the demand ceiling. Shifting a share to demand creation may pay better than adding more money to search.
- **Branded searches are falling** — a sign of too little demand creation, even if today's CPL looks fine.

How many times one person should see your ad in reach channels is a separate question, covered in [ad frequency](/en/blog/ad-frequency/). How to measure brand memory is covered in [brand awareness](/en/blog/brand-awareness/).

## When you need full MMM, and the limits of the sheet

MMM puts weekly spend, sales, season, price and other factors into one regression model and estimates each channel's contribution statistically. Open-source tools exist, for example Meta's [Robyn](https://github.com/facebookexperimental/Robyn) package and Google's [Meridian](https://github.com/google/meridian) framework. They need long, detailed data, enough variation in channel spend and analytical skill. For a business with a few thousand dollars a month and 2–3 channels, this is usually unnecessary complexity.

The simple sheet has limits too:

- if several things change at once (new price, a promotion, a new salesperson), it cannot separate the effects;
- at small volumes noise is large: ±5 leads on 20 leads a week is normal;
- competitor activity and market conditions are invisible;
- if the "how did you hear about us" field is left empty in the CRM, one signal is lost.

So treat conclusions from the sheet as hypotheses for the next test, not final truth.

## Common mistakes

- Comparing channels only by ad-account CPL and switching off demand creators first.
- Making three or four changes at once, then explaining the result with one cause.
- Ending a test after 1–2 weeks, before a demand-creating channel shows its effect.
- Adding up leads from ad accounts instead of using the CRM — two channels claim the same lead.
- Setting the mix once and never changing it during the year.

## Questions and answers

### Does a small business need a media mix at all?

Yes, if you pay for more than two channels. Even with one channel it helps to know its role: if you only run search, expect growth to hit the demand ceiling.

### How much data do I need before drawing conclusions?

At least 12–16 weeks in the weekly sheet and at least one controlled change. With less, the "conclusion" is often chance or seasonality.

### How do I know a demand-creating channel is working?

Watch three signs: growth in searches for your brand name, more direct enquiries, and the channel appearing in "how did you hear about us" answers. They usually show within 2–8 weeks.

### How often should I review the mix?

Small adjustments monthly, a proper review quarterly. Before a peak season, make a separate plan, because channel prices and response rates change in season.

## Conclusion

A media mix is not a hunt for the cheapest channel; it is a division of work between channels. Demand creators fill the well, capture channels draw from it. A weekly sheet, blended CPL from the CRM and the "one change at a time" rule let most small businesses make sound decisions without complex models. If you want an outside look at how your channels work together, request a free audit from Level Marketing.

## More on this topic

- [Media plan: what it is and how to build one, with a template](/en/blog/media-plan/)
- [Incrementality and lift tests: would the sale happen anyway?](/en/blog/incrementality-lift-test/)
- [Marketing efficiency ratio (MER): blended ROAS explained](/en/blog/marketing-efficiency-ratio-mer/)
