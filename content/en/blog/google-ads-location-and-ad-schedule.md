---
title: Google Ads location targeting and ad schedule: a local guide
description: Location targeting in Google Ads: presence vs interest, radius around a shop, Tashkent city vs regions, exclusions, ad schedule and hourly bid adjustments.
date: 2026-12-01
slug: google-ads-location-and-ad-schedule
type: article
tags: Google Ads, location targeting, ad schedule, local business
key: google-ads-geo-va-jadval
rubric: target
---

For a local business, half of a Google Ads budget can disappear before a single keyword is chosen: ads shown to people in another city, or at 2 a.m. when nobody can answer the phone. Location and schedule settings are two screens in the campaign, but they decide who can even see your ad and when. This guide explains the location options as they work today, how to target a radius around a shop or the right part of Uzbekistan, and how to build a schedule from your own hourly data. For the general campaign setup see [how to set up Google Ads](/en/blog/how-to-set-up-google-ads/).

## Two location options: presence or interest, and presence

Under Locations → Location options, Google Ads offers two ways to read "people in my location" ([Google Ads Help](https://support.google.com/google-ads/answer/1722038)):

- **Presence or interest** — the default and the option Google recommends. It reaches people who are, or regularly are, in your locations, plus people who have shown interest in them.
- **Presence** — only people who are likely to be located, or regularly located, in your locations.

For exclusions, Google uses presence by default: people likely to be in excluded areas will not see the ad.

Which one to choose is a business question, not a technical one:

| Business | Recommended option | Why |
|---|---|---|
| Clinic, salon, repair, delivery in one city | Presence | Customers must physically come or be served there |
| Restaurant, café, local shop | Presence | Someone in another country searching "plov Tashkent" is rarely a customer today |
| Hotel, tour operator, guest house | Presence or interest | Guests search from abroad before travelling |
| Clinic that works with patients from other regions | Presence or interest, with regional campaigns | People plan treatment from home |
| Online store delivering nationwide | Presence, all Uzbekistan | Interest adds foreign traffic you cannot serve |

For most local service businesses in Uzbekistan, switching from the default to presence is the single cheapest improvement in a new account. Check the search terms and the "Locations" report after two weeks to see where the clicks actually came from.

## City, region or radius

You can target a country, region, city, some districts and postal areas, or a radius around an address. In Uzbekistan a few practical points matter:

- **Tashkent city and Tashkent region are different locations.** When you type "Tashkent" in the search box, look at the type label and the reach estimate and pick deliberately. A shop in Chilonzor rarely needs Angren; a building materials store may need both.
- **Not every district is a separate target.** If the district you want is missing, use a radius around your address instead.
- **Regions as separate campaigns.** If you work in Tashkent and Samarkand, separate campaigns (or at least separate location bid adjustments on manual bidding) let you see cost per lead per city and set different budgets.

A radius works best when the customer has to travel to you. How big depends on how far people are willing to go:

| Type of business | Typical radius (illustrative) |
|---|---|
| Minimarket, bakery, pharmacy | 1–2 km |
| Salon, dental clinic, car wash | 3–6 km |
| Furniture showroom, wedding hall, specialised clinic | whole city |
| Training centre with evening classes | 5–8 km, along the metro line |

The numbers are illustrative, not rules: test a tight radius, look at cost per lead, and widen only if the budget is not spending. For very local formats see also [minimarket marketing](/en/blog/grocery-minimarket-marketing/) and the [local SEO guide](/en/blog/local-seo/), which covers the free side of local search.

## Exclusions

Exclusions remove areas inside or around your target. Typical cases: exclude a district you do not deliver to, exclude neighbouring countries if you target "Uzbekistan" with presence or interest, or exclude your own office area if staff click the ads. Remember the rule from above: exclusion works on presence, so it blocks people located there, not people interested in the place.

## Ad schedule: when ads show

By default campaigns show ads "all day" ([Google Ads Help](https://support.google.com/google-ads/answer/2404244)). An ad schedule limits the days and hours. Key rules from the [setup page](https://support.google.com/google-ads/answer/6372656):

- You can create up to 6 time periods per day for each campaign.
- The schedule uses your **account time zone**, not the customer's. If your account was created with another time zone, shift the hours so they match Tashkent time.
- With ad schedules, campaigns still pace toward a monthly spend of about 30.4 times the average daily budget, so switching off nights does not "save" the money; it is spent during the remaining hours.

When to restrict hours:

- **Leads need a fast answer** and nobody works at night. A lead that waits until morning often goes cold — see [lead response time](/en/blog/lead-response-time/).
- **Call assets** — show the call option only during working hours, otherwise people call a closed office.
- **Small budget** that runs out by midday: limiting the schedule focuses it on the best hours.

When not to restrict: e-commerce with an online form and a morning callback, and any account with too little data to know which hours are bad.

## Bid adjustments by hour and location

On manual CPC and Maximize clicks you can raise or lower bids for hours and locations. Location and schedule adjustments range from -90% to +900%, and combined adjustments cannot exceed +900% ([Google Ads Help](https://support.google.com/google-ads/answer/2732132)). With Target CPA, Target ROAS, Maximize conversions and Maximize conversion value these location and schedule adjustments are not used — Smart Bidding sets bids itself — but the schedule as an on/off setting is still followed. So on Smart Bidding, the lever is the schedule itself and clean conversion data, not percentages. Clean data starts with [conversion tracking](/en/blog/google-ads-conversion-tracking/).

## Worked example: a dental clinic in Chilonzor

Illustrative example. A clinic works 9:00–20:00, targets a 5 km radius with presence, spends 250,000 so‘m a day on manual CPC. After six weeks the hourly report (Segments → Time → Hour of day) looks like this:

| Hours | Cost, so‘m | Leads | Cost per lead, so‘m |
|---|---|---|---|
| 07–10 | 1,050,000 | 9 | 116,700 |
| 10–14 | 3,150,000 | 42 | 75,000 |
| 14–18 | 2,800,000 | 31 | 90,300 |
| 18–21 | 1,900,000 | 14 | 135,700 |
| 21–07 | 1,600,000 | 5 | 320,000 |
| Total | 10,500,000 | 101 | 104,000 |

Decisions: turn ads off 21:00–07:00 (the night leads were called back the next day and few booked); keep 18–21 but at -25%; +15% for 10–14. The night money (1,600,000 so‘m) is redistributed to daytime hours by the budget pacing. If daytime cost per lead stays near 85,000 so‘m, the same budget gives roughly 10,500,000 / 85,000 ≈ 123 leads instead of 101. Check after four weeks, not after four days: hourly data is noisy, and a single expensive day can distort a slot.

## Checklist

- Location option: presence for local service, presence or interest only when people plan from elsewhere.
- City or region chosen deliberately; reach estimate checked.
- Radius sized to how far customers actually travel.
- Exclusions for areas you do not serve.
- Account time zone checked against Tashkent time.
- Schedule matches when someone can answer leads and calls.
- Hourly and location reports reviewed monthly; adjustments only on manual or Maximize clicks bidding.
- Lost impression share by budget checked after changes — see [impression share](/en/blog/google-ads-impression-share/).

## Questions and answers

### Should I always use presence instead of the default?

Not always. For a business that serves only people who are physically in the city, presence is usually better. For tourism, education abroad or medical services for people from other regions, interest can bring real customers.

### What radius is right for my shop?

Start with the distance a typical customer would travel and test it. Narrow it if leads are from too far away; widen it if the budget does not spend.

### Why are my ads still showing at night?

Check the account time zone: the schedule runs on it. Also check that the schedule is set at campaign level for every campaign, not just one.

### Do hourly bid adjustments work with Maximize conversions?

No. With Smart Bidding strategies like Maximize conversions or Target CPA, location and schedule bid adjustments are not used. The schedule itself still limits when ads show.

## Conclusion

Location and schedule settings decide who can see your ad and when, before any keyword or bid. Choose presence for local service, size the radius to real travel distance, run ads when someone can answer, and adjust by hour only with enough data. Level Marketing's free audit includes a check of your location and schedule settings.

## More on this topic

- [Search ads in Tashkent: when you need Google and Yandex](/en/blog/search-ads-tashkent/)
- [Google Ads impression share: how to read lost IS](/en/blog/google-ads-impression-share/)
- [Google Ads Quality Score: what 1–10 means for your CPC](/en/blog/google-ads-quality-score/)
