---
title: What is a deep link: types and marketing uses
description: A deep link opens a specific screen inside an app: types, deferred deep links, the Firebase Dynamic Links shutdown and a launch checklist.
date: 2026-12-26
slug: what-is-deep-link
type: article
tags: deep link, mobile app, App Links, universal links
key: deeplink-nima
rubric: target
cohort: biz2
---

A deep link is a link that takes a user not to a home page or simply opens an app but to a specific screen inside it. Tapping a discounted product link, for example, opens the app on that product card. In marketing it cuts the number of steps.

## Types of deep links

| Type | App installed | App not installed |
|---|---|---|
| Basic (URL scheme) | opens the screen | often an error or nothing |
| Verified (App Links, Universal Links) | opens the app | opens a web page |
| Deferred | the screen | same screen after install |

On Android verified links are called [App Links](https://developer.android.com/training/app-links), on iOS [Universal Links](https://developer.apple.com/ios/universal-links/); both verify app ownership through the website domain.

## Marketing examples

- A push or SMS opens order status directly.
- An ad opens a promotion page in the app.
- A referral link activates a bonus after install.
- A QR code at a branch opens the menu (see [Instagram QR codes](/en/blog/instagram-qr-code-offline/)).
- An email button returns to the basket.

## Firebase Dynamic Links notice

The widely used Firebase Dynamic Links service is closing: [Google's official FAQ](https://firebase.google.com/support/dynamic-links-faq) (as of December 2026) says it shuts down on 11 January 2027, after which links stop working. If your app relies on it, plan a move to App Links, Universal Links or another solution. For attribution and deep link services see [AppsFlyer](/en/blog/appsflyer-for-business/).

## Launch checklist

| Check | Status |
|---|---|
| App verified against the domain | ☐ |
| Web page opens without the app | ☐ |
| Right screen opens after install | ☐ |
| Tested in messengers and browsers | ☐ |
| Link carries UTM or campaign tag | ☐ |
| Old links redirect | ☐ |

In-app browsers in messengers sometimes fail to hand links to the app, so test on real phones.

## Which business needs it

Deep links help those with their own mobile app: delivery, banking, marketplace, learning platform, fitness booking. A shop or service without an app does not need the tool; a fast mobile page is enough. Ask which screen the person needs and how many steps it takes from the home screen.

## A sample developer task

"Set up Android App Links and iOS Universal Links for example.uz, with links /product/{id}, /promo/{id} and /order/{id}. Without the app open the web page, after install show the same screen, and record UTM parameters." Replace with your own domain and paths, and test each link on both platforms.

## Security

Show personal data only after login and never put phone, password or card data in link parameters, since they stay in history and logs.

## From Level Marketing's experience: fewer steps, fewer losses

Level Marketing is a marketing agency in Tashkent, 3 years old and trusted by more than 30 brands. We do not develop apps, but we take into account that every extra step in an ad journey can cost a customer. So check that the ad and the destination screen match: the product in the ad should open exactly there.

Lead cost in our accounts varies strongly by niche: $0.39 on average for electronics and tool stores, $1.89 for B2B and production. These are lead-form figures and cannot be transferred to app installs. We can trace the path after the click in a [free audit](/en/request/).

Test on various phones in your team, because old and new versions can behave differently.

## UTM and measurement

Campaign parameters must survive in the deep link, or you lose which ad brought the person. Name [UTM tags](/en/blog/utm-tags/) and app analytics consistently. Count install and first purchase as separate events.

## Common mistakes

- Testing only one platform.
- No fallback page for users without the app.
- Losing parameters when copying the link.
- Pointing to a removed product.
- Depending on a closing service.

## Judging the result

Compare the share that reaches the app, the right screen and a purchase with the previous period, and check that blank screens or wrong products drop. Retest old links after each release. In print, QR codes can carry deep links too: tag the source and scan the code on several phones before printing a large run.

## Keep links in one sheet

Log each link's name, target screen, campaign, author, expiry and last test date. After a promotion ends, redirect rather than delete. If you shorten links for SMS or Telegram, test that the shortener still lets the app open.

Keep every link change in the sheet with the old version, so you can roll back quickly, and retest all links the day before a promotion.

## Questions and answers

### How is a deep link different from a normal link?
A normal link opens a page; a deep link opens a specific app screen.

### I have a site but no app. Do I need one?
No, a normal link and a good page are enough.

### When is a deferred deep link needed?
When advertising an app to people who have not installed it.

### Does it work in Instagram?
The in-app browser can behave differently, so test.

## Conclusion

Send the link to the right screen, give a fallback page and test on several devices. A free Level Marketing audit can check the path from ad to purchase.

## More on this topic

- [AppsFlyer explained: attribution, OneLink, SKAN and pricing model](/en/blog/appsflyer-for-business/)
- [UTM tags: how to know where every customer came from](/en/blog/utm-tags/)
- [Google Tag Manager basics: tags, triggers and clean setup](/en/blog/google-tag-manager-basics/)
