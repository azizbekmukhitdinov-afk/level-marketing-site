---
title: Google Merchant Center explained: product feed and Uzbekistan
description: What Google Merchant Center is, how to fill a product feed, photo and price rules, whether Uzbekistan is on the list and who needs it, with a filled feed example.
date: 2026-12-13
slug: google-merchant-center-for-business
type: article
tags: Google Merchant Center, product feed, Google Shopping, online store, Google Ads
key: google-merchant-center-biznes-uchun
rubric: sotuv
---

Google Merchant Center is a free Google account where a store uploads its product list, called a feed: name, price, photo and availability. Google uses that data to show products in the Shopping tab, in search results and in Shopping ads. The account does not sell anything itself. It turns your catalogue into data Google can read.

## What Google Merchant Center is for

In ordinary search a person types "running shoes size 42" and sees text links. A store connected to Merchant Center can appear as a card with a photo, a price and the store name. The shopper sees the price before clicking, so there are fewer clicks, but they are warmer.

The account does three jobs:

- stores and validates product data (it lists errors and restrictions);
- lets you show products in free listings, where the region and the rules allow it;
- feeds products into Shopping ads in Google Ads. For the ads side, see [How to set up Google Ads](/en/blog/how-to-set-up-google-ads/).

## What Merchant Center Next was and why the name changed

Merchant Center Next was the redesigned version that replaced the old interface in 2024. A July 2026 notice in Google's Help Center says the "Next" branding is being removed from the interface, articles and emails, and the platform is simply called Google Merchant Center; accounts, product data and campaigns are unaffected ([Merchant Center Next is now Merchant Center](https://support.google.com/merchants/answer/17252069)). Searches for "Next" and for plain "Merchant Center" are about the same product.

## Does Google Merchant Center work in Uzbekistan

Short answer: on Google's official page Uzbekistan is in the table, but it has no marker for the Shopping tab, so nothing can be promised.

What the page shows. Google's [Supported languages and currencies](https://support.google.com/merchants/answer/160637) page gives a table of target countries for Shopping ads and free listings. Uzbekistan appears there with the currency "Uzbekistani Som (UZS)". Some countries in the table carry a † mark meaning "the Shopping tab is available to users in this country". The Uzbekistan row has no such mark.

Careful conclusions:

- you cannot say that a buyer in Tashkent will certainly see Google Shopping results;
- the table shows that UZS is supported as a target-country currency, but real impressions must be checked in your account reports (impressions, clicks);
- rules change, so reopen the page before you decide.

For exporters the logic differs: you choose the target country yourself, and currency and language must match it. Paying for the ads is a separate question: [Paying for Google Ads from Uzbekistan: cards, currency, errors](/en/blog/paying-for-google-ads-from-uzbekistan/).

## Google Merchant Center product feed: attribute table

A Google Merchant Center feed is a table, or an automatic export, where one product is one row. The required attributes are in Google's [Product data specification](https://support.google.com/merchants/answer/7052112). The main ones:

| Attribute | What to enter | Rule |
|---|---|---|
| id | SKU or internal code | unique and stable, up to 50 characters |
| title | product name | up to 150 characters, no promo words or ALL CAPS |
| description | description | up to 5,000 characters, matches the page |
| link | product page | verified domain, http/https |
| image_link | main photo | clean view, no watermarks |
| price | price and currency | format `15.00 USD`, decimal point |
| availability | stock status | in_stock, out_of_stock, preorder, backorder |
| brand | brand | leave empty for unbranded goods, do not write "N/A" |
| gtin / mpn | barcode / manufacturer code | gtin of 8, 12, 13 or 14 digits; only if certain |

The tax rule depends on the country: in the US and Canada the price excludes tax, elsewhere it includes VAT. How this applies to you is a question for your accountant or soliq.uz.

### A filled feed example

Illustrative example: a store of handmade leather wallets preparing to export to a market from the list.

| Attribute | Value |
|---|---|
| id | HAM-014-BK |
| title | Leather wallet, black, 11 × 9 cm, holds 6 cards |
| description | Genuine leather, 6 card slots, coin pocket. Hand-stitched. |
| link | https://example.uz/black-wallet |
| image_link | https://example.uz/img/ham-014-bk-1.jpg |
| price | 24.00 USD |
| availability | in_stock |
| brand | (your brand name, if you have one) |
| condition | new |
| identifier_exists | no |

Notice that the title has no "CHEAP!" or "-30%", the price equals the website price and the photo carries no text. Those three rules prevent most disapprovals.

## Product photo requirements

Under Google's [image_link rules](https://support.google.com/merchants/answer/6324350) the photo must show an unobstructed, clean view of the item. Do not add discounts, prices, "free shipping", watermarks, QR codes or a logo added after production. On size, the page says a 500 × 500 pixel minimum applies from 31 January 2027, 1500 × 1500 or larger is recommended, and files can be up to 16 MB. The product should fill roughly 75 to 90 percent of the frame, and robots.txt must not block Googlebot and Googlebot-image.

A beautiful Instagram ad image is a mistake here: prepare a separate clean shot for Merchant Center.

## A worked example: 120 products

Illustrative example. A store has 120 products and 18 are disapproved on the first upload. Causes: 9 have text on the photo, 5 have a website price that differs from the feed price, 4 have outdated availability. Calculation: 18 ÷ 120 = 15 % of products are not shown. After the fixes all 120 take part. Your numbers will differ, but the order is the same: group the causes and fix the most frequent one first.

## From Level Marketing's experience: catalogue discipline lowers the cost of an enquiry

We are a marketing agency in Tashkent: 3 years in business, 25+ specialists, more than 200 projects and over $700,000 of ad budgets managed in Meta accounts. The numbers below are averages across our ad accounts for lead-form ads; they are ad metrics, not sales.

| Niche | Average cost per lead |
|---|---|
| Electronics and tool stores | $0.39 |
| Furniture and interior | $4.39 |

In electronics stores an instalment offer brings the lead cost to the $0.16–0.47 range. For a tool store a Tashkent-only audience cost $0.68 against $0.45 country-wide. The practical rule: the more exact the product data (price, availability, photo), the clearer the offer, so advertising works better on top of a tidy product card.

For a local seller the main channel is often Meta and Instagram, and those need the same inputs: a clean photo, the right price, real stock. Learning to build a feed forces that discipline. For what this looks like in a store, see [iComfort case: Instagram and paid ads for an electronics store](/en/blog/case-icomfort/).

If you want your ads or catalogue reviewed, [request a free audit](/en/request/): we start with a brief and a plan, then launch the ads, and once a month we present the report in person at the client's office.

## Six checks before you submit the feed

1. Does the website price equal the feed price, including currency and rounding?
2. Does `availability` match real stock? Mark sold-out items `out_of_stock`.
3. Does every product page open (no 404)?
4. Are photos free of text, borders and watermarks?
5. Are titles within 150 characters, with colour or size for variants?
6. Are contact details, delivery and payment terms stated openly on the site? (Check Google's current policy requirements.)

This is a shortcut of Google's rules, but as a weekly routine it works: run the feed through these six questions once a week.

## Who needs Merchant Center and who does not

| Situation | Is Merchant Center needed |
|---|---|
| Exporting store, target country on the list | Yes, worth testing |
| Small store selling only in Tashkent | Little benefit for now: local channels first |
| Services (clinic, education) | No, there is no product feed |
| Store without a website | No: you need a site first |

Local channels by type: an Instagram or Telegram catalogue, marketplace listings, your own site (for example [WooCommerce](/en/blog/woocommerce-for-business/)) and ordinary Google search ads. Compare them with the criteria in [Google Ads vs Meta Ads](/en/blog/google-ads-vs-meta-ads/). How Google sees your site is shown by [Google Search Console](/en/blog/google-search-console-guide/).

## Google Merchant Center login and first steps

You sign in with a Google account. The order: 1) create the account and enter business details; 2) verify your site domain; 3) choose the target country and currency; 4) upload the feed (manually, as a table, or through your site platform); 5) fix disapprovals. Your site platform may have a ready integration, so check its help.

On AI: Merchant Center has assistive options (for example automatic image improvements), but read confirmed features only on Google's pages. For titles and descriptions an external AI such as ChatGPT, Claude or Gemini helps. Sample prompt: "Rewrite these 10 product names to Google feed rules: up to 150 characters, no promo words, with colour and size". Check the result against the product: AI can invent a specification.

## Questions and answers

### Is Google Merchant Center free?

The official pages list no fee for opening an account and uploading products to free listings. Shopping ads are paid through Google Ads. Check current terms on the page.

### Why is a feed disapproved?

Most often: text on photos, price mismatch, outdated availability, a page that does not open. The issues section in the account shows the exact cause.

### How is Merchant Center Next different from the regular one?

It is not: per the July 2026 notice the "Next" name is being removed and there is one platform.

### Does a store in Uzbekistan need it?

If you export or want to test Shopping visibility in a target market, yes. Otherwise start with local channels.

## Conclusion

Merchant Center is a tool for order in product data. For Uzbekistan the official page shows the currency but no Shopping-tab mark, so check real impressions in the reports before building a plan on it. For advertising strategy, [request a free audit](/en/request/).

## More on this topic

- [Google Search Console guide for business owners](/en/blog/google-search-console-guide/)
- [What is WooCommerce: cost, 12-month budget and payments](/en/blog/woocommerce-for-business/)
- [Performance Max campaigns: when they fit a small business](/en/blog/performance-max-campaigns/)
