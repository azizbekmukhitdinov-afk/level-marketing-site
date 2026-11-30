---
title: Meta title explained: length in pixels and a formula that works
description: What a meta title (title tag) is, when Google rewrites it, why length is measured in pixels rather than characters, and a ready formula for service pages.
date: 2026-11-30
slug: meta-title
type: article
tags: SEO, meta title, website, Google
key: meta-title-nima
rubric: target
---

A meta title is the text inside the `<title>` tag in a page's HTML: it shows in the browser tab, and Google and Yandex use it to build the blue headline in search results. People read this one line before they ever see your site, and they decide whether to click based on it. Below: how the title works, when Google changes it, how to measure length, and formulas for service pages and articles.

## How a meta title works

In the page code a title looks like this: `<title>Apartment renovation in Tashkent — prices and timelines | Usta.uz</title>`. People see it in three places:

- in search results, as the blue clickable headline;
- in the browser tab and in bookmarks;
- when a link is shared in a messenger (if no separate og:title is set, many services take the title).

Google calls this a "title link" and generates it automatically. According to [Google Search Central](https://developers.google.com/search/docs/appearance/title-link), the source is not only the `<title>` element: Google also looks at the main visible title on the page, `<h1>` and other headings, og:title, large prominent text and even the anchor text of links pointing to the page. So the title is the strongest signal, but not the only one. That is why the title and the H1 on the page must not contradict each other — more on this in our article on [heading structure H1–H3](/en/blog/heading-structure-h1-h2/).

The title matters for rankings too: it explains what the page is about. But its most visible effect is on click-through. Of two pages sitting at the same position 5, the one with the more precise headline gets more clicks. How click-through is calculated is covered in [What is CTR](/en/blog/what-is-ctr/).

## When Google rewrites your title

Many owners are puzzled: "I wrote one thing, Google shows another." Google's official documentation lists the main reasons:

| Reason | What it means | What to do |
|---|---|---|
| Half-empty title | For example, only "- Brand" is left | A full, meaningful title on every page |
| Obsolete title | Title says 2024, the page says 2026 | When the date changes, update the title |
| Inaccurate title | Title does not match the content | Rewrite the title to match the page |
| Micro-boilerplate | Near-identical titles across many pages | Add a distinguishing word (city, service type) |
| No clear main title | Several headings of the same size | One clear H1 on the page |
| Language or script mismatch | Page in Latin script, title in Cyrillic | Title in the page's language and script |
| Duplicated site name | The site name already shows in the result | Keep the brand short |

The last rows matter a lot in Uzbekistan: if your site is in three languages, each language version needs a title in its own language. A Russian title on an Uzbek page is a ready reason for Google to replace it. The Latin versus Cyrillic question is covered in [Uzbek search: Latin, Cyrillic and Russian-language queries](/en/blog/uzbek-search-latin-cyrillic/).

## Length: pixels, not characters

Google does not set a hard character limit for titles. Its documentation says the title link is truncated as needed, typically to fit the device width. So the limit is screen width, not character count.

In practice this means wide letters such as "M", "W" and many Cyrillic capitals take a lot of room, while narrow ones like "i", "l", "t" take little. A 60-character Russian title (Cyrillic has many wide letters) and a 60-character Uzbek Latin title will be cut at different points. The Uzbek characters "o‘" and "g‘" also add width.

A practical rule (not an official limit, just a working benchmark):

- put the main meaning in the first 40–50 characters so it still reads if cut;
- aim for roughly 50–65 characters in total;
- put the brand at the end — losing it to truncation is no disaster;
- check on mobile: in Uzbekistan most searches happen on phones.

How do you know the title is cut? The simplest way: once the page is indexed, search Google for `site:yoursite.uz` and look at the result on a phone and on a laptop.

## A formula for service pages and articles

There is no magic in writing a title, just one question: "What did the person type, and what do they want to see?" How to find that phrase is covered in [Keyword research](/en/blog/keyword-research/). The formulas below help you fit the phrase into a headline.

| Page type | Formula | Illustrative example |
|---|---|---|
| Service page | Service + city + benefit/difference + brand | Dental implants in Tashkent — fitted in 1 day |
| Product page | Product + key feature + price/delivery + brand | Orthopaedic mattress 160×200 — free delivery |
| Category | Category + range + city | Office chairs: 120 models, delivery across Tashkent |
| Article | Topic + concrete outcome or question | Meta title explained: length and formula |
| Home page | Brand + what you do + where | Usta.uz — apartment renovation in Tashkent |
| Contacts | Brand + location + contact | Usta.uz address and phone — Chilanzar office |

For the examples in the table, "| Brand" goes at the end (on the home and contacts pages the brand is already at the start). Rules:

- **One page, one main query.** A title listing "renovation, plumbing, electrics, air conditioning" answers none of those searches clearly.
- **Keyword first.** Eyes scan left to right, so the first words count most.
- **No repetition.** "Renovation Tashkent, renovation cheap, renovation quality" looks spammy to Google and gets replaced.
- **Unique per page.** The same "Usta.uz — the best service" on 30 service pages is micro-boilerplate.
- **The page keeps the promise.** If the title says "prices", the page needs a price table.

## Uzbek and Russian versions

On a bilingual site you do not translate titles; you write one for each language, because people search differently. Illustrative example: Uzbek searchers mix "kvartira remont" and "uy ta’mirlash", while Russian searchers type the Russian phrase for "turnkey apartment renovation". So:

- Uzbek: "Kvartira ta’miri Toshkentda — kalit topshirish, narxlar | Usta.uz"
- Russian: the same meaning, written with the words Russian-speaking searchers actually use, ending with "| Usta.uz".

Same meaning, but each language uses the wording people really type.

## A worked example with numbers

Illustrative example. A Tashkent dental clinic's "Dental implants" page gets 4,000 impressions a month in Search Console, average position 6, CTR 1.5% — that is 60 clicks. Old title: "Implantation | DentaPlus". It has neither the city nor a benefit.

New title: "Dental implants in Tashkent — consultation and 3D scan | DentaPlus". If CTR rises to 2.5% at the same position:

| Metric | Before | After |
|---|---|---|
| Impressions | 4,000 | 4,000 |
| CTR | 1.5% | 2.5% |
| Clicks | 60 | 100 |
| Leads (5% conversion) | 3 | 5 |

Two extra leads a month for changing one line. For a clinic, one implant patient is valuable, so an hour of work pays off. The numbers are illustrative: your page may gain more or less, which is why you measure.

## How to check it in practice

1. **Open the page source.** Press Ctrl+U in the browser (Cmd+Option+U on Mac) and search for `<title>`. You will see at once whether it is empty, duplicated or doubled.
2. **Search Console → Performance.** In the "Pages" tab find pages with many impressions and low CTR — their titles are the first to rewrite. How to work with the report: [Google Search Console guide](/en/blog/google-search-console-guide/).
3. **Yandex Webmaster.** Its "Titles and descriptions" tool flags duplicate titles and descriptions. Yandex's advice is on its [official help page](https://yandex.com/support/webmaster/en/search-results/title): avoid generic words like "Home", do not repeat keywords, set the brand apart at the start or end.
4. **Keep a sheet.** In Google Sheets: URL, old title, new title, change date, CTR for 4 weeks before and after. Do not change everything at once, or you will not know what worked.

## Common mistakes and myths

- **"The longer the title, the more keywords."** No: a long list gets cut and looks like spam.
- **"The brand must come first."** Unless you are a well-known brand, give the first spot to what people search for.
- **The site builder left a default title.** "Home", "Untitled" and similar are common, especially when a site is assembled quickly from a template. Ways to build a site: [How to build a business website](/en/blog/how-to-build-a-business-website/).
- **Title and H1 must be identical.** They don't have to be. They should match in meaning, but the title is written for the results page and the H1 for the person on the page.
- **"Changed the title today, rankings move tomorrow."** The search engine has to recrawl the page first, which can take days or weeks.

## Questions and answers

### What is the difference between a meta title and an H1?

The title is a tag inside `<head>`; you see it in results and in the browser tab. The H1 is the main visible headline on the page itself. Both should be about the same topic, but they need not be word-for-word identical.

### Google changed my title. Is that a penalty?

No. It means Google decided your title fits the query or the page less well. Check the reasons in the table above: an old date, boilerplate, a language mismatch or an unclear H1.

### Can I put a phone number or a price in the title?

A price or a benefit such as "free delivery" can work well in a title if it is on the page and does not change often. A phone number usually just takes up space — put it in the description or on the page.

### Does every page need a title?

Yes, every page that should be indexed needs a unique title. In a large catalogue you can generate titles from a template, but the template should include the product name and its main feature.

## Conclusion

The meta title is the shortest but most-read text on your site. It tells the search engine what the page is about and nudges people to click. One page, one query; keyword first; a concrete benefit; the page's own language; and a length that fits a phone screen — in most cases those five rules are enough. If you would like your titles, descriptions and page structure reviewed together, book Level Marketing's free audit and we will show you which pages are losing clicks.

## More on this topic

- [Meta description explained: a formula with examples per page](/en/blog/meta-description/)
- [Heading structure H1–H3: page outline and common mistakes](/en/blog/heading-structure-h1-h2/)
- [What is SEO? How to rank a website in Google and Yandex](/en/blog/what-is-seo/)
