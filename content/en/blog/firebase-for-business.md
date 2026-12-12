---
title: Firebase explained: Spark vs Blaze pricing, push and analytics
description: What Firebase is, which products matter to a business owner, Spark and Blaze plans (December 2026), push, analytics and hosting examples, 8 questions for the developer.
date: 2026-12-13
slug: firebase-for-business
type: article
tags: firebase, google firebase, push notifications, app analytics, hosting
key: firebase-biznes-uchun
rubric: biznes
---

Firebase is Google's ready-made back end for apps and websites: user sign-in, a database, push notifications, analytics and hosting in one panel. A developer does not write a server from scratch, which saves time and money. For a business owner the main question is what is free, what is paid and who watches it.

## What Firebase is and who needs it

Firebase is Google's set of products for Android, iOS and web apps. The official site groups them into "Build" (Auth, Firestore, Hosting, Cloud Functions, Storage) and "Run" (Cloud Messaging, Crashlytics, Analytics, App Distribution, Remote Config). Everything works in one project and is billed together: [Firebase pricing](https://firebase.google.com/pricing).

What Firebase is not: it is not a website builder and not "we will make the app for you". It is a developer tool. If you have a Telegram bot or an ordinary website, you may not need Firebase. If you need a mobile app, strong push notifications and in-app analytics, Firebase is often one of the first options.

Use from Uzbekistan: the official pricing page does not list a separate list of countries or payment methods. The paid plan (Blaze) needs a payment card, so check in advance whether yours is accepted; the free plan (Spark) needs no card.

## Firebase products in plain language

| Product | What it does | What it gives a business |
|---|---|---|
| Authentication | Sign-in by phone, email, Google | Customer account, bonuses |
| Cloud Firestore | Cloud database | Orders, catalogue, bookings |
| Hosting | Hosting for static sites and web apps | Landing page, internal panel |
| Cloud Messaging (FCM) | Sending push notifications | Promotions, order status |
| Analytics | Events inside the app | Which button was tapped, where people left |
| Crashlytics | App crash reports | On which phone the app closes |
| App Distribution | Delivering test builds to testers | Checks before release |

A similar task is solved by [Supabase](/en/blog/supabase-for-business/) as an open-source back end. The choice depends on the developer's experience and the type of app.

## Firebase pricing: Spark and Blaze (as of December 2026)

The official pricing page has two plans: Spark (no payment method needed, free limits) and Blaze (pay as you go; $300 free credit if you are eligible; Spark's no-cost usage is included in Blaze). Terms change: re-read [firebase.google.com/pricing](https://firebase.google.com/pricing) before paying.

| Part | No-cost limit (per the page) |
|---|---|
| Cloud Messaging, Analytics, Crashlytics, App Distribution | No-cost |
| Authentication (email, Google, etc.) | No-cost up to 50,000 monthly active users |
| Authentication by phone (SMS) | Not available on Spark; on Blaze billed per SMS sent |
| Firestore (Standard) | 1 GiB, 50,000 reads/day, 20,000 writes, 20,000 deletes |
| Hosting | 10 GB storage, 360 MB traffic per day; more is paid |
| Cloud Functions, Cloud Storage | "Not applicable" in the Spark column, no-cost limits listed for Blaze |

Two points matter most: sign-in by phone number (SMS code) requires the paid plan and payment for every SMS, and 360 MB of hosting traffic a day can run out fast even for a small landing page (see the calculation below). SMS price depends on the country; see the exact rate in the "current rates" section on the official page.

## 3 business tasks on Firebase

### 1. Push notifications for a shop app

Cloud Messaging is free. The developer connects FCM to the app, and you write a message in the Messaging section of the Firebase console, or your system (CRM, website) sends it automatically. Push types: order accepted, courier on the way, "you forgot your cart", a promotion. Rule: do not send one user more than 2–3 a week, or the app gets deleted.

### 2. App analytics

Firebase Analytics collects events inside the app: sign-up, add to cart, order. Ask the developer for 5 events: `sign_up`, `view_item`, `add_to_cart`, `begin_checkout`, `purchase`. Then you see a funnel: "100 people installed the app, 12 ordered". For the website side see [Google Analytics 4](/en/blog/google-analytics-4-basics/).

### 3. A landing page or internal panel on Hosting

Hosting places static sites and single-page apps on a global CDN with one command (official documentation). For the developer the sequence is: `npm install -g firebase-tools`, `firebase login`, `firebase init hosting`, `firebase deploy`. A custom domain and SSL are listed for Spark too. Basics: [domain and hosting](/en/blog/what-are-domain-and-hosting/).

## Firebase console, login and other questions

The Firebase console is the control panel you enter with a Google Account (the "Go to console" button on firebase.google.com). The project owner should be your Google Account, and the developer is invited with a role: otherwise the app stays in their account. Turn on two-step verification in the owner's account: [the Google Authenticator article](/en/blog/google-authenticator-for-business/).

**Firebase App Distribution** is a tool for delivering unreleased Android and iOS builds to trusted testers; the official pricing page lists it as no-cost. Before uploading a shop app to Google Play you can hand it to testers this way: [the Google Play Console article](/en/blog/google-play-console-for-business/).

**Firebase Studio.** The official page says Firebase Studio is sunsetting on 22 March 2027, and since 22 June 2026 creating new workspaces and signing up are disabled; existing ones can be migrated to Google AI Studio or Google Antigravity. Apps already deployed to Firebase keep running, and core products (Firestore, Authentication and others) are not affected. So do not start a new project in Firebase Studio: [source](https://firebase.google.com/docs/studio).

**Firebase MCP** is mentioned in the documentation under "AI tools, skills, & MCP": a way to connect AI assistants (for example coding agents) to Firebase. A business rule: such a connection enters your project with developer rights, so use it only with a trusted developer and on a test project, not the live one.

## Surprise bills: budgets and alerts

According to the official "Avoid surprise bills" page: when you upgrade to Blaze the system prompts you to set up an "alerts-only" budget; it only sends emails and **does not stop** services. "Spend cap" budgets, which do stop a service, exist only for Firebase AI Logic, App Hosting, Cloud Functions and Extensions: at 100% of the budget the service is paused for the rest of the month.

Typical causes listed are a database query with no limit (millions of results) and endless loops of Cloud Functions calling each other. Testing locally in the Emulator Suite is recommended: [source](https://firebase.google.com/docs/projects/billing/avoid-surprise-bills).

8 questions for the developer:

1. Whose Google Account holds the project?
2. Do we stay on Spark or need Blaze, and why?
3. If sign-in is by phone (SMS), how much will SMS cost per month?
4. To which email is the budget alert set, and at which threshold?
5. Do Firestore queries have limits?
6. Are Security Rules written and tested?
7. Are the test and live projects separate?
8. How do we get a backup and the code: what happens if the developer leaves?

## An illustrative calculation: when the free limit ends

Illustrative example: a small shop app and one landing page.

| Part | Calculation | Result |
|---|---|---|
| Firestore reads | 1,500 users a day × 30 reads = 45,000 | within the free 50,000 |
| Firestore reads (growth) | 2,500 users × 30 = 75,000 | 25,000 reads above the limit |
| Hosting traffic | Page 2 MB; 360 MB ÷ 2 MB | about 180 visits a day |
| Phone sign-in | 1,000 new sign-ups × 1 SMS | 1,000 paid SMS |

You can see the free plan is enough for a prototype and a small app, but when ads bring traffic the limits run out fast. After 180 visits a day on Hosting you start paying (the official page lists $0.15/GB for traffic on Blaze). Prices change, so recheck with the developer against the current page.

## From Level Marketing's experience: connect ad numbers with app events

We are a marketing agency in Tashkent: 3 years of work, 25+ specialists and 30+ brands, and more than $600,000 of Meta ad budgets managed. For Firebase to be useful to a business it has to be read alongside ad numbers.

Across our ad accounts the average lead cost (lead-form ads) is $0.39 for electronics and tools stores, $1.59 in education and $4.39 in furniture and interior. These are ad numbers, not sales. When the lead cost and the `purchase` event in the app are viewed together, the picture is clear: ads brought inexpensive leads but there is no order in the app, which means the problem is in the app or at the sales stage.

Practical rules:

- Ask the developer to name the events and write the names in a document: otherwise it is unclear what a report counts.
- Ad optimisation (step 5 of our process) relies on confirmed numbers. If an event is counted wrongly, the optimisation will be wrong too.
- Before pushing someone who signed up in the app but did not order, consider a personal contact: we have a rule of replying to a lead within 30 minutes, because fast contact is often stronger than an automatic message.
- Besides app analytics, keep the history of communication with the customer: we have our own CRM, and its AI assistant reminds the team about leads with no call.

An example of a result with organic video: [iTOPS case: 6 million organic views in 3 months](/en/blog/case-itops/). We will review your ads and app analytics together: [request a free audit](/en/request/).

## Questions and answers

### Is Firebase free?

The Spark plan needs no payment method and has no-cost limits in many products. On Blaze you pay for usage, and Spark's no-cost limits are kept. Exact limits are on the official page.

### Is Firebase Studio still working?

According to the official documentation, Firebase Studio is sunsetting on 22 March 2027, and creating new workspaces has been disabled since 22 June 2026. Use another tool for a new project.

### Can I host a website on Firebase Hosting?

Yes, for static and single-page sites; a custom domain and SSL are listed. Keep in mind the free limit of 360 MB of traffic per day.

### What is the difference between Firebase Analytics and Google Analytics?

Firebase Analytics collects events inside the app, while GA4 shows the website and app together. Agree the connection method with the developer.

## Conclusion

Firebase is a ready back end for an app: push, analytics and hosting start with free limits, but phone sign-in and a large number of queries can become paid. Be the project owner yourself, set a budget alert and ask the developer the 8 questions above. If you want to combine the ad report and the app report, ask for Level Marketing's free audit.

## More on this topic

- [Supabase explained: pricing, security and how Lovable uses it](/en/blog/supabase-for-business/)
- [Google Analytics 4 basics: setup for a small business website](/en/blog/google-analytics-4-basics/)
- [What is FlutterFlow: app cost, AI and when Telegram is enough](/en/blog/flutterflow-for-business/)
