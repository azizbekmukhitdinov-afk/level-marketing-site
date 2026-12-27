---
title: What is a progressive web app and when a business needs one
description: What is a progressive web app: a website you can install on a phone. How it works, how it differs from a native app, requirements and a cost example.
date: 2026-12-27
slug: what-is-a-progressive-web-app
type: article
tags: PWA, web app, mobile app, website, business
key: progressive-web-app-nima
rubric: biznes
cohort: biz3
---

A progressive web app (PWA) is a website that opens in the browser but can also be installed on a phone's home screen and run in its own window like an ordinary app. One codebase serves many devices, no app store is required, and with proper setup some pages stay available without internet.

According to [web.dev](https://web.dev/articles/what-are-pwas), a good PWA should be capable, reliable and installable.

## How a PWA works

Three parts sit behind it. The first is a site served over HTTPS. The second is a manifest file that sets the name, icon, colours and launch style. The third is a background script called a service worker: it caches pages, so the app can open faster on a weak network and show a clear message offline. Push notifications use the same mechanism.

The [MDN documentation](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Making_PWAs_installable) says an installable app must be served over HTTPS (or from localhost during development).

## How to install one on a phone

On Android, Chrome usually offers "install app" or "add to home screen". On iPhone, MDN notes that from iOS 16.4 a PWA can be installed from the Share menu in Safari, Chrome, Edge, Firefox and Orion, while on iOS 16.3 and earlier only Safari could do it. Many people do not know that button, so add a two-line hint to your site.

## PWA versus native app and ordinary site

| Criterion | Ordinary site | PWA | Native app |
|---|---|---|---|
| Opened by | link | link or icon | icon |
| Store review | no | no | yes |
| Offline use | usually no | partial, if built | good |
| Device features | limited | depends on browser | full |
| Code | one | one | often two |
| Updates | instant | instant | through the store |

For apps in general see [what a mobile app is](/en/blog/what-is-a-mobile-app/).

## A Tashkent business example (illustrative)

A bakery takes morning orders from the same customers every day, and writing them down by phone leads to mistakes. With a PWA a customer adds the icon once and sends the evening order in three taps. The menu opens even on slow internet, and the order goes out when the connection returns (that feature is coded and tested separately). Starting this way costs less than releasing a separate app.

## From Level Marketing's experience: the enquiry matters more than the install

Level Marketing is a marketing agency that has worked in Tashkent for three years; more than 30 brands trust us, and we follow lead-form results in our ad accounts. In furniture and interiors, for example, one lead has averaged $4.39, and in electronics stores $0.39. That is the price of an advertising enquiry, not of a sale.

The practical point for a PWA: do not ask a newcomer from an ad to install anything straight away. Let them see price and terms and leave an enquiry. Offer installation to people who come back, for instance after a second order. There will be fewer installs, but more useful ones.

To review the path from advert to enquiry together, [book a free audit](/en/request/).

## When a PWA is not enough

If you need Bluetooth devices, advanced camera processing, constant background work or heavy graphics, look at native development. If customers only look for apps in a store, putting a PWA there takes extra work.

## A brief for your developer (template)

> We want to turn our website into a PWA. Needed: a manifest (name, icon, colours), a service worker (menu and catalogue cached), a clear offline message, install instructions for iPhone, and notifications only after the user agrees. Show the result on Android and iPhone. Describe separately how the cache is refreshed.

The last line matters: with a badly set cache a customer may see an old price.

## Cost comparison (illustrative example)

| Item | PWA | Two native apps |
|---|---|---|
| Development | 15,000,000 so‘m | 45,000,000 so‘m |
| Monthly support | 1,000,000 so‘m | 3,000,000 so‘m |
| First year | 27,000,000 so‘m | 81,000,000 so‘m |

These are not market prices, only the method: for the PWA 15,000,000 + 12 × 1,000,000 = 27,000,000, and for two apps 45,000,000 + 12 × 3,000,000 = 81,000,000 so‘m.

## Strengths and limits

Strengths: one codebase and one team, sharing by link, updates without store approval, pages visible to search engines, little storage used. For a small business the biggest gain is not running a site and an app separately.

Limits: many people do not know the install button, browsers differ, a customer who searches a store will not find you, and offline mode needs its own work and testing. Plan a PWA as an improved website rather than a cheap native app and you will not be disappointed.

## Pre-launch check

- the site loads over HTTPS and certificate expiry is monitored;
- the manifest has a short name and a clear icon;
- opening without internet shows an understandable message;
- old prices or stock are not served from cache;
- the notification prompt does not appear the moment the page opens;
- installation is tested on real Android and iOS phones;
- analytics marks visits from the installed icon separately.

For the last point you can add a UTM tag to the start address in the manifest, so returning customers show up in reports.

## Questions and answers

### Can a PWA be downloaded from Google Play?

The main route is installing from the browser. Store listing is possible but needs separate packaging and must meet store rules.

### Does a PWA work fully offline?

Only the cached part and queued actions. Payments and live stock need a connection.

### Can an existing site become a PWA?

Often yes, by adding HTTPS, a manifest and a service worker. It should work well on phones first; see [how to test mobile friendliness](/en/blog/how-to-test-if-your-website-is-mobile-friendly/).

### Do notifications work on iPhone?

Recent iOS versions support them for web apps added to the home screen; older devices may not. Test on your own.

## Conclusion

A PWA is a fast start without app stores. With repeat orders or bookings it is worth a trial; if device features matter, choose a native app.

## More on this topic

- [What is a mobile app? Types, examples and when you need one](/en/blog/what-is-a-mobile-app/)
- [What are a domain and hosting? Costs and checklist](/en/blog/what-are-domain-and-hosting/)
- [What is an SSL certificate: types, validity and setup](/en/blog/what-is-an-ssl-certificate/)
