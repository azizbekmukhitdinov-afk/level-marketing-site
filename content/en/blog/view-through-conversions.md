---
title: View-through conversions: how to read sales after an ad view
description: What a view-through conversion is, how it differs from click-through, how Google Ads and Meta count it, why reports inflate sales and how to use it in decisions.
date: 2026-11-30
slug: view-through-conversions
type: article
tags: view-through, attribution, conversions, Google Ads, Meta ads
key: view-through-konversiya
rubric: target
---

A **view-through conversion** is when someone sees your ad, does not click it, and then buys on your website or submits a form within a set period. The platform still credits that result to the ad. In a click-through conversion, the person clicks the ad first and then acts. If the two numbers are added together in one column, your report can show more sales than actually happened, so it pays to read them separately.

## Click-through vs view-through: the core difference

Both are attribution rules: which action, within what time after contact with an ad, is credited to that ad. The difference is the type of contact.

| | Click-through | View-through |
|---|---|---|
| What happened | The person clicked the ad, then acted | The person only saw the ad, didn't click, then acted |
| Ad's influence | Direct, easier to prove | Indirect, probable |
| Where it shows up most | Search, website traffic, lead campaigns | Video, banners, Reels, reach campaigns |
| Risk | Over-crediting the last click | Crediting people who would have bought anyway |
| Place in the report | Main result | Separate row, an extra signal |

To be clear, view-through is not "fake". Video and banners often create memory rather than clicks. Someone watches a Reel, types the brand name into Google in the evening and buys. That influence is real. The problem is elsewhere: some of the people who saw the ad would have bought without it, and the platform cannot tell them apart.

## How the platforms count them

### Google Ads

Google Ads defines a view-through conversion as a case where a person saw an ad, did not interact with it, and later converted on your site. You will see them in Display, Video and Demand Gen campaigns. The key detail: according to [Google's help centre](https://support.google.com/google-ads/answer/6270625), view-through conversions are **not included in the "Conversions" column**. They appear in a separate "View-through conversions" column and inside "All conversions". People who interacted with any of your other ads are also excluded from them.

The view-through window is set in each conversion action: [the default is 1 day, and you can set anything from 1 to 30 days](https://support.google.com/google-ads/answer/3123169). Make the window longer and the number grows, but sales do not.

### Meta (Facebook and Instagram)

In Meta, view-through is part of the ad set's attribution setting: "1-day view" either on or off. For website conversions the usual setting includes 7-day click and 1-day view. Two things changed in 2026: [from 12 January the Ads Insights API no longer returns 7-day and 28-day view windows](https://developers.facebook.com/blog/post/2025/10/16/ads-insights-api-metric-availability-updates/), and from March [a "click" means a link click only](https://searchengineland.com/meta-introduces-click-and-engage-through-attribution-updates-470629), while likes, saves and video views moved to a separate engage-through type. More on the windows in [Meta attribution window: how to read results in your report](/en/blog/meta-attribution-window/).

The main takeaway: in Meta, the "Results" column is counted using the ad set's attribution setting. If 1-day view is on, view-through sales are **already added** into the headline number. In Google Ads they usually sit outside the main column. Keep this in mind before comparing the two platforms in one table.

## Why view-through inflates reports

A large view-through number does not always mean a strong ad. Five reasons:

1. **Retargeting audiences.** People who visited the site or added to cart are already close to buying. If you show them ads, almost every purchase they make becomes "after a view". More in [retargeting](/en/blog/how-retargeting-works/).
2. **Regular customers.** People who know you buy every week. Your ad reaches them too, and their normal purchase gets credited to the ad.
3. **High frequency.** If one person sees the ad several times a day, almost any purchase they make falls into the one-day window. See [ad frequency](/en/blog/ad-frequency/).
4. **Cheap impressions.** A big reach campaign billed per impression "touches" thousands of people, and their natural purchases are credited to it as well.
5. **Platform overlap.** One buyer saw an ad on Instagram, watched a video on YouTube and clicked a Google search ad. All three platforms can claim that single sale. The sum across ad accounts ends up larger than the real sales in your CRM.

## Illustrative example: an online cosmetics shop

Illustrative example. An online cosmetics shop in Tashkent spends 6 million soums a month on Meta ads. Ads Manager shows 60 website purchases with an average order of 400,000 soums. By the ad account's numbers, [ROAS](/en/blog/what-is-roas/) = 60 × 0.4 ÷ 6 = **4**. With a 40% margin, break-even ROAS is 2.5, so everything looks fine.

We open the compare-attribution-settings columns:

| Attribution type | Purchases | Share |
|---|---|---|
| 1 day after click | 22 | 37% |
| 2–7 days after click | 14 | 23% |
| Only 1 day after view | 24 | 40% |
| Total | 60 | 100% |

Now we check the CRM: the site had 70 purchases that month, and 25 came from returning customers who had bought before. Most of the view-through purchases fell on exactly those customers.

Conservative calculation: we credit the ads with only the 36 purchases after a click. ROAS = 36 × 0.4 ÷ 6 = **2.4**, slightly below the 2.5 break-even. So instead of doubling the budget on "ROAS 4", the shop should first fix its creatives and audiences. The decision rests on the conservative number, and view-through stays as a row labelled "ads probably helped".

## How to read the report: decision rules

The table below is not a scientific norm but a practical guide. Test it against your own history.

| Situation | What it means | What to do |
|---|---|---|
| Small view-through share, sales mostly after clicks | Ads work directly | Manage by post-click CPA and ROAS |
| Large view-through share in a retargeting campaign | People who would buy anyway are being counted | Run a holdout test before raising the budget |
| Large view-through share, video to a new audience | Possible memory effect | Check growth in branded search and direct traffic |
| View-through grew, CRM sales did not | The report is inflated | Decide on CRM data and total revenue |
| Ad accounts add up to far more than the CRM | Platforms are sharing one sale | Use a blended metric: total revenue ÷ total marketing spend |

A simple rule: **make budget decisions on post-click conversions and CRM data, and watch view-through as a separate row**. If view-through "drops", the ad may have weakened or frequency may simply have fallen. Check the cause with other signals.

## How to test the real effect

A view-through number does not answer "did the ad cause the sale?". Only a comparison does:

- **Pause test.** Stop one campaign for two weeks and change nothing else. See how much CRM sales fell. If they barely moved, most of the view-through was natural buying.
- **Geo test.** Run ads in one region, switch them off in a similar one and compare sales. This works for small businesses too, as long as the regions are comparable.
- **Branded search and direct traffic.** After a video campaign starts, did searches for your brand name and direct visits grow? You can see this in [Google Analytics 4](/en/blog/google-analytics-4-basics/) and Search Console.
- **The "how did you hear about us?" question.** For phone and Telegram orders, the sales rep asks and records the answer in the CRM. Together with [UTM tags](/en/blog/utm-tags/), this shows the source much more accurately.

## Common mistakes

- **Treating "All conversions" in Google Ads as the main result.** It includes view-through and other secondary conversions. For budget decisions, use the "Conversions" column and your CRM.
- **Comparing Meta and Google numbers directly.** On one platform view-through is in the headline number, on the other it is not.
- **"Improving" results by stretching the window.** Stretch it from 1 to 30 days and the number grows while sales stay the same.
- **Switching view-through off completely.** Video and reach campaigns then look unfairly "bad", and you stop the ads that build your brand.
- **Worrying about view-through for lead forms.** A Meta lead form is submitted after a click; the real question there is whether [ad account leads match your CRM](/en/blog/ad-leads-vs-crm-mismatch/).

## Questions and answers

### Should I turn view-through conversions off?

Usually not. Don't make them your main KPI, but keep them as a separate row. Only in retargeting, and in businesses with many regular customers, base decisions on post-click numbers.

### What view-through share is normal?

There is no universal norm. It is naturally high in video and reach campaigns and very low in search. Use your own campaign history and look for the cause when the share changes sharply.

### Which businesses does view-through mislead most?

Businesses with frequent repeat purchases: grocery delivery, cosmetics, cafes and shops. Their regular customers buy anyway and keep seeing the ads.

### Should view-through go into ROMI?

Run two scenarios: conservative (clicks and CRM only) and optimistic (clicks plus view-through). Decide on the conservative one. The method is in [how to calculate ROMI](/en/blog/how-to-calculate-romi/).

## Conclusion

A view-through conversion shows the hidden influence of an ad, but it does not prove it. Read it separately, make the main decisions on post-click conversions and CRM data, and test a large share with a pause or geo test. To separate numbers that look good from numbers you can act on, also read about [vanity metrics](/en/blog/vanity-metrics/). If you want to know how real the sales in your report are, book a free audit with Level Marketing and we will go through your ad accounts and CRM together.

## More on this topic

- [Meta attribution window: how to read results in your report](/en/blog/meta-attribution-window/)
- [What is ROAS: return on ad spend and how it differs from ROMI](/en/blog/what-is-roas/)
- [What an advertising report should include](/en/blog/what-an-ad-report-should-include/)
