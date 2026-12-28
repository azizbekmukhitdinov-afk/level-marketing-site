---
title: OneSignal for business: push, free plan and shop flows
description: What OneSignal is, its free plan limits, how web push works (including iPhone) and three flows for an online shop: abandoned cart, back in stock, promo.
date: 2026-12-13
slug: onesignal-for-business
type: article
tags: OneSignal, push notifications, online shop, email, customer retention
key: onesignal-biznes-uchun
rubric: sotuv
---

OneSignal is a service for sending push notifications (in the browser and in a mobile app), emails, SMS and in-app messages. For an online shop its main use is to remind a person, with their permission, after they leave the site: items in the cart, a product back in stock, a promo. There is a free plan, but how the service works and how payment works from Uzbekistan must be checked separately.

## What OneSignal is and who it suits

OneSignal (onesignal.com) is a messaging platform. A developer adds the service's code (SDK) to the site or app, the customer gives permission, and you send messages from the dashboard or set up an automatic chain (a "journey"). The official documentation lists SDKs for mobile platforms (Flutter among them) and there is an API: for people searching "onesignal api", it is meant for the developer, not the business owner.

It suits:

- online shops with a few thousand site visits and repeat purchases;
- companies with a mobile app;
- anyone who needs one more way to bring customers back besides Instagram and Telegram.

The general shop picture is in [Online store marketing: sales from Instagram, Telegram and ads](/en/blog/marketing-an-online-store/).

## OneSignal pricing and the free plan, December 2026

The official pricing page (onesignal.com/pricing) shows:

| Plan | Price | Main limits |
|---|---|---|
| Free | $0/month | Email: 10,000 sends a month; mobile push and in-app: unlimited for organisations up to 1,000 monthly active users (MAU); web push: up to 10,000 subscribers per send; 3 active journeys, 6 segments, 30 days of reporting |
| Growth | from $19/month | 5 journeys, 10 segments, 90 days of reporting; email: 20,000 free, then $1.50 per 1,000; mobile push: $0.012 per MAU; web push: $0.004 per subscriber |
| Professional | Custom | Annual contract, 20 journeys, 1 year of reporting |
| Enterprise | Custom | Unlimited journeys, SLA |

For SMS the official page lists neither a free allowance nor a rate: it goes through sales. What happens when you exceed the free limits is not described on the page either; ask the help centre before you register. There is no official promise that payment by a card from Uzbekistan will work, so check the payment method in advance.

## How web push works

Web push is a notification delivered through the browser. According to the official documentation:

1. The site must run on HTTPS and be able to host OneSignal's service worker.
2. The person sees the browser's system prompt "Allow notifications?". OneSignal recommends showing your own pre-prompt first that explains the value, and opening the system prompt only after the person agrees.
3. Ask for permission after some engagement with the site, not on the first page load.
4. Chrome, Firefox, Edge and Safari (macOS, and iOS from 16.4) are supported; people cannot subscribe in incognito mode.
5. On iPhone web push works only if the site has been added to the Home Screen and has a manifest.json.

The last point matters: many iPhone owners do not add sites to the Home Screen, so iOS subscribers are usually far fewer than Android ones. Put that into your calculations.

## AI features

On the pricing page the free plan lists "OneSignal AI & MCP", and the comparison table has "OneSignal AI Agent" and "OneSignal MCP", but which paid plans include what is not visible on the page. Check in the documentation what exactly they do. For writing the notification texts, ChatGPT, Claude or Gemini is enough: give them the product description, not customer data.

## Three flows for an online shop

**1. Abandoned cart.** The customer put an item in the cart and left. The developer must send "added to cart" and "order placed" events from the site; the chain: first reminder after 1 hour, second after 24 hours (start not with a discount but with the product photo and "it is still waiting for you"). Once the order is placed, the chain stops.

Sample text: "2 items are left in your cart. Delivery in Tashkent is free. Finish the order →".

**2. Back in stock.** On the page of an out-of-stock product the customer taps "Notify me", and when the product returns a push goes out. This is the least intrusive message: the person asked for it.

**3. Promo.** Only when the discount is real and only to the right segment, for example people who viewed that category. The same promo to everyone is the fastest way to unsubscribes.

For the principles of winning customers back: [Retargeting: how to bring back people who didn't buy](/en/blog/how-retargeting-works/). Push is the same idea without ads: straight to someone who gave permission.

## Frequency rules so people do not unsubscribe

- No more than 2–3 messages a week (promo aside); the automatic cart message does not count.
- Do not send at night: the customer's local time 9:00–21:00.
- One action and one link per message.
- Show the permission prompt not on the first visit but on the second page or after a product view.
- Move people who have not reacted for 30 days into a "cold" segment and write less.

The same logic applies to messenger broadcasts: [Telegram bot broadcasts: 7 rules so customers don't block you](/en/blog/telegram-bot-broadcast-rules/).

## A push funnel in numbers (illustrative example)

Illustrative example: 20,000 visitors a month, average order 350,000 soums.

| Step | Value | Calculation |
|---|---|---|
| Visitors | 20,000 | — |
| Gave permission | 500 | 2.5% |
| Pushes sent (4 per subscriber a month) | 2,000 | 500 × 4 |
| Clicked | 80 | 4% |
| Orders | 8 | 10% of clickers |
| Revenue | 2,800,000 soums | 8 × 350,000 |
| Unsubscribed | 50 | 10% |

The numbers are not real; they show the formula. Measure your own permission rate, clicks and orders for 4 weeks and put them into the table. On the free plan the service cost can be zero, but developer time is part of the price.

## From Level Marketing's experience: push and ads in one funnel

We are a marketing agency in Tashkent: 3 years in the market, our founder has 6 years in marketing, 25+ specialists, 30+ brands and more than 200 projects. The practical rule: the more channels you run, the more important source tracking is. Give every channel its own UTM tag and tie orders to it: [UTM tags: how to know where every customer came from](/en/blog/utm-tags/).

Across our ad accounts: for electronics and tool stores the average lead cost is about $0.39, and with installments offered $0.16–0.47; in furniture a message to Direct costs about $1.2. A Tashkent-only audience is often pricier than the whole country (tools store: $0.68 versus $0.45). For push the lesson is: split subscribers by city, and do not send Tashkent delivery news to people in the regions.

Push does not replace ads; they work together: ads bring a new person, push brings back the one who left. A person who gave permission is the result of ad money, so do not lose them by asking at a bad moment. An example of growing an electronics store through organic video: [iTOPS case: 6 million organic views in 3 months](/en/blog/case-itops/).

Replying to a lead within 30 minutes is our rule; apply it to requests that arrive after a push too. If you need a free audit of your shop, [leave a request](/en/request/).

## Personal-data cautions

- For push, a subscriber identifier (token) is stored; OneSignal's servers may be abroad. Check the rules for storing and transferring personal data in Uzbekistan on lex.uz or with a lawyer.
- Do not write a customer's phone, name or payment data into tags and properties: category and status are enough for segments.
- Make unsubscribing easy and state consent on the site.
- If you send SMS, note that the rules for advertising SMS changed in 2026: [SMS advertising rules in Uzbekistan 2026: after 1 November](/en/blog/sms-advertising-rules-uzbekistan/).

## OneSignal and alternatives

For push inside a mobile app Google's platform is also an option: [Firebase explained: Spark vs Blaze pricing, push and analytics](/en/blog/firebase-for-business/). For email there are specialised services: [SendPulse: free plan, chatbots and pricing for business (2026)](/en/blog/sendpulse-for-business/). When choosing ask three questions: in which channel has the customer already given you permission, how long will the developer need to connect it, at what audience size does the price start to rise.

## Questions and answers

### Is OneSignal free?

There is a free plan, with the limits in the table above. Current terms are on onesignal.com/pricing.

### Does web push work on iPhone?

Yes, from iOS 16.4, but only if the site has been added to the Home Screen and has a manifest file.

### Does OneSignal replace Telegram?

No, they are different channels. In Telegram the person came into your bot themselves; push goes to people who allowed it on the site.

### Does OneSignal work in Uzbekistan?

The official sources do not list a restriction for Uzbekistan, but check the sign-up and payment terms yourself.

## Conclusion

OneSignal is a low-cost way to bring customers back, provided the site runs on HTTPS, the developer sends the events and you keep frequency under control. Start with one flow (the cart) and measure for 4 weeks. Your funnel can be reviewed together in Level Marketing's free audit.

## More on this topic

- [Online store marketing: sales from Instagram, Telegram and ads](/en/blog/marketing-an-online-store/)
- [Retargeting: how to bring back people who didn't buy](/en/blog/how-retargeting-works/)
- [Email marketing: who needs it in Uzbekistan and how to start](/en/blog/email-marketing-basics/)
