---
title: Meta custom audiences: 5 types, sizes and where to use them
description: The custom audience types in Meta: website, customer list, engagement, app and CRM data. Retention limits, minimum size and what each one is good for.
date: 2026-12-01
slug: meta-custom-audiences
type: article
tags: meta ads, custom audiences, retargeting, paid social
key: meta-custom-auditoriyalar
rubric: target
---

A custom audience is the only way to tell Meta "these people already know me". Interest and age targeting looks for strangers; a custom audience is built from people who visited your website, messaged you on Instagram or bought from you. Below are the five types, the retention and size of each, and how they work in the three main jobs: retargeting, exclusions and lookalike seeds.

## How a custom audience differs from regular targeting

With regular targeting you give Meta a rough portrait: "Tashkent, 25–45, interested in home renovation". The algorithm finds matching people, but they don't know you yet. A custom audience is a list of specific people who did something: opened a page, watched a video, filled in a form.

That leads to three practical conclusions:

- **Warm people need a different message.** Someone who knows you should see an answer to an objection, a price, a guarantee or an offer, not a "who we are" video.
- **The audience will be small.** For a small business it ranges from a few hundred to a few tens of thousands of people. So the budget is small too.
- **A custom audience also works as a filter.** To remove buyers from ads meant for new customers, you need exactly this tool.

The general logic of retargeting is in a separate article: [Retargeting: how to bring back people who didn't buy](/en/blog/how-retargeting-works/).

## 5 types: a quick map

In Ads Manager, under Audiences, click "Create custom audience" and the sources split into two groups: your sources (website, app, customer list, offline/CRM activity) and Meta sources (Instagram account, Facebook Page, video, lead form, Instant Experience and others).

| Type | Where the data comes from | Retention (maximum) | Best job |
|---|---|---|---|
| Website visitors | Meta Pixel and Conversions API | 180 days | Bring people back to price, cart or request pages |
| Customer list | Phones and emails you upload (CRM export) | No expiry until you update the list | Exclude customers, lookalike seed, repeat sales |
| Engagement (Instagram, Facebook, video, lead form) | Actions inside Meta | Up to 730 days for Instagram and Page, 90 days for lead forms | Main retargeting for businesses without a website |
| App activity | SDK events in your app | Set in the audience settings | Installed the app but didn't buy |
| Offline/CRM events | Sales sent through Conversions API | Set in the audience settings | Audiences based on in-store or office sales |

The retention limits come from Meta's developer documentation: 1 to 180 days for [website audiences](https://developers.facebook.com/docs/marketing-api/audiences/guides/website-custom-audiences), and for [engagement audiences](https://developers.facebook.com/docs/marketing-api/audiences/guides/engagement-custom-audiences) up to 730 days for Instagram and Page, 90 days for lead forms. The interface changes from time to time, so check the maximum Ads Manager shows when you create an audience.

### Website visitors

With the Pixel and Conversions API installed, every visit and event on your site (page view, add to cart, request) becomes raw material for audiences. This is the most precise type: you know exactly which page a person viewed. Setup guide: [Meta Pixel and Conversions API: 2026 setup guide and changes](/en/blog/meta-pixel-and-conversions-api/). Segments by page, event and time are covered in detail here: [Website custom audiences](/en/blog/meta-website-custom-audiences/).

### Customer list

You export phones and emails from your CRM and Meta matches them with its users. The data is hashed before upload ([Meta documentation](https://developers.facebook.com/docs/marketing-api/audiences/guides/custom-audiences)). Not everyone is found: the number is outdated, the account was opened with another number, and so on. Using the international format (with 998) raises the match share. Before using your customer base for ads, check consent and legal requirements: [Customer database and personal data in Uzbekistan: a guide](/en/blog/customer-database-personal-data-uzbekistan/).

### Engagement audiences

In Uzbekistan many businesses have no website and sell in Instagram Direct. In that case engagement audiences are the main tool: profile visitors, people who messaged, people who watched 50% of a video, people who opened a lead form but didn't submit it. In detail: [Engagement audiences](/en/blog/meta-engagement-audiences/).

### App and offline/CRM sources

App audiences are only for businesses with an app connected to the Meta SDK. The offline source appears when real sales from your CRM are sent back to Meta through Conversions API. The setup is harder, but it gives you a list of people who paid rather than people who left a request — the best possible lookalike seed.

## Size: how many people you need

Meta shows an estimated size for a custom audience, and for small ones may show "low" instead of a number. Practical rules:

- **Lookalike seed.** Meta's documentation says the seed needs at least 100 people from one country ([lookalike documentation](https://developers.facebook.com/docs/marketing-api/audiences/guides/lookalike-audiences)). That is a technical minimum; a seed of a few thousand people gives a better lookalike. More here: [Lookalike audiences: how to find people like your customers](/en/blog/lookalike-audiences/).
- **Retargeting.** You can run ads to an audience of a few hundred people, but frequency climbs fast. Combine small audiences (website + Instagram + video) or extend the window.
- **Exclusion.** No size requirement: even a list of 50 people is worth excluding.

## Illustrative example: sizing a furniture store's audiences

Illustrative example. A furniture store has 4,000 buyer phone numbers in its CRM, 9,000 website visitors a month and 25,000 Instagram profile visitors a month.

| Audience | Calculation | Approximate size |
|---|---|---|
| Customer list | 4,000 phones × 55% match | ~2,200 |
| Website, 30 days | 9,000 visits, ~70% unique | ~6,300 |
| Catalogue pages, 30 days | 6,300 × 40% | ~2,500 |
| Instagram profile visitors, 30 days | 25,000, ~60% unique | ~15,000 |

The plan follows from these numbers. Retargeting combines catalogue page visitors and Instagram profile visitors (~17,000 after removing overlap). The lookalike seed is the list of 2,200 buyers. The same list is excluded from the new-customer campaign. If retargeting gets 3 million soums a month at 15,000 soums per 1,000 impressions, that is 200,000 impressions — up to 12 per person on average across 17,000 people. That is a lot for one month, so either cut the retargeting budget or rotate creatives more often.

## Three jobs: retargeting, exclusion, seed

The same audience is used in three ways, and the rules differ:

| Job | Which audience | Main rule |
|---|---|---|
| Retargeting | Website, engagement, app | Match the window to the buying cycle: quick purchase 7–14 days, expensive purchase 60–180 days |
| Exclusion | Customer list, people who left a request, staff | Required in every cold campaign |
| Lookalike seed | Buyers, the most valuable customers | Better quality beats bigger size |

### What changes with Advantage+ audience

In Advantage+ audience, a custom audience you add is not a hard limit but a suggestion: Meta looks for those people first and then goes wider. If you need to reach only warm people, set audience controls or choose the original audience options. Exclusions stay in the settings, but check the interface note in every campaign. More here: [Advantage+ audience: when broad targeting works and when not](/en/blog/advantage-plus-audience/).

## 6 common mistakes

- **1.** The customer list was uploaded once and not refreshed for six months. New buyers don't get excluded and keep seeing ads.
- **2.** One audience of "all website visitors" for 180 days. Someone who checked the price yesterday and someone who read a blog post five months ago get the same message.
- **3.** Retargeting and cold campaigns don't exclude each other, so two campaigns compete for the same person.
- **4.** Lookalikes built from a poor seed: all leads, including those who never answered the phone.
- **5.** Staff and partners stay in the audience and distort the numbers.
- **6.** The Pixel is only on the home page, so page-based segments come out empty.

## Questions and answers

### Does creating a custom audience cost money?

No, creating an audience is free. You only spend money when ads are shown to it.

### Do I need custom audiences without a website?

Yes. Instagram and Facebook engagement audiences, video viewers and lead form audiences work without a website. A customer list from your CRM doesn't depend on a website either.

### What share of a customer list gets matched?

It depends on the quality of the base: number format, how current the numbers are, and which number people used to register with Meta. You'll see the real share in the audience size; bring all numbers to one format before uploading.

### How many custom audiences do I need?

A small business usually needs 5–8: buyers, people who left a request, website (7 and 30 days), Instagram engagement (30 and 90 days), video viewers and lead form openers who didn't submit.

## Conclusion

A custom audience is a list of warm people, and it does three jobs: brings them back, filters out the wrong people and gives Meta a model for finding new customers. Connect the sources first (Pixel, CRM export, Instagram), then segment by window and size, and refresh the lists every month. If you want to see which audiences sit unused in your ad account, request a free audit from Level Marketing.

## More on this topic

- [Retargeting: how to bring back people who didn't buy](/en/blog/how-retargeting-works/)
- [Lookalike audiences: how to find people like your customers](/en/blog/lookalike-audiences/)
- [Meta Pixel and Conversions API: 2026 setup guide and changes](/en/blog/meta-pixel-and-conversions-api/)
