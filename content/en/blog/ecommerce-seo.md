---
title: Ecommerce SEO: category pages, product pages and filters
description: Ecommerce SEO for an online store: category vs product pages, filters and duplicates, product descriptions, out-of-stock pages, structured data and priorities.
date: 2026-12-01
slug: ecommerce-seo
type: article
tags: seo, ecommerce, online store, website
key: onlayn-dokon-seo
rubric: target
---

An online store has hundreds or thousands of pages, yet most of its search traffic comes from a handful of them. Many owners start by writing a description for every product, when the biggest opportunity usually sits in category pages. On top of that, filters generate thousands of useless URLs that confuse search engines. Here is where to start with ecommerce SEO and what not to waste time on.

## Category pages vs product pages: who gets which query

A store site has two main page types, and they answer different queries.

| Page type | Example query | Query volume | What it needs |
|---|---|---|---|
| Category | "kids' sneakers", "gas stove price" | Large | Short intro, filters, a clear heading, internal links |
| Subcategory or filter | "4-burner gas stove", "girls' sneakers size 30" | Medium | Its own URL only if there is demand |
| Product | "GP-5040 gas stove price" | Small but hot | Unique description, specs, price, availability, reviews |
| Article or guide | "how to choose a gas stove" | Medium | Links to categories |

The takeaway: category pages are your shop window. People more often search for a type of product than for an exact model. So first perfect your 10–20 main categories: a precise title, a useful 2–4 sentence intro (how to choose, typical price range), the product list and common questions further down. How to collect queries for categories: [Keyword research: building a keyword list for Google Ads and SEO](/en/blog/keyword-research/).

Do not put a long block of "SEO text" above the product grid. Visitors came to see products; keep a short helpful intro at the top and put the detailed guide below or in a separate article.

## Filters and duplicate pages

Filters such as colour, size, brand and price help shoppers, but every combination creates a new URL. With 5 filters of 10 values each, the theoretical combinations run into millions. Crawlers spend time on them, and important pages get indexed later.

Google's guidance on faceted navigation ([Google Search Central](https://developers.google.com/search/docs/crawling-indexing/crawling-managing-faceted-navigation)), in short:

- If you do not need filtered URLs in search, you can block them in robots.txt; product pages and the unfiltered category must stay crawlable.
- Google does not index the part of a URL after "#", so putting filters in the fragment also reduces crawl load.
- rel="canonical" from a filtered page to the main category is a softer signal and less effective long term.
- If filtered pages should be indexed: separate parameters with "&", keep filter order consistent, and return 404 for combinations with no results.

A practical rule: **a filter with demand gets its own page; a filter without demand stays out of the index**. If people search "Samsung TVs" or "55-inch TV", give those a permanent clean URL with its own title and intro. Nobody searches "price 2 to 3 million + black + Wi-Fi", so that combination does not belong in the index. More on canonicals: [Canonical tag: how to consolidate duplicate pages](/en/blog/canonical-tag/).

Product variants are another source of duplicates. Google recommends that each variant (colour, size) can have its own URL; if a variant is set with an optional parameter, the URL without the parameter should be canonical ([Google Search Central](https://developers.google.com/search/docs/specialty/ecommerce/designing-a-url-structure-for-ecommerce-sites)).

## Product descriptions

A description copied from the manufacturer or supplier also appears on hundreds of other sites. Such a page does not stand out in search. Yet writing unique text by hand for 3,000 products is not realistic either.

The answer is priorities:

- **Top products (10–20% by sales or margin):** a fully unique description covering who it suits, what problem it solves, how it differs from the neighbouring model, size and care, delivery terms.
- **Other products:** a template with an accurate spec table, good photos, 2–3 useful sentences and reviews.
- **All products:** image descriptions, a precise name (brand + model + key feature), price and availability shown as text. On images: [Image alt text: how to write it for your site and Instagram](/en/blog/alt-text/).

The best source for descriptions is customer questions. What does your sales manager explain most often on the phone? Fit, warranty, installation: all of that belongs in the description.

Customer reviews are another resource. They add natural text to the product page in the words people actually use for the product, and they answer questions the description missed. Ask for a review a few days after delivery, once the product has been tried, and publish both positive and lukewarm ones: a page with nothing but five stars earns less trust than an honest mix.

## Out-of-stock and discontinued products

This is where stores lose a lot of traffic: the product sells out, the page is deleted, and the backlinks and rankings vanish with it. The table below is our practical recommendation:

| Situation | What to do | In structured data |
|---|---|---|
| Temporarily out, will return | Keep the page, add "expected date" and a "notify me" button, show similar products | OutOfStock, or BackOrder / PreOrder |
| Discontinued, direct replacement exists | 301 redirect to the new model | — |
| Discontinued, no replacement, has traffic and links | Keep the page, mark "no longer sold", list alternatives | Discontinued |
| Discontinued, no traffic | 404 or 410, remove internal links | — |

Do not redirect every sold-out product to the home page: redirecting to an unrelated page confuses both people and search engines. For an empty category, Google suggests noindex or a 404 ([Google Search Central](https://developers.google.com/search/docs/specialty/ecommerce/designing-a-url-structure-for-ecommerce-sites)).

## Structured data

Product markup (schema.org) on product pages helps search show price, availability and rating. Google's accepted availability values include InStock, OutOfStock, BackOrder, PreOrder, Discontinued and others; pick the single most fitting one ([Google Search Central](https://developers.google.com/search/docs/appearance/structured-data/product-snippet)). Note that Google recommends this markup for pages about one product, not for category pages.

A minimal checklist:

- Product: name, image, description, brand.
- Offer: price, currency (UZS), availability.
- Rating and reviews: only if the reviews are actually visible on the page.
- BreadcrumbList: the category path.

Price and availability in the markup must match the page. The price is updated on the site while the old one stays in the markup: that is the most common mistake.

## Worked example

**Illustrative example.** A home appliance store has 1,800 products and 60 categories. The owners worked out where to put their SEO budget:

| Area | Pages | Approx. monthly searches | Workload |
|---|---|---|---|
| Main categories | 20 | 40,000 | 20 intros and titles |
| Filters with demand | 30 | 15,000 | 30 new URLs |
| Top products | 180 | 8,000 | 180 descriptions |
| Other products | 1,620 | 6,000 | Template |

If the main categories average a 3% CTR and a 1.5% purchase conversion rate, 40,000 searches bring 1,200 visits and 18 orders a month. At an average order of 4 million soums, that is 72 million soums in revenue. Hand-writing descriptions for 1,620 ordinary products costs far more and targets nearly 7 times less search volume. So categories and in-demand filters come first.

## Priority list

1. Indexing and technical health: sitemap, robots.txt, duplicates, 404s. See [Website indexing: why a page is not in Google](/en/blog/website-indexing/).
2. Sort out filters: which are indexed, which are blocked.
3. 10–20 main categories: title, intro, FAQ.
4. Permanent pages for filters with demand.
5. Unique descriptions for top products.
6. Product and BreadcrumbList markup.
7. A rule for out-of-stock products.
8. Site speed, especially on phones: [Website speed: how a slow page wastes your ad leads](/en/blog/website-speed/).
9. Guide articles with internal links to categories.

## Questions and answers

### How much text does a category page need?

Two to four sentences at the top are enough: what is there, how to choose, the price range. Put the detailed guide lower down or in a separate article. The product list is the main thing.

### If I sell on Instagram or Telegram, do I need a website?

To get search traffic, yes. Social media pages rarely rank for product queries. On selling through channels: [Online store marketing: sales from Instagram, Telegram and ads](/en/blog/marketing-an-online-store/).

### Does hiding the price affect SEO?

A page without a price is weak for searches containing "price" and loses the buyer. Show the price, as "from…" if needed.

### What if one product sits in several categories?

Give the product one permanent URL and let the categories link to it. If the category path is part of the URL, make one version canonical.

## Conclusion

Ecommerce SEO starts not with product descriptions but with categories, tidy filters and technical health. Then come top products, structured data and a rule for out-of-stock items. To find out where your store is losing search traffic, book a free audit with Level Marketing.

## More on this topic

- [Canonical tag: how to consolidate duplicate pages](/en/blog/canonical-tag/)
- [XML sitemap: what to include and how to submit it](/en/blog/xml-sitemap/)
- [Internal linking: how to connect the pages of your website](/en/blog/internal-linking/)
