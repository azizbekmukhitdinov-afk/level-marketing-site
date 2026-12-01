---
title: UTM naming convention: one dictionary for the whole team
description: How to build a UTM dictionary: lowercase rules, allowed values for source and medium, a campaign name pattern, a builder sheet and cleaning up old messy data.
date: 2026-12-01
slug: utm-naming-convention
type: article
tags: UTM, analytics, GA4, paid ads
key: utm-nomlash-standarti
rubric: target
---

Adding UTM tags is easy; adding them consistently is hard. One media buyer writes "Instagram", another "ig", the social media manager "insta" — and at the end of the month one channel is split across three rows of the report. This article shows how to build a single UTM dictionary for the whole team, a campaign name pattern, a builder sheet, and how to clean up the old mess.

## Why you need a convention: where it breaks

We covered what UTM tags are in the [main article on UTM tags](/en/blog/utm-tags/). The problem here is different: the tags exist, but you can't build a report on them. There are usually three causes:

- **Case.** The Google Analytics 4 help centre says parameter values are [case sensitive](https://support.google.com/analytics/answer/10917952): `utm_source=google` and `utm_source=Google` are two different sources.
- **Synonyms.** "telegram", "tg", "t.me", "telegram_channel" — one source spelled four ways.
- **Meaningless campaign names.** "test2", "new", "campaign_final" — three months later nobody remembers what they were.

As a result, when you group CRM sales by source, half of them land in "other" or "unknown". You can't split a budget between channels with that report. [End-to-end analytics](/en/blog/end-to-end-analytics/) breaks at exactly this link.

## The 6 core rules of the dictionary

1. **Lowercase Latin letters only.** No capitals, no Cyrillic, no emoji.
2. **Underscore only between words** (`_`). A space turns into `%20` in the link, and mixing hyphens with underscores breaks search and filters. Pick one character.
3. **A closed list for each parameter.** source and medium come only from the dictionary; new values are added only by the dictionary owner.
4. **Campaign names follow a pattern**, not free text.
5. **No personal data.** Customer names, phone numbers or emails never go into UTM — the link is visible to anyone.
6. **The dictionary has one owner.** Usually the head of marketing or an analyst. Without an owner the list "grows" within a month.

## source and medium: allowed values

GA4 automatically sorts traffic into channels (Paid Social, Organic Social, Email and so on) based on source and medium. Under the [default channel group rules](https://support.google.com/analytics/answer/9756891), for example, a paid channel needs a medium that matches `^(.*cp.*|ppc|retargeting|paid.*)$`, organic social accepts values such as `social`, and email accepts `email`. So build the dictionary around values GA4 understands.

| Channel | utm_source | utm_medium | Note |
|---|---|---|---|
| Instagram/Facebook ads | instagram or facebook | paid_social | GA4 recognises "paid" |
| Instagram profile link | instagram | social | organic |
| Post in your own Telegram channel | telegram | social | organic |
| Paid post in someone else's Telegram channel | telegram | paid_social | channel name in utm_content |
| Telegram Ads | telegram_ads | cpc | |
| Google Search | google | cpc | for manual links, even with auto-tagging |
| Yandex Direct | yandex | cpc | |
| Email newsletter | email | email | |
| SMS | sms | sms | may end up in Unassigned in GA4 |
| Partner site or blogger | partner_name | referral | |
| QR code (offline) | qr | offline | location in utm_content |

A value that isn't on the list is an error and must be fixed. Channel grouping rules change over time, so compare the dictionary with the GA4 help page once a year.

## The campaign name pattern

utm_campaign is the field that gets messiest. It needs a pattern built from parts, not free text:

`year-month_product_goal_audience_geo`

For example: `2026-12_sofa_lead_lookalike_tashkent`. Each part comes from its own list:

| Part | Allowed values (sample) |
|---|---|
| year-month | 2026-12 (launch month) |
| product | sofa, armchair, mattress, audit |
| goal | lead, sale, traffic, reach, message |
| audience | broad, interest, lookalike, retarget, base |
| geo | tashkent, regions, uz |

utm_content identifies the creative: `video_review_v2`, `carousel_price_v1`. utm_term stays for the keyword in search ads.

One important detail: the campaign name in the ad account and utm_campaign should be identical. Then you can join ad account data with the CRM on a single key.

## Dynamic parameters: don't type values by hand

In Meta ads you don't need to type values into the link — you can put dynamic variables into the URL parameters field. Meta's developer documentation [describes variables](https://developers.facebook.com/docs/instagram/ads-api/guides/url-tags-for-tracking) such as `{{campaign.name}}`, `{{adset.name}}` and `{{ad.name}}`; they store the name as it was when the ad was first published. So if the name follows the pattern, the UTM is clean automatically. If you rename the campaign later, the old name may stay in the link — set the right name before launch.

In Google Ads, auto-tagging (gclid) lets GA4 identify the source on its own when the accounts are linked, but manual UTMs are still useful for saving the lead with its source in the CRM. Conversion setup is covered in [Google Ads conversion tracking](/en/blog/google-ads-conversion-tracking/).

## The builder sheet: links are never typed by hand

The most reliable approach is a UTM builder in Google Sheets. Columns:

| Column | How it's filled |
|---|---|
| Page URL | manually |
| source | drop-down list (from the dictionary tab) |
| medium | drop-down list |
| year-month, product, goal, audience, geo | drop-down lists |
| utm_campaign | formula: joins the parts with `_` |
| utm_content | manually, cleaned with LOWER and SUBSTITUTE |
| Final link | formula |
| Who, when | manually |

The final link formula looks roughly like this: `=A2&IF(ISNUMBER(SEARCH("?",A2)),"&","?")&"utm_source="&B2&"&utm_medium="&C2&"&utm_campaign="&I2&"&utm_content="&LOWER(SUBSTITUTE(J2," ","_"))`. Drop-down lists use the Sheets "Data validation" feature, which rejects values not on the list. More on these functions in [Google Sheets for marketers](/en/blog/google-sheets-for-marketers/).

Add one sentence to the team rules: "A link that isn't in the sheet doesn't go into an ad." That way every link has a history.

## Illustrative example: cleaning old messy data

Illustrative example. A furniture store received 1,200 leads in its CRM over 3 months. The utm_source field has 23 different values: "Instagram", "instagram", "IG", "insta", "tg", "Telegram", "telegram_channel", empty and so on.

The cleaning steps:

1. Export the leads with the source field from the CRM into Sheets.
2. Get the list of unique values (the UNIQUE function).
3. In the next column write the "correct" value for each one — this is the mapping table.
4. Use VLOOKUP or XLOOKUP to add the cleaned source to every lead.
5. Don't delete the original column — keep the new one next to it.

| State | Leads | Share |
|---|---|---|
| Before cleaning: unknown/empty | 380 | 32% |
| After cleaning: unknown/empty | 140 | 12% |
| Instagram (all spellings merged) | 610 | 51% |
| Telegram | 290 | 24% |
| Google | 160 | 13% |

The mapping table reduced 23 values to 6, and the "unknown" share fell from 32% to 12%. The remaining 12% are links with no UTM at all (for example, a profile link without tags). You can't recover them retroactively, but the loss stops from next month.

Keep the mapping table: it will automatically fix new misspellings while the team gets used to the convention.

## Rollout: a 2-week plan

- **Days 1–2.** Build the dictionary tab: source, medium, campaign name parts.
- **Days 3–4.** Build the builder sheet with drop-down lists.
- **Day 5.** A 20-minute walkthrough for the team: why and how.
- **Days 6–10.** Move links in all active ads to the new convention. Don't forget the Instagram bio, the Telegram channel description and QR codes.
- **Days 11–14.** Check incoming leads in the CRM: did the "unknown" share drop?

After that, 10 minutes a month: compare new unique values in the CRM with the dictionary. If ad account and CRM numbers differ, go through the [7 causes in this article](/en/blog/ad-leads-vs-crm-mismatch/).

## Common mistakes

- **UTMs on internal site links.** If a visitor clicks a tagged link inside your own site, the source is overwritten and the original channel is lost.
- **Channel name in utm_medium.** `utm_medium=instagram` is wrong: medium describes the type of channel.
- **Everything in utm_campaign.** If creative, audience and placement are glued into one long string, you can't filter.
- **Forgotten hidden form fields.** The UTM is on the site, but the lead form doesn't pass it to the CRM — the convention is useless.

## Questions and answers

### Can the dictionary use Uzbek or Russian words?

Yes, but in Latin letters only and without apostrophes. `divan` and `tashkent` are fine; Cyrillic and the marks in o‘ and g‘ get encoded in the link and break filters.

### Do I need UTMs for Google if auto-tagging is on?

For GA4, gclid is enough. But to save the lead with its source in the CRM, the form needs to read UTMs, so many teams use both.

### Which source for Instagram ads: instagram or facebook?

One Meta campaign runs on both platforms. If you need to split them, you can put a dynamic platform variable into source; if you don't, choose a single value such as `meta` and stick to it.

### Can I rewrite old data in GA4?

Data already collected in GA4 can't be changed. Cleaning happens outside — in Sheets or a dashboard, through the mapping table.

## Conclusion

A UTM convention is one dictionary tab, one builder sheet and one owner. With all three, at the end of the month you see each channel's leads and sales in a single row and allocate budget by the numbers. If half the sources in your reports are "unknown" today, Level Marketing's free audit will help you find the gaps between ads, links and the CRM.

## More on this topic

- [UTM tags: how to know where every customer came from](/en/blog/utm-tags/)
- [Ads Manager leads don't match your CRM: 7 causes and a check](/en/blog/ad-leads-vs-crm-mismatch/)
- [Instagram link sticker in Stories: placement, text, UTM, CTR](/en/blog/instagram-link-sticker-stories/)
