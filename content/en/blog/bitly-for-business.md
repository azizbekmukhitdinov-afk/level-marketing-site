---
title: What is Bitly: short links, QR codes and pricing (Dec 2026)
description: What Bitly is, free plan limits and prices as of December 2026, and how to measure a banner QR code: a worked cost-per-scan and cost-per-lead example with UTM tags.
date: 2026-12-13
slug: bitly-for-business
type: article
tags: Bitly, short links, QR code, UTM tags, ad analytics
key: bitly-biznes-uchun
rubric: target
---

Bitly is an online service that shortens long links, creates QR codes and counts clicks and scans. The free plan gives 5 short links and 2 QR codes a month; deeper analytics sit on paid plans. For a business the main value is knowing which banner, Story or post actually brings people.

## What Bitly is and what it does

Bitly (bitly.com) turns a long address into something like `bit.ly/abc123`, counts the clicks and builds a QR code for that link. On its own site the products are called URL Shortener, QR Code Generator, Pages (a link-in-bio style page) and Analytics.

A short link does two jobs. The first is a tidy, memorable address: you cannot print a long URL on a banner or type it into a Story. The second is measurement: if every placement gets its own link, you can see which placement works.

One important limit: Bitly does not bring customers and does not show sales. It records only that a person opened the link or scanned the QR code. Leads and orders are counted separately, as described below.

## Bitly pricing and free plan limits (as of December 2026)

The figures below come from Bitly's official pricing page, bitly.com/pages/pricing. Prices change, so check the page before paying. The official page says nothing about paying with Uzbek cards or about a Russian or Uzbek interface, so neither can be promised.

| Plan | Price | Links per month | QR codes per month | Data history |
|---|---|---|---|---|
| Free | $0 | 5 | 2 | not shown in the comparison table |
| Core | $10 a month ($120 a year) | 100 | 5 | 30 days |
| Growth | $29 a month ($348 a year) | 500 | 10 | 4 months (120 days in the comparison table) |
| Premium | $199 a month ($2,388 a year) | 3,000 | 200 | 1 year |
| Enterprise | custom | custom | custom | 2 years |

Things worth knowing:

- The free plan includes 3 custom back-halves and 2 landing pages; clicks and scans are listed as unlimited. The plan itself is labelled "With Ads".
- The UTM Builder (adding UTM tags inside Bitly) starts at Core in the official comparison table.
- Branded links on your own domain start at Growth.
- Core and above include Bitly Assist, which creates links and analyses results with AI. The table also lists integrations with AI assistants (ChatGPT, Claude and others).

## Three practical uses

### 1. Banner and flyer: tracking offline through a QR code

A QR code fits on a banner, flyer, business card or packaging. The key rule: every placement gets its own link and its own QR. If three banners share one code, you will never know which of them worked.

A QR code alone is rarely scanned. Put one concrete promise next to it, such as "Scan for a quote in one minute", and send people to a request form. Ways to make a plain QR code are covered in [How to create a QR code for free: Chrome, Canva, phone](/en/blog/how-to-create-a-qr-code/).

### 2. A short link in the Instagram bio and Stories

An Instagram profile has a single link field. A short link keeps the bio clean. More useful still: separate links for Stories, Reels descriptions and the bio show where clicks come from. Bio wording samples are in [Instagram bio examples: 12 ready-made templates for business](/en/blog/instagram-bio-examples/).

### 3. Comparing channels

Put the same offer in three places: the bio, a Telegram channel and a banner. Give each its own link. After a week, set clicks and leads side by side. This is not exact accounting, but it answers "where should we look next".

## Bitly and UTM tags: how to combine them

Bitly tells you how many clicked. Google Analytics 4 tells you what they did afterwards. UTM tags connect the two: add `utm_source`, `utm_medium` and `utm_campaign` to the long URL, then shorten it in Bitly. GA4 reads these parameters as campaign data; see Google's guide at [support.google.com/analytics/answer/10917952](https://support.google.com/analytics/answer/10917952).

Illustrative example:

`https://yoursite.uz/en/request/?utm_source=banner&utm_medium=qr&utm_campaign=chilanzar-dec`

Paste that URL into Bitly, create the QR and print it on the banner. The free plan has no UTM Builder, so you type the parameters by hand. Agree the naming rules first: there is a ready system in [UTM naming convention: one dictionary for the whole team](/en/blog/utm-naming-convention/) and [UTM tags: how to know where every customer came from](/en/blog/utm-tags/). The analytics side is set up as in [Google Analytics 4 basics: setup for a small business website](/en/blog/google-analytics-4-basics/).

## Worked example: three banners, cost per scan and per lead

The numbers below are an illustrative example, not research. Suppose three banners are placed, each with its own QR and UTM tag. At month end we take scans from Bitly and leads from GA4 or the CRM.

| Banner | Printing and placement | Scans | Cost per scan | Leads | Cost per lead |
|---|---|---|---|---|---|
| A (by the highway) | 1,200,000 soums | 340 | 3,529 soums | 17 | 70,588 soums |
| B (inside a mall) | 800,000 soums | 95 | 8,421 soums | 2 | 400,000 soums |
| C (bus stop) | 2,000,000 soums | 410 | 4,878 soums | 12 | 166,667 soums |
| Total | 4,000,000 soums | 845 | 4,734 soums | 31 | 129,032 soums |

The formula: cost per scan = spend ÷ scans (1,200,000 ÷ 340 ≈ 3,529). Cost per lead = spend ÷ leads.

The takeaway: the highest scan count is not what matters, the cheapest lead is. Banner A is second in scans and first in leads. Banner B turned out the most expensive, so next month it makes sense to move it to a spot like A. Remember that a scan is a person raising a phone, not a customer, and scans can include repeats by the same person. A lead is not a sale either: a call and a meeting still follow.

## From Level Marketing's experience: keeping ad numbers and offline numbers apart

Level Marketing is a marketing agency in Tashkent: 3 years old, 200+ projects, 30+ brands, and more than $700,000 of ad budgets managed in Meta ad accounts. The numbers below are ad numbers for lead-form ads, not sales.

In real estate and construction, across our ad accounts a lead from a lead form costs about $2.02 on average: $1.29 for the whole country and $2.75 in the regions. What does that mean for you? It is a yardstick. If a lead from a banner costs much more than an online lead, the banner may be doing brand work but is expensive as a lead source. Such a banner needs a different goal: not "how many leads" but "how many views".

A second practical rule: in your report, keep online leads and QR leads on separate rows. Mark a Meta form lead as "Meta" and one that came through a QR as "Banner", or two different prices blur into one average. We present the monthly report in person at the client's office, so every number needs a clear source.

A third rule: answer a lead within 30 minutes. If the QR worked but the request sits unanswered for half a day, the cost of the scan is wasted.

A public real-estate case: [Global Avenue case: 100 apartments sold in 6 months](/en/blog/case-global-avenue/). To review your banners, QR codes and online ads together, [request a free audit](/en/request/).

## Bitly risks and limits

**Distrust of short links.** You cannot see where a short link leads, so some people will not click. In official letters to clients, contracts and financial topics, a full address or a link on your own domain earns more trust. Branded links start at Growth.

**The free plan is small.** Five links a month will not cover even one modest campaign: three banners, a bio, Stories and Telegram already need more.

**A printed QR cannot change.** Once a banner is printed, the code stays. Bitly describes its QR codes as "dynamic", meaning the destination can be changed later, but the number of redirects depends on the plan: 5 a month on Core and none on Free. What happens to a printed QR when a plan ends or an account is lost, check in the official terms before paying.

**Account access.** Links and QR codes belong to one account, so do not hand out the password in a chat. Protecting business accounts is covered in [Business account security: protecting Instagram and Telegram](/en/blog/business-account-security/).

**Use from Uzbekistan.** The official page says nothing about availability in Uzbekistan, payment methods or language choice. Before a paid plan, check that payment goes through.

## Alternatives: UTM + GA4, Linktree, Taplink

Bitly is not the only route. Choose by task:

| Criterion | Bitly | UTM + GA4 (no shortening) | Linktree / Taplink |
|---|---|---|---|
| Main job | short link, QR, click count | what a visitor did on the site after the click | several links on one bio page |
| Short address | yes | no (long URL) | the page address is short |
| QR code | yes, limit depends on plan | needs a separate QR generator | some services offer it, check the official page |
| On-site behaviour | no | yes (GA4) | limited |
| Price | free plus paid plans | free (GA4) | depends on plan, see the official page |

If you need a bio page, read [What is Linktree: a link-in-bio page, prices and structure](/en/blog/linktree-for-business/) and [What is Taplink: a link-in-bio page for Instagram and 5 mistakes](/en/blog/taplink-for-business/). If you only need measurement, UTM plus GA4 is often enough, and Bitly adds a convenient short link.

## Who Bitly is for

- **A fit:** a business with offline advertising (banner, flyer, packaging) that wants results by QR; an SMM team with many links across Stories and bio.
- **Not required:** a small Instagram-only business with no website, where the link is set once. A free QR generator or a bio page is enough.
- **Be careful:** in financial and official letters a short link may reduce trust.

## Questions and answers

### Is Bitly free?

There is a free plan: 5 links and 2 QR codes a month, 2 landing pages. The plan is labelled "With Ads". Extended analytics, the UTM Builder and branded links are on paid plans. Read exact prices at bitly.com/pages/pricing.

### Can a Bitly link have an expiry date?

The official pricing page lists "Link Expiration" as a separate feature, so the user sets the date. The page gives no rule on how long free-plan links live. Check the Bitly help centre before an important campaign.

### How do I make a QR code in Bitly?

Sign in, open QR Codes, paste a link (long or short), choose the design and download PNG, JPEG or SVG. SVG is handy for print. Test the code with a phone before sending it to the printer.

### Do I need Bitly if I already use UTM tags?

UTM tags identify the campaign, while Bitly shortens the link, builds the QR and counts clicks. They complement each other: UTM works for GA4, Bitly gives people a convenient address.

## Conclusion

Bitly does one small job well: a short link, a QR code and a click count. Its strength is giving every placement its own link so results can be compared. The free plan is too small for that, so run a trial campaign for 2–3 weeks first and move to a paid plan only if you need it. If you want banners, QR codes and online ads counted together to see where the money should go, ask Level Marketing for a free audit.

## More on this topic

- [UTM tags: how to know where every customer came from](/en/blog/utm-tags/)
- [How to create a QR code for free: Chrome, Canva, phone](/en/blog/how-to-create-a-qr-code/)
- [What is Linktree: a link-in-bio page, prices and structure](/en/blog/linktree-for-business/)
