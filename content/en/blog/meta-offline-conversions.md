---
title: Meta offline conversions: sending CRM sales back to your ads
description: How to send CRM sales to Meta: why it matters, 4 ways to connect through the Conversions API, match quality, and the mistakes that break the signal.
date: 2026-12-01
slug: meta-offline-conversions
type: article
tags: conversions api, crm, meta ads, offline conversions
key: meta-oflayn-konversiyalar
rubric: target
---

In many businesses, ads bring a lead and the sale happens later: on the phone, in the office or in the store. Meta only sees the lead, so it looks for people who leave the cheapest leads, without knowing whether they buy. Offline conversions close that gap. Sales from your CRM go back to Meta, and the algorithm learns to find people who buy, not just people who fill in forms. Here is why it matters, how to connect it and how to check data quality.

## The problem: Meta cannot see the sale

Imagine two ad sets. The first brings leads at 15,000 soums, the second at 25,000. In Ads Manager the first looks better. But in the CRM, 3% of the first ad set's leads turned into sales and 12% of the second's. The second is far more profitable, yet Meta moves budget to the first.

This is the [cheap leads trap](/en/blog/cheap-leads-trap/). The reason is simple: the algorithm optimises only the result it can see. If you never send it a "this person bought" signal, it will never know.

Offline conversions give you three things:

- **Optimisation.** The algorithm looks for people similar to buyers.
- **Reporting.** Ads Manager shows which campaign and creative brought real sales.
- **Audiences.** It becomes easier to exclude buyers from retargeting and build lookalikes from them.

## How it works now: everything goes through the Conversions API

Meta used to have separate offline event sets and an Offline Conversions API. Meta replaced them with the Conversions API: offline events are now [sent through the Conversions API to a dataset](https://developers.facebook.com/documentation/ads-commerce/conversions-api/offline-events). If a guide tells you to "create an offline event set", it is out of date.

There are two main scenarios:

| Scenario | When it fits | Main identifier |
|---|---|---|
| CRM integration for lead forms (Conversion Leads) | Leads come from Meta lead forms, sales happen in the CRM | Meta lead ID |
| Offline events (sales in a store, office or by phone) | Leads come via website, Direct, calls; sale happens offline | Phone, email, name, city |

### CRM integration for lead forms

If your leads come from Meta lead forms, this is the most precise route. According to Meta's [CRM integration documentation](https://developers.facebook.com/docs/marketing-api/conversions-api/conversion-leads-integration), your CRM must store the 15–17 digit Meta lead ID and you should upload data at least once a day. The Conversion Leads optimisation adds more conditions: at least 200 leads a month, the stage you optimise for happens within 28 days of the lead, and the conversion rate to that stage is between 1% and 40%. This optimisation only works with lead forms.

For the lead ID to reach your CRM, the lead form must be connected properly; see [Connect a Meta lead form to your CRM](/en/blog/connect-meta-lead-form-to-crm/).

### Offline events

If the lead came through the website or a call and the sale closed in the office, the CRM sends a Purchase event with the customer's contact details. For store and offline events, Meta requires `action_source` set to `physical_store` and recommends uploading in real time or daily. Sending old events is limited, so saving them up for a monthly upload will not work.

## 4 ways to connect

| Route | Who it suits | Upside | Downside |
|---|---|---|---|
| Your CRM's built-in Meta integration | If your CRM has one | Fast, no developer | Not every CRM has it; limited stage mapping |
| Partner integration in Events Manager | Popular CRMs | Set up in the interface | Limited list |
| Middleware such as Make or Zapier | Custom CRM or Google Sheets | Little or no code | Monthly fee, errors need watching |
| Direct Conversions API | Custom CRM with a developer | Full control, cheap | Developer time, hashing must be right |

Whichever route you choose, the question is the same: which CRM stage goes to Meta as which event. A simple scheme: "qualified lead" (confirmed by a sales rep), "meeting held", "payment". Stage definitions must be the same for everyone, or Meta gets a noisy signal. For qualification criteria, see [Qualified leads](/en/blog/qualified-lead/).

## Match quality: does Meta recognise the customer?

Meta has to link a CRM sale to a person who saw the ad. It does so by comparing the data you send (phone, email, name, lead ID) with Meta users. Events Manager shows a score for this, Event Match Quality, on a 10-point scale.

Rules that improve matching:

- **Phone in full format.** Country code, digits only: 998901234567. Not "90 123-45-67" or "+998 (90)…".
- **Email lowercase, no spaces.**
- **Personal data is hashed.** Phone and email are sent as SHA-256 hashes; the lead ID is not hashed.
- **Several identifiers.** Not just the phone: name, city, country, and email and lead ID if you have them.
- **Deduplication.** Give each sale a unique order ID. [Duplicate leads in the CRM](/en/blog/duplicate-leads-in-crm/) send one sale twice and distort reporting.

When handling customer data, remember the legal side too: who has access, how the database is stored and consent. See [Customer database and personal data in Uzbekistan](/en/blog/customer-database-personal-data-uzbekistan/).

## Illustrative example: a training centre

Illustrative example. A training centre gets 600 leads a month from Meta lead forms on an ad budget of 18m soums.

| Metric | Before connecting | After connecting (2–3 months) |
|---|---|---|
| Leads | 600 | 480 |
| Cost per lead | 30,000 soums | 37,500 soums |
| Qualified leads (confirmed by a rep) | 180 (30%) | 216 (45%) |
| Enrolled students | 54 | 72 |
| Cost per student | 333,000 soums | 250,000 soums |

In this example leads got more expensive and fewer, so someone looking only at Ads Manager might say things got worse. But the cost per student fell by about 25%. Decision rule: once the CRM is connected, judge campaigns by cost per qualified lead and per sale, not by cost per lead. The conditions also fit: 600 leads and a 30% rate to qualified lead meet the Conversion Leads requirements.

## Pre-launch checklist

- Every lead in the CRM has a source: lead form, website, Direct or call.
- Leads from lead forms keep their lead ID.
- Stage definitions are written down and every rep reads them the same way.
- Phone numbers are normalised to one format.
- Every sale has a unique ID.
- A test event has been sent in Events Manager and shows as received.
- After the first week, match quality and the number of received events are checked against the CRM.

## Common mistakes

- **Monthly uploads.** The signal arrives late and old events may be rejected. Upload at least daily.
- **Stages depend on the rep.** One marks "qualified" for mere interest, another only after payment. Write down stage definitions first.
- **Phone numbers in mixed formats.** Matching drops and a large share of sales gets lost.
- **Only payments are sent.** With few sales, the algorithm lacks signal. Send an intermediate stage too.
- **Not reconciling Ads Manager and CRM.** Gaps remain after connecting; the causes are in [Ads Manager leads don't match your CRM](/en/blog/ad-leads-vs-crm-mismatch/). Which day a sale is credited to depends on the [attribution window](/en/blog/meta-attribution-window/).

## Questions and answers

### Do I need offline conversions if sales happen on my website?

If payment happens on the site and the pixel and Conversions API send a Purchase event, a separate offline integration is not required. You need it when the sale closes off the site: by phone, in an office or in a store.

### Is it worth it with fewer than 200 leads a month?

Yes. Even without Conversion Leads optimisation, sales appear in reporting and you can compare campaigns by sales. Excluding buyers from retargeting also gets easier.

### Can I send sales from Direct and Telegram?

If the CRM has the customer's phone number, you can send it as an offline event. But matching on phone alone is less precise than a lead ID from a lead form.

### How long does setup take?

A few hours with a built-in integration, a day or two through middleware, and with your own API it depends on the developer's schedule. Most of the time goes into cleaning up CRM stages.

## Conclusion

Meta optimises only what it can see. If you do not send sales back from the CRM, it will keep hunting for cheap leads. Define your stages, normalise phone formats, send data daily and judge campaigns by cost per sale. If you want to check how well your ad account and CRM are connected, book a free audit with Level Marketing.

## More on this topic

- [Meta Pixel and Conversions API: 2026 setup guide and changes](/en/blog/meta-pixel-and-conversions-api/)
- [Ads Manager leads don't match your CRM: 7 causes and a check](/en/blog/ad-leads-vs-crm-mismatch/)
- [The cheap leads trap: plenty of low-cost leads, flat revenue](/en/blog/cheap-leads-trap/)
