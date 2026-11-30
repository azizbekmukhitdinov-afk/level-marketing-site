---
title: Meta ads breakdowns: reading age, region and placement data
description: Breakdowns in Meta Ads Manager by age, gender, region, placement, platform and time of day: how to draw conclusions from them and which conclusions turn out false.
date: 2026-12-01
slug: meta-ads-breakdowns
type: article
tags: meta ads, ad reporting, breakdowns, analytics
key: meta-breakdown-hisobot
rubric: target
---

Breakdowns are the Meta Ads Manager menu that splits results by age, gender, region, placement or hour. They quickly show who saw your ads and where, but they are also dangerous: the table highlights the cheapest row, the owner switches off the rest, and the cost per lead goes up instead of down. Here is how to use breakdowns and which conclusions not to trust.

## What breakdowns are and where to find them

In Ads Manager, above the campaign, ad set or ad table, there is a "Breakdown" button. Inside are groups of cuts:

- **Time:** day, week, month.
- **Delivery:** age, gender, country, region, platform (Facebook, Instagram, Messenger, Audience Network), placement (feed, Stories, Reels), device, time of day.
- **Action:** action type, device and others.

Each row is a separate result for that segment. Meta's documentation states that [breakdown values are estimated](https://developers.facebook.com/docs/marketing-api/insights/breakdowns): they show direction, not exact accounting.

## Which question each breakdown answers

| Breakdown | Question | When it helps |
|---|---|---|
| Age and gender | Who the budget goes to | When the product targets a clear age group |
| Region | Share of Tashkent vs the regions | When delivery or a branch covers one city |
| Platform | Facebook or Instagram | When choosing creative formats |
| Placement | Feed, Stories or Reels | When adapting creative to placements |
| Device | Phone or desktop | When checking the mobile version of the site |
| Time of day | Which hours bring leads | When planning operator shifts |

A good rule: open a breakdown with a question. Not a vague "where are we wasting money?" but a specific "do Reels leads turn into sales in the CRM?".

A useful habit for owners: choose the breakdowns and columns you need once and save the report, for example a "placement + leads + CPL + spend" view and an "age + leads + CPL" view. Looking at the same cut every month makes month-to-month changes obvious, and you do not rebuild the settings each time. If you work with an agency, ask them to show these saved views in the monthly report too.

## Four sources of false conclusions

### 1. The algorithm has already given budget to the cheap segment

Meta itself moves budget to where results are cheaper. So the average cost in a breakdown is not the cost of the next soum spent. Reels leads may look cheap because the algorithm has already taken the cheapest people there. Switch off the other placements and extra budget flows into Reels, where leads then get more expensive. The overall CPL can rise. Excluding a placement or age group is a hypothesis to test, not a verdict from the breakdown.

### 2. Small samples

If a row has 8 leads and its CPL differs by 40%, that may be chance. Do not draw conclusions until a segment has at least a few dozen results. Small rows such as "Messenger" or "45+" are especially misleading: a couple of leads there can produce both record-low and record-high CPL. A simple safeguard is to look at the number of results next to the cost: if a row has fewer than 20–30 leads, mark it "not enough data" and come back in a month. This is a working rule, not a law of statistics, but it filters out most chance conclusions. We worked out how much data you need in [Sample size for tests: how much traffic and how many leads](/en/blog/sample-size-for-tests/).

### 3. Data limits

According to Meta's documentation, region and hourly breakdowns do not return off-Meta actions, meaning website conversions. So in a website sales campaign, a breakdown will not answer "which region buys most"; take that from site analytics or the CRM. Lead forms live inside Meta, so they behave differently. Region and country are also estimates: Meta infers them from signals such as a person's stated city and where they tend to be when using Meta.

Time of day comes in two versions: the ad account's time zone and the viewer's time zone. If the account was set up in a different time zone, "leads come at night" may just be a clock difference. Hourly breakdowns also do not show reach or frequency.

### 4. A lead is not a sale

Breakdowns show results in Ads Manager, not sales in your CRM. Cheap leads from 18–24-year-olds do not mean they will buy. Why Ads Manager and CRM numbers differ is explained in [Ads Manager leads don't match your CRM: 7 causes and a check](/en/blog/ad-leads-vs-crm-mismatch/).

## Illustrative example: an age breakdown

Illustrative example. An English course for adults spent 6,000,000 soums on one ad set over 30 days. On the call, the sales manager asks the customer's age and records it in the CRM, so sales can be viewed by age too.

| Age | Spend, soums | Leads | CPL, soums | Sales (CRM) | Cost per sale, soums |
|---|---|---|---|---|---|
| 18–24 | 1,800,000 | 120 | 15,000 | 2 | 900,000 |
| 25–34 | 2,400,000 | 96 | 25,000 | 8 | 300,000 |
| 35–44 | 1,300,000 | 40 | 32,500 | 5 | 260,000 |
| 45+ | 500,000 | 12 | 41,667 | 1 | 500,000 |
| Total | 6,000,000 | 268 | 22,388 | 16 | 375,000 |

Looking only at Ads Manager, 18–24 is the "best" segment, with leads at 15,000 soums. Looking with the CRM, it is the most expensive, at 900,000 soums per sale. The 35–44 group looks expensive in Ads Manager but has the lowest cost per sale. The 45+ row has only 12 leads and 1 sale, so nothing can be said about it yet.

The right move is not to switch off 18–24 at once, but to test a separate creative aimed at 25–44, or a qualifying question in the lead form. Why cheap leads do not grow revenue: [The cheap leads trap: plenty of low-cost leads, flat revenue](/en/blog/cheap-leads-trap/).

## How to read a breakdown, step by step

1. Write down the question: which decision needs the data.
2. Pick the period: at least 14–30 days, with promotions and holidays viewed separately.
3. Check the counts: does each row have enough leads or sales.
4. Compare Ads Manager results with CRM sales.
5. Take one hypothesis from one breakdown.
6. Test the hypothesis with a separate ad set or an A/B test.
7. Watch for 2–3 weeks, then decide.

Frequent setting changes restart learning and make results unstable; more in [Learning limited in Meta ads: why results are unstable](/en/blog/meta-learning-limited/).

## Finding → action table

| You see in the breakdown | What to do | What not to do |
|---|---|---|
| CPL in one placement is twice as high | Make a separate creative for that placement | Don't switch it off before checking sales |
| One age group gives cheap leads but no sales | Add a qualifying question to the lead form | Don't scale budget on CPL alone |
| Many leads from a region you can't deliver to | Narrow the location targeting | Don't guess website conversions from the breakdown |
| Many leads at night, slow replies | Set an auto-reply and a morning call queue | Don't stop ads before checking the time zone |
| Women make up 85% | Check that creative and offer fit them | Don't exclude men and narrow the audience sharply |

## Questions and answers

### Why don't the rows add up to the total?

Values are estimated, and reach counts unique people: someone who saw the ad in two placements is counted twice across rows but once in the total. A small gap is normal.

### Which breakdown should I start with?

For most businesses, placement and age. They lead fastest to decisions on creative and offer. The region breakdown matters if delivery or branches are limited.

### If I exclude a weak segment, will results improve?

Not always. The algorithm redistributes budget, and costs may rise in the remaining segments. Test the exclusion separately for 2–3 weeks.

### Can I view two breakdowns at once?

Some of them, such as age and gender together. You usually cannot pick two cuts from the same group at once. The more cuts you add, the less data each row holds.

## Conclusion

A breakdown is a source of hypotheses, not a verdict. Open it with a specific question, do not trust small rows, compare Ads Manager with the CRM and test every change. At Level Marketing we present the monthly report in the client's office, with plan versus actual. If you want a specialist's view of your ad reporting, book a free audit.

## More on this topic

- [What an advertising report should include](/en/blog/what-an-ad-report-should-include/)
- [Cost per lead (CPL): what it is and how to lower it](/en/blog/cost-per-lead-cpl-how-to-lower/)
- [Qualified leads: what MQL and SQL mean and how to qualify leads](/en/blog/qualified-lead/)
