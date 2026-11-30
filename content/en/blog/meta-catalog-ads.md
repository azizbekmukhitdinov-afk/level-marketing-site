---
title: Meta catalog ads: feed, product sets and retargeting
description: How Advantage+ catalog ads work: a catalog in Commerce Manager, product sets, feed quality, retargeting and finding new buyers for an online store.
date: 2026-12-01
slug: meta-catalog-ads
type: article
tags: catalog ads, meta ads, online store, retargeting
key: katalog-reklamasi
rubric: target
---

When an online store has hundreds of products, making a separate ad for each one is impossible. Catalog ads (now called Advantage+ catalog ads in Meta) solve this: you build one template and Meta picks the most relevant product from your catalog for each person. But this is not a switch-on-and-forget tool. Results depend entirely on the quality of your catalog and feed. Below is what to prepare, how to structure it and where money usually leaks.

## What catalog ads are and who needs them

In a normal ad you say "here is this dress". In a catalog ad you say "here are our 600 products, decide who should see which". Meta takes product data from the catalog (image, name, price, link) and assembles the ad dynamically for each user.

The format pays off most when:

- **The range is large**: roughly 50 products or more, with prices and stock changing often.
- **The website has a cart and checkout**, or at least product pages and an order button.
- **People view a product and come back to buy later**: clothing, shoes, cosmetics, appliances, home goods.

If you sell 5–10 services and close deals in Direct or by phone, catalog ads are usually extra complexity. Such a business does fine with regular [retargeting](/en/blog/how-retargeting-works/) and strong creatives.

## What you need to launch

Catalog ads stand on three legs: the catalog, website events, and matching IDs between them.

| Element | Why it matters | Common mistake |
|---|---|---|
| Catalog in Commerce Manager | Product list: ID, name, price, image, link, availability | Feed uploaded once and never updated |
| Meta Pixel and Conversions API | ViewContent, AddToCart, Purchase events | Events fire but carry no product ID |
| ID match | The ID in the event equals the ID in the catalog | "SKU-123" on the site, "123" in the catalog |
| Facebook Page and ad account | Ads run through them | Catalog sits in a different business portfolio |

According to Meta's developer documentation, catalog ads need the [ViewContent, AddToCart and Purchase events](https://developers.facebook.com/docs/meta-pixel/get-started/advantage-catalog-ads) with a `content_ids` or `contents` parameter, and those IDs must match the IDs in your catalog. We covered event setup in detail in [Meta Pixel and Conversions API](/en/blog/meta-pixel-and-conversions-api/).

For feed formats, Meta accepts [XML and CSV/TSV files](https://developers.facebook.com/docs/marketing-api/advantage-catalog-ads/faq). Stores on Shopify, WooCommerce or similar platforms usually have a ready integration. On a custom-built site, a developer creates a feed URL and you schedule Commerce Manager to fetch it, for example daily.

## Feed quality: half of the result lives here

In catalog ads, the feed makes the creative, not you. Your feed is your ad copy and your image.

**Image.** A product on white works in a catalog but looks like a marketplace listing in the feed. Lifestyle photos or a template with a frame often perform better. For good photos without a studio, see [AI product photos](/en/blog/ai-product-photos/).

**Name.** Not "Dress 2245" but "Women's linen dress, 3 colours". The name shows in the ad and it is what people read.

**Price and discount.** If the feed has an old price, people see a different one on the site and trust drops. Use the separate sale price field for discounts.

**Availability.** An out-of-stock product in an ad is wasted money. The feed must stay in sync with stock.

**Categories and custom labels.** Product type, brand, season and margin tier are fields you will need later to build product sets.

### A 10-minute feed check

- In Commerce Manager, the errors and warnings section is empty or understood.
- Open 10 random products: do price and image match the website?
- In the events section, the catalog and pixel ID match rate is high.
- Sold-out products are marked out of stock.
- Images are clean and of a similar format.

## Product sets: what to advertise

A product set is a filter inside the catalog: for example "price above 300,000 soums", "women's clothing" or "new collection". Running the whole catalog as one set is easy but not always right.

| Set type | When to use | Note |
|---|---|---|
| All products | Start, small catalog | Meta finds what sells |
| Bestsellers | Small budget, need quick results | Things people already buy |
| High margin | Margins differ, ROAS is not equal | Stops cheap items eating the budget |
| Seasonal or promo | Holiday, collection change | Switched on and off by date |
| Low-priced entry products | Win a new buyer | Then move them to pricier items |

The main rule: split sets by margin and stock logic, not by pretty categories. If cheap accessories sell a lot and the expensive product barely shows, that is not Meta's fault; it is the result of your set structure.

## Retargeting and finding new buyers

Catalog ads work in two ways.

**Retargeting.** Someone who viewed a product or added it to the cart without buying is shown that product or a similar one. This is the most precise scenario: "you looked at this, and it is still in stock". The usual logic:

- added to cart, did not buy: a short window of a few days;
- viewed the product: a somewhat longer window;
- buyers: excluded, or shown complementary products (cross-sell).

Detailed rules for choosing window length are in [Retargeting windows](/en/blog/retargeting-windows/).

**Finding new buyers (prospecting).** Here Meta shows catalog products to people who have not visited your site but may be interested. It runs on a broad audience and relies on the logic of [Advantage+ audience](/en/blog/advantage-plus-audience/). Signal matters: the more clean Purchase events you send, the faster the algorithm learns.

## Illustrative example: budget and results

Illustrative example. A clothing online store in Tashkent, 420 products in the catalog, average order 380,000 soums, average margin 35%.

| Metric | Retargeting | New buyers |
|---|---|---|
| Monthly budget | 6m soums | 14m soums |
| Purchases | 48 | 52 |
| Cost per purchase | 125,000 soums | 269,000 soums |
| Revenue | 18.2m soums | 19.8m soums |
| ROAS | 3.0 | 1.4 |
| Margin (35%) minus ads | 0.4m soums | –7.1m soums |

At first glance the new-buyer campaign loses money. But [ROAS](/en/blog/what-is-roas/) only sees the first purchase. If a third of those 52 customers buy twice more during the year, repeat purchases add roughly 13m soums of revenue. Decision rule: judge the new-buyer campaign by customer value over 3–6 months, not by first-purchase ROAS, and do not inflate retargeting just because it looks cheap. It also takes credit for people who were going to buy anyway.

## Common mistakes

- **Too much retargeting budget.** With a small audience, someone sees the same sneakers 15 times in a week. When [ad frequency](/en/blog/ad-frequency/) goes above 4–5 in 7 days, results drop and the brand becomes annoying.
- **No template.** A white background and a name alone go unnoticed in the feed. Add a frame, a price badge or "free delivery".
- **One catalog, several websites.** Two domains in one catalog mix up the IDs.
- **Lagging feed.** The price changes in the evening, the feed updates once a week.
- **Catalog ads only.** The dynamic format does not tell a brand story. It works better alongside video and regular creatives.

## Questions and answers

### Can I run catalog ads without a website, with only an Instagram shop?

You can create a catalog, but retargeting and optimisation rely on website events. Without a site and a pixel, catalog ads lose most of their power. For a small store, a simple site with product pages and an order form is enough to start.

### From how many products do catalog ads pay off?

There is no hard line. A practical rule: if you have more than 30–50 products and advertising them by hand takes time, it is worth testing. With 10 products a regular carousel is enough.

### How often should the feed update?

It depends on how fast prices and stock change. For most stores once a day is enough; for fast-moving ranges, several times a day.

### Do catalog ads replace regular creatives?

No. They answer "which product to show". The question "why buy from us" is answered by video, reviews and the offer.

## Conclusion

Catalog ads are one of the strongest tools for a store with a large range, but they only work with a clean feed, correct events and thought-through product sets. Check the catalog and ID matching first, then launch retargeting, and judge the new-buyer campaign by customer value. If you want to know what shape your catalog and events are in, book a free audit with Level Marketing: we will review your ad account and show where money is leaking.

## More on this topic

- [Retargeting: how to bring back people who didn't buy](/en/blog/how-retargeting-works/)
- [Online store marketing: sales from Instagram, Telegram and ads](/en/blog/marketing-an-online-store/)
- [Creative fatigue: when ads burn out and how to replace them](/en/blog/creative-fatigue/)
