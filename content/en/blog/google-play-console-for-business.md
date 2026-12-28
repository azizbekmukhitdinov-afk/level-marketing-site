---
title: Google Play Console explained: account, $25 fee, 12-tester test
description: What Google Play Console is, how to open a developer account in Uzbekistan, personal vs organization accounts, the 12-tester 14-day test and a shop app release checklist.
date: 2026-12-13
slug: google-play-console-for-business
type: article
tags: google play console, developer account, android app, app release, google play
key: google-play-console-biznes-uchun
rubric: biznes
---

Google Play Console is Google's web panel for people who publish apps: you upload an Android app to Google Play, fill in the store page, release updates and reply to reviews there. Opening an account costs a one-time $25. A developer writes the app, but the account owner should be the business itself.

## What Google Play Console is and who needs it

Google Play Console (the developer console) is the ownership centre of an app: versions, test groups, the store page, statistics, payments and reviews. If you have a Telegram bot, a website or a Telegram Mini App, you do not need it. You need it only when you want to release an Android app on Google Play.

The most common mistake is a developer opening the account in their own name. The app and its history are tied to the account; if the developer leaves, getting the app back is hard. The official help describes an account transfer as a separate process, so open the account in the company's name from day one and invite the developer as a member.

To decide whether you need an app at all, read [AI to build a mobile app](/en/blog/ai-mobile-app-builder/), [Telegram Mini Apps for business](/en/blog/telegram-mini-apps-for-business/) and [how much a Telegram bot costs](/en/blog/telegram-bot-cost/).

## Google Play Console developer account: how to sign up

According to the official help ([create a Play Console account](https://support.google.com/googleplay/android-developer/answer/6112435)) the steps are:

1. Open the Play Console sign-up page with your Google Account. You must be at least 18.
2. Accept the Developer Distribution Agreement.
3. Pay the one-time US$25 registration fee.
4. Choose the account type: personal or organization.
5. Complete identity verification.
6. For a personal account, meet the testing requirements (below).

On payment the official page says: Mastercard, Visa and American Express are accepted, Discover only in the US, Visa Electron only outside the US; **prepaid cards are not accepted**, and card acceptance varies by location. The page does not say which Uzbekistan-issued cards pass, so check on the payment screen. It also says that to process the request Google may require a government ID and a credit card issued in your legal name, and if the information is invalid the fee is not refunded.

### Can you open Google Play Console in Uzbekistan

In the official table "Supported locations for developer and merchant registration", Uzbekistan is marked for developer registration (✔) and for merchant registration (✔), with USD as the default currency. Source: [supported locations](https://support.google.com/googleplay/android-developer/answer/9306917). The table can change, so check it again before opening an account. A merchant profile is needed for paid apps and in-app purchases; a free app does not require it.

## Personal vs organization account: the difference

| Criterion | Personal | Organization |
|---|---|---|
| Who it is for | Solo developer, trial project | Company, team |
| Testing requirement | Yes: closed test | The official text describes it for personal accounts |
| Extra documents | Personal details | D-U-N-S number, details consistent with the Dun & Bradstreet profile |
| Mandatory cases | — | Finance, health (medical), VPN, government apps |

Under the official policy these must register as an organization: financial products (banking, loans, stock trading, crypto), health apps, apps using VpnService and government apps. Source: [Play Console requirements](https://support.google.com/googleplay/android-developer/answer/10788890). Getting a D-U-N-S number and maintaining the profile takes time, so plan an organization account at the start of the project.

For an ordinary shop or service app a personal account appears sufficient, but check which type fits you on the page above: leaving a company's app on an individual causes trouble later.

## 12 testers and 14 days: the closed-test requirement

According to the official help, personal accounts created after 13 November 2023 must run a closed test before release: at least 12 testers opted in continuously for at least 14 days. After that you apply for production access on the Play Console dashboard and answer questions about the app, the testing and readiness. Until the requirement is met, the "Production" section stays disabled. Source: [testing requirements](https://support.google.com/googleplay/android-developer/answer/14151465).

Personal account owners must also verify access to an Android device through the Play Console mobile app (the help calls this "device verification").

Practical conclusion: collect the testers in advance. If 12 people are not ready on the day the app is uploaded, the 14-day count does not start.

## The store listing: what to fill in

Official limits: app name up to 30 characters, short description up to 80, full description up to 4,000; 2 to 8 phone screenshots; the icon is 512×512 px, 32-bit PNG, up to 1024 KB. Source: [store listing](https://support.google.com/googleplay/android-developer/answer/9859152). Repeating keywords and words like "Best", "#1" or "Sale" can lead to rejection under the policy.

Before submitting you also need a privacy policy, the Data safety section and an active demo account for Google's reviewers. The policy also mentions registering app package names (Android developer verification): requirements change, so check the current state on the official page.

Reviews: Play Console shows user reviews and you can reply as the developer. Answering an unhappy customer politely within a day is a sound habit.

## Do you need an app, or can you manage without Play Console

Before spending money and time on Play Console, define the task. The table below helps you decide.

| Task | Sufficient tool | Is Play Console needed |
|---|---|---|
| Show a catalogue and take orders | Website or Telegram Mini App | No |
| Constant contact with the customer, push messages | Telegram bot or Android app | Only if it is an app |
| Internal spreadsheet for staff | App built from a spreadsheet (access by link) | Usually no |
| Loyalty programme, bonus card | App or Telegram bot | Only if it is an app |

Rule: if customers do not yet order even through Telegram, an app will not solve the problem. First prove demand with a website or bot, then move to an app.

## What is in the Play Console panel

The panel has several main places, and the owner works with each of them:

- **Dashboard**: app status, the test and the production application.
- **Test and release → Production**: release to everyone; locked on a personal account until the requirements are met.
- **Grow users → Store presence → Store listing**: name, description, screenshots.
- **Users and permissions**: team members and roles.

The developer works in the technical part (Test and release), and you should watch the store page, the privacy policy and the roles: that is where mistakes most often delay a release.

## Shop app release checklist (illustrative example)

Illustrative example: a small online-shop app, the account in the company's name, the developer ready.

| Step | Who | Time (illustrative) |
|---|---|---|
| Account, $25 fee, identity check | Owner | 1–3 days |
| Privacy policy page on the website | Owner + developer | 1 day |
| List of 12+ testers (customers, staff) | Marketing | 2–3 days |
| Upload to closed test, invitations | Developer | 1 day |
| Test period (continuous) | — | 14 days |
| Production application, Data safety, screenshots, description | Owner + developer | 2–3 days |
| Google review | Google | the official page gives no exact time |

The shortest path is about 3 weeks plus Google's review. The cost: the account $25 ≈ 312,500 soums (illustrative rate 12,500 soums = $1). The app itself is developer work: even if it is built in [FlutterFlow](/en/blog/flutterflow-for-business/) or [Glide Apps](/en/blog/glide-apps-for-business/), the release process is the same.

## From Level Marketing's experience: where to find testers and leads before the app

We are a marketing agency in Tashkent, 3 years old, with more than 200 projects and over $700,000 of Meta ad budgets managed. For a business, the app decision is a marketing question: where will the installs come from.

Across our ad accounts the average lead cost (lead-form ads) for electronics and tools stores is $0.39, and when instalments are offered, $0.16–0.47. This is an ad number, not sales. Illustrative math: to sign up 30 people for a test, counting each as one lead, takes about $12 of advertising. Gathering 12 testers is an organisational task, not a big budget.

Practical rules:

- Collect testers from your existing customer base (Telegram channel, Instagram, CRM): they already know you and will stay in the app for 14 days.
- Reply to a person who left a form for the test within 30 minutes: that is our rule for replying to a lead, because a cooled-off person forgets the test.
- Before the app is out, start a sales flow through Telegram or the website: customers will not wait until the app is ready.

- If you run ads for app installs, let the link lead to the Google Play page and put a form next to it: a person who is interested but has not installed will not be lost.

An example of our work in electronics: [iComfort case: Instagram and paid ads for an electronics store](/en/blog/case-icomfort/).

Whether you need an app or Telegram is enough, we will work it out together: [request a free audit](/en/request/).

## Google Play Console login and access management

A Google Account is enough to sign in: you enter Play Console under it. Team members are added in "Users and permissions" by invitation, each with a role (for example statistics only, or release management). Do not give the password to a developer: invite them as a member. Two-step verification should be on in the owner's Google Account: [the Google Authenticator article](/en/blog/google-authenticator-for-business/).

## Questions and answers

### Is Google Play Console free?

No: according to the official help the registration fee is $25, one time. It is not a monthly payment.

### Can I open a Google Play developer account from Uzbekistan?

In the official table of locations Uzbekistan is marked for developer and merchant registration. Whether your payment card is accepted depends on location, so check at payment.

### Why is the Production button locked?

If the account is personal and was created after 13 November 2023, you first need a closed test with 12 testers for 14 days.

### Can I open the account in the developer's name?

You can, but it is not recommended: the app and payments are tied to the account. Open it for the company and add the developer as a member.

## Conclusion

Google Play Console is required to publish an app: a one-time $25, the right account type and, for a personal account, a 14-day test with 12 people. Open the account in the company's name, collect testers in advance and prepare the privacy policy. If you want to test an app idea, in Level Marketing's free audit we assess the channels together.

## More on this topic

- [AI to build a mobile app: mock-ups, no-code and real limits](/en/blog/ai-mobile-app-builder/)
- [What is FlutterFlow: app cost, AI and when Telegram is enough](/en/blog/flutterflow-for-business/)
- [Glide Apps for business: spreadsheet to app, price (2026)](/en/blog/glide-apps-for-business/)
