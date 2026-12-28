---
title: How to customize link previews in Telegram posts
description: How to customize link previews in Telegram posts: media size, position above or below text, choosing the link, website meta tags and bot message settings.
date: 2026-12-27
slug: how-to-customize-link-previews-in-telegram-posts
type: article
tags: Telegram, link preview, posts, Open Graph
key: telegram-post-tagida-havola-chiroyli-oldindan-korinishi
rubric: smm
cohort: biz3
---

How to customize link previews in Telegram posts: while composing, open the preview settings, choose large or small media, place the card above or below the text and, if there are several links, pick the one to show. On the website side the title, description and image must be set correctly.

## What a link preview is made of

A preview is a card under a post showing the page's title, description and media. Telegram added detailed previews in 2015 and later made them adjustable ([Telegram blog](https://telegram.org/blog/reply-revolution)).

| Element | Comes from | Effect |
|---|---|---|
| Title | Page title (usually og:title) | The click decision |
| Description | og:description | A short argument |
| Image or video | og:image | Catches attention |
| Site name | Domain | Trust |

## What you can adjust

The Telegram blog lists three options: change the size of media, show the preview above or below the message and choose which link to preview when there are several. Tapping anywhere in the card opens the link.

1. Put the link into the post text.
2. Before sending, open the preview settings menu.
3. Pick large or small media.
4. Choose above or below the text.
5. With several links, mark the one to show.
6. Check it on a phone.

The menu's place can depend on the app version. For styling the text itself, see [post formatting](/en/blog/telegram-post-formatting/).

## Preparing the website

If the card looks bad, the cause is often the site. Give your developer this:

```
<meta property="og:title" content="Title up to 60 characters">
<meta property="og:description" content="Concrete benefit in 1-2 sentences">
<meta property="og:image" content="https://example.uz/image.jpg">
<meta property="og:url" content="https://example.uz/page/">
```

These are standard Open Graph tags. The image should be sharp and publicly reachable, and the page must not require a password. Keep text on the image short, since it shrinks on phones. If you changed the page but the card is old, caching may be the reason, so check again later.

## In bot messages

For bot messages the preview is controlled by link_preview_options ([Bot API](https://core.telegram.org/bots/api)): disable it, preview a different address, prefer small or large media, or show it above the text. For a receipt or order message, switch the preview off to keep text clean; for a promo post choose a large image.

## From Level Marketing's experience: image and title sell first

We are a marketing agency in Tashkent with more than 200 projects behind us. Studying about 3,000 of our own ad videos (transcribing them and comparing hook and hold rates) taught us that the first seconds decide. In a channel post, the link card and the first sentence play that role.

Our advice: one idea on the image, a concrete benefit in the title and one proof in the description. To track clicks, use a separate address or tag for each campaign and count leads in a CRM or spreadsheet.

In practice the most useful habit is to send the post to your own “Saved Messages” before publishing: if the card is broken, you see it rather than your subscribers. The test takes a minute, while a promo with the wrong picture can sit in the channel all day.

Want your posts and links reviewed? [Request a free audit](/en/request/).

## When the preview does not appear

| Symptom | Cause | Fix |
|---|---|---|
| No card at all | No tags or the page is closed | Add tags, open access |
| Old image | Cache | Upload under a new file name |
| Small image | Small file or small mode | Larger image and large media |
| Wrong link shown | Several links | Choose the right one |
| Preview gets in the way | Need clean text | Remove before sending |

## Which preview for which post

Promotion: large image above the text. Article announcement: small media below, clear title. Price list: no preview, the text is the point. Product page: large image. Illustrative example: a furniture shop in Tashkent posts the page of a new sofa with a large photo and writes the price and delivery time in the text. The picture shows the product and the text answers questions. Plan the publication time ahead with [scheduled posts](/en/blog/scheduling-telegram-posts/).

## A ready template for the card text

The page title and description should not repeat the post: the post creates interest and the card adds specifics. Fill in the template and give it to your developer or site editor.

| Page type | Title pattern | Description pattern |
|---|---|---|
| Product | [Product] from [price] soums | [Delivery time], [payment method] |
| Course | [Name]: starts [date] | [Length], [places], [trial lesson] |
| Service | [Service] in [city] | [What is included] and [how to book] |
| Article | [Question]: [what the answer gives] | [What the reader learns] |

Illustrative example: “Orthopaedic mattress from 1,900,000 soums” with “Delivered across Tashkent in 2 days, instalments available” answers faster than a generic “Our products”. When a price changes, update the page title too, or the card keeps the old figure.

## Pre-publishing check

1. Does the link open on a phone and load quickly?
2. Does the image match the product and is its text readable?
3. Do price and date match the post?
4. Is the right link shown in the preview?
5. Did adding a tracking tag break the link?

Give this list to everyone who posts in the channel. If you find an error, fix the site first and then check the post again.

## Questions and answers

### Will a link hidden in text get a preview?

A link attached to words can produce a preview too. Check on your screen before sending.

### Can I turn off the preview in a channel?

Yes, remove it before sending; for bots use link_preview_options.

### What image size is needed?

Telegram states no precise requirement here. Use a sharp wide image and test it on a phone.

## Summary

A good preview comes from Telegram settings plus website tags. View every post on a phone before sending. A [free audit](/en/request/) can assess your links and content.

## More on this topic

- [Telegram post formatting: bold, spoilers, quotes and links](/en/blog/telegram-post-formatting/)
- [Scheduling Telegram posts: scheduled and silent channel posts](/en/blog/scheduling-telegram-posts/)
- [Telegram channel statistics: how to read them and report monthly](/en/blog/telegram-channel-statistics/)
