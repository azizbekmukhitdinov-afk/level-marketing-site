---
title: Meta website custom audiences: pages, events and time on site
description: How to build Meta website custom audiences by page, event and time on site, with retention up to 180 days and ready segments for service businesses and online shops.
date: 2026-12-01
slug: meta-website-custom-audiences
type: article
tags: meta ads, retargeting, meta pixel, custom audiences
key: sayt-tashrifchilari-auditoriyasi
rubric: target
---

Website visitors are the cheapest audience to bring back with ads, yet in many ad accounts they sit in a single "all visitors, 180 days" list. The result: someone who checked the price yesterday and someone who read a blog post six months ago see the same ad. This article covers how to split a website audience by page, event and time, which window suits which business, and how to work out the budget from audience size.

## What you need: Pixel, Conversions API and events

A website audience is built from data collected by the Meta Pixel. The Pixel must be on every page of the site, not just the home page, otherwise page-based segments come out empty. Because of browser restrictions the Pixel doesn't see every visit, so connecting the server-side Conversions API is recommended. Setup guide: [Meta Pixel and Conversions API: 2026 setup guide and changes](/en/blog/meta-pixel-and-conversions-api/).

Beyond page views, key actions should be sent as events: ViewContent (product or service page), AddToCart, InitiateCheckout, Lead (request) and Purchase. Without events you can only work with URLs, and that fails on sites where the form opens in a pop-up or the URL doesn't change.

## 4 ways to build the audience

In Ads Manager, choose "Custom audience" → "Website" as the source and you get several rule types:

| Rule | How it works | When it helps |
|---|---|---|
| All visitors | Any page on the site | Small site with little traffic, broad retargeting |
| Specific pages | URL "contains" or "equals" | Price, service and category pages |
| Time spent | Top 25%, 10% or 5% most active visitors | Isolating the most interested people on a high-traffic site |
| By event | ViewContent, AddToCart, Lead, Purchase | Shops and sites with a request form |

Every rule has a retention window from 1 to 180 days — the limit stated in [Meta's developer documentation](https://developers.facebook.com/docs/marketing-api/audiences/guides/website-custom-audiences). Rules can be combined (AND/OR) and excluded, for example "added to cart BUT did not purchase". Event rules also let you refine by frequency or value (for example, opened a product page more than twice).

## How to choose the window

The window is how many days a person stays in the audience. It follows from the buying cycle: how long people usually take to think, compare and decide.

| Business type | Buying cycle | Main windows |
|---|---|---|
| Clothing, cosmetics, flowers | A few days | 3, 7, 14 days |
| Services (clinic, training centre) | 1–4 weeks | 7, 30, 60 days |
| Furniture, renovation, electronics | 1–3 months | 14, 30, 90 days |
| Real estate, expensive equipment | 3–6 months or more | 30, 90, 180 days |

The rule is simple: the shorter the window, the warmer the person and the more direct the offer. For cycles longer than 180 days the website audience isn't enough — upload people who left a request from your CRM as a customer list. Map of all sources: [Meta custom audiences](/en/blog/meta-custom-audiences/).

## Segments for a service business

A service website has no cart; the main signals are which page a person viewed and whether they left a request. A ready scheme:

- **Price page, 14 days, no request.** The warmest segment. Ad: a video explaining what the price includes, or a first-consultation offer linking to a lead form.
- **Service page, 30 days.** A separate segment for each service (for example, implants and whitening). Ad: results and process for that specific service.
- **Blog readers, 60 days.** Still colder. Ad: useful expert content, then a request.
- **People who left a request (Lead), 30 days.** Excluded from retargeting and cold campaigns; a manager calls them.

On landing page structure and which blocks bring requests: [A landing page that converts: the structure, block by block](/en/blog/landing-page-that-converts/).

## Segments for an online shop

A shop already has a chain of events, so segments follow the funnel stages:

| Segment | Window | Exclude | Ad idea |
|---|---|---|---|
| Viewed a product (ViewContent) | 14 days | AddToCart | The viewed product, reviews, delivery terms |
| Added to cart | 7 days | Purchase | Cart reminder, free delivery threshold |
| Started checkout | 3 days | Purchase | Payment methods, answers to questions |
| Purchased | 30–180 days | — | Excluded from cold campaigns, later a related product |

In shops with a catalogue, Advantage+ catalog ads use these segments automatically, but you can also build them by hand in a regular campaign.

## When a time-on-site audience works

The "top 25% most active visitors" rule works in percentages: Meta ranks visitors by time spent on the site and takes the top slice. So it only makes sense with enough traffic. At 1,500 visits a month, the top 10% over 30 days is just a few dozen people, and ads barely deliver to them. At 20,000 visits a month or more, the rule isolates people who studied the blog or catalogue closely.

Another catch: more time doesn't always mean interest. People also linger when a page loads slowly or they can't find the price. So use the time audience together with a page or event: "opened a service page AND in the top 25% most active".

## How to lay segments out across campaigns

A separate campaign per segment splits a small budget too thin, and the algorithm doesn't get enough data to learn. A practical layout:

- **One retargeting campaign** with 2–3 ad sets inside: "hot" (price, cart, 3–14 days), "warm" (service or product page, 30 days) and, if needed, "cool" (blog, 60–90 days).
- **Ad sets exclude each other:** the hot segment is removed from the warm ad set, otherwise one person ends up in two ad sets competing with each other.
- **Each ad set gets its own creative**, refreshed every 2–3 weeks, because a small audience tires of the same ad quickly.

This structure sits apart from the cold campaign, and the cold campaign excludes all website visitors and customers.

## Illustrative example: budget from audience size

Many mistakes come from giving retargeting "whatever is left over". The right way is to calculate from audience size:

**Daily budget = audience size × target impressions per person per day × CPM / 1,000**

Illustrative example. A clothing shop's "added to cart, 7 days, no purchase" audience has 400 people. The goal is 1.5 impressions per person per day, and the cost per 1,000 impressions (CPM) is 20,000 soums.

- 400 × 1.5 = 600 impressions a day
- 600 × 20,000 / 1,000 = 12,000 soums a day

If you put 50,000 soums a day on this audience, you get 2,500 impressions — more than 6 per person per day. The ad becomes annoying, and the cost per result goes up instead of down. In practice Meta won't reach the whole audience, so after the calculation check Frequency in the report once a week.

For services the maths is the same. A clinic's website gets 6,000 visitors a month; about 700 people viewed the price page in the last 14 days (illustrative). At 1 impression a day and a CPM of 18,000 soums: 700 × 1 × 18,000 / 1,000 = 12,600 soums a day, ~380,000 soums a month. That is small next to a cold campaign, yet it covers the warmest people.

## Common mistakes

- **URL rule too broad.** If the word "price" also appears in a blog post URL, blog readers land in "viewed the price". List your URLs in advance.
- **Pop-up form, URL doesn't change.** Without a thank-you page you can't isolate people who left a request by URL — set up the Lead event.
- **No exclusions.** Someone who already left a request or bought keeps seeing "leave a request" ads for another week.
- **One ad for every segment.** Splitting segments only pays off if each one gets its own message.
- **Judging by last click.** Retargeting often "closes" a purchase and looks better in the report than it is. How to read it: [Meta attribution window: how to read results in your report](/en/blog/meta-attribution-window/).

Warm people from Instagram can be added to the same retargeting: [Engagement audiences](/en/blog/meta-engagement-audiences/).

## Questions and answers

### My site is small, 1,000 visits a month. Do I need a website audience?

Yes, but don't over-split it. A 30–60 day "all visitors" audience minus people who left a request, combined with an Instagram engagement audience, is enough.

### How do I keep people longer than 180 days?

Website audiences don't allow it. Upload people who left a request or bought from your CRM as a customer list — it has no expiry.

### Why is the audience smaller than my site analytics?

Meta only counts visitors it could match to its users, and browser restrictions and cookie refusals also play a part. Connecting Conversions API narrows the gap.

### When does a new audience fill up?

The audience is built from data the Pixel has already collected, not only from the moment you create it. If the Pixel is new, the list fills gradually.

## Conclusion

A website audience works when three things are in place: the Pixel and key events on every page, several windows matched to the buying cycle, and a separate message plus exclusions for each segment. Calculate the budget from audience size and watch frequency. If you want to know which segments your site traffic can support, request a free audit from Level Marketing.

## More on this topic

- [Meta custom audiences: 5 types, sizes and where to use them](/en/blog/meta-custom-audiences/)
- [Retargeting: how to bring back people who didn't buy](/en/blog/how-retargeting-works/)
- [Meta Pixel and Conversions API: 2026 setup guide and changes](/en/blog/meta-pixel-and-conversions-api/)
