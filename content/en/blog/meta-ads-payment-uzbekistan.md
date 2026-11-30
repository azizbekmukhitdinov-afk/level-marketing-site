---
title: Paying for Meta ads from Uzbekistan: cards, currency, failures
description: How to pay for Meta ads from Uzbekistan: choosing a card, account currency, the payment threshold, declined payments and a step-by-step fix when your ads stop.
date: 2026-12-01
slug: meta-ads-payment-uzbekistan
type: article
tags: paid social, meta ads, ad payments, ad account
key: meta-reklama-tolovi
rubric: target
---

The campaign is ready, the creatives are approved, but the ads are not running, and the reason is payment. For business owners in Uzbekistan, paying for Meta ads is often the most unexpected obstacle: the card is declined, the bank blocks a foreign payment, the account goes into debt and delivery stops. This article explains how Meta charges you, which card works and what to do when a payment fails.

## How Meta charges you

A Meta ad account has two payment logics, and it matters which one you have.

**Automatic payments.** Ads run first, and you pay afterwards. According to [Meta's help article on automatic payment settings](https://www.facebook.com/business/help/2210505862314642), you are charged when your spend reaches a set amount, the payment threshold, and any remaining amount is charged on your monthly bill date, whichever comes first.

**Prepaid funds.** You top up a balance first, and Meta deducts ad costs from it. This option is not available in every country or account, so check which options appear in the Billing section.

Most ad accounts in Uzbekistan run on automatic payments, so the advice below mostly applies to them.

## How the payment threshold works

A new account starts with a low payment threshold, which rises gradually after each successful charge. This surprises business owners: during the first weeks the bank sends several SMS messages a day about small charges.

This is not a warning sign but a trust-building process. It does bring two practical problems:

- **The bank may limit the number of daily transactions or foreign payments.** Four or five small charges a day look suspicious to a bank's fraud system, and the card gets blocked.
- **Once the threshold grows, each charge becomes large.** If the card does not have enough money, the payment fails and ads stop.

In the Billing section you can lower the maximum payment threshold yourself. A lower threshold means more but smaller charges; a higher one means fewer but larger ones. Which suits you depends on your card limits and cash flow.

## Which card works from Uzbekistan

Meta accepts cards from international payment networks. When you add a payment method, look at the list the account shows you: those are the options available for your country and currency.

Practical rules:

| Requirement | What to check |
|---|---|
| Card type | A card on an international network (Visa or Mastercard). Cards on local-only payment systems usually do not work with foreign services |
| Online payments | Internet and foreign payments are enabled in the bank app |
| 3-D Secure | SMS code or in-app confirmation works |
| Limits | Daily and monthly foreign transaction limits exceed the monthly budget |
| Currency | If the card and account currencies match, conversion costs are lower |
| Owner | The card belongs to the business or a trusted employee and can be topped up quickly |

Your bank may have separate settings, fees and limits for foreign online payments, so ask before you link the card.

## Account currency: choose it once

When you open an ad account you choose its currency and time zone. Changing them later is in practice the same as opening a new account: history, settings and statistics do not carry over automatically. So think it through at the start.

Many advertisers in Uzbekistan set the account currency to US dollars: a dollar card avoids conversion, and reports are easy to compare with international benchmarks. If your card is in soums, the bank converts each charge at its own rate and fee. Set the time zone to Tashkent, otherwise daily budgets and schedules run on a different clock.

For planning a budget in soums, see our article on [paid ads cost in Uzbekistan](/en/blog/paid-ads-cost-in-uzbekistan/).

## A worked example

Illustrative example. A training centre in Tashkent plans an ad budget of $1,500 a month. Its card is in soums and the ad account is in dollars.

| Metric | Value |
|---|---|
| Monthly ad budget | $1,500 |
| Illustrative exchange rate | $1 = 12,700 soums |
| Budget in soums | 19,050,000 soums |
| Illustrative bank conversion fee (1.5%) | 285,750 soums |
| Total needed on the card | about 19,340,000 soums |
| Daily spend | $50 |
| Charges at a $150 threshold | about 10 a month |

In the first month the threshold is lower, so there are more charges. The centre topped up the card twice a week rather than with the full amount, and two payments failed, each time pausing ads for half a day. The fix was simple: the card now always holds at least a week's budget plus a buffer of about 5,000,000 soums. After that the payment errors stopped.

## When a payment fails: causes and fixes

When a payment fails, Meta stops your ads and the account shows an outstanding balance. No new delivery starts until the balance is paid. Meta's API documentation lists this as a separate account status ([UNSETTLED](https://developers.facebook.com/docs/marketing-api/reference/ad-account/)).

| Cause | Sign | What to do |
|---|---|---|
| No funds on the card | Decline SMS from the bank | Top up and pay the balance manually |
| Foreign payments disabled | Decline despite enough funds | Enable foreign online payments in the bank app |
| Bank blocked it as suspicious | Decline after a series of small charges | Call the bank and confirm the Meta charges |
| Limit reached | Declines towards month end | Raise the limit or lower the payment threshold |
| Card expired | Decline after the card was reissued | Enter the new card details |
| 3-D Secure failed | Error in the confirmation window | Check the phone number and app settings |

The fix, in order:

1. In Billing, check the outstanding amount and the decline reason.
2. Find and fix the cause on the bank side (funds, limit, setting).
3. Pay the balance manually (the "Pay now" button or similar).
4. Check that ads resumed: status is Active and delivery has started.
5. Add a backup payment method so it does not happen again.

Retrying the same card over and over, switching cards several times a day and linking several cards that belong to other people all look suspicious to Meta's security systems. This can lead to account restrictions; we covered that in our article on [a blocked ad account](/en/blog/ad-account-blocked/). If payment is fine but the budget still is not spending, the cause lies elsewhere: check the [6 reasons your budget isn't delivered](/en/blog/ad-budget-not-spending/).

## Whose card, whose account

The most common mistake is running ads through the media buyer's personal account and card. When the work ends, the history, audiences and pixel data leave with them.

The right setup: the ad account sits in your [Meta business portfolio](/en/blog/meta-business-portfolio-setup/), the payment method is a card owned by the business, and the agency gets access as a partner. How to grant access safely is in our article on [giving an agency access](/en/blog/give-agency-access-meta-ad-account/). This way the account and its history stay with the business even if the contractor changes.

## Account limits tied to payment

Payments and limits are connected. A new account gets a daily spending limit from Meta, which grows with a history of successful payments. Declined payments slow that growth down. The types of limits and how to raise them are covered in our article on [Meta ad account spending limits](/en/blog/meta-ad-account-spending-limit/).

## Pre-launch checklist

- The card is on an international network, with foreign online payments enabled.
- The card holds at least a week's budget plus a buffer.
- The bank's daily and monthly limits exceed the monthly budget.
- Account currency and time zone are set correctly.
- A backup payment method is added.
- The account is in the business portfolio and the card belongs to the business.
- Someone is responsible for checking Billing once a week.

## Questions and answers

### Why is my card charged small amounts several times a day?

That is the low payment threshold of a new account. With successful payments the threshold rises and there are fewer charges. Warn your bank, or it may block these charges as suspicious.

### Can I switch the account currency to soums or dollars?

Changing the currency in practice means a new ad account, and the old history and settings do not move over. Choosing correctly at the start is cheaper.

### Will my account be blocked if a payment fails?

A single declined payment usually just stops the ads. If you pay the balance quickly, delivery resumes. Repeated declines and frequent card changes, however, raise the risk of restrictions.

### Can the agency pay with its own card?

It can, but then both the account and the spend history stay with the agency. For long-term work it is safer for the account and the card to belong to the business owner.

## Conclusion

Paying for Meta ads is not complicated, but three things need planning in advance: the right card and bank settings, the account currency and a buffer on the card. Then your ads will not stop over payments and your account limit will grow faster. If payment or limit problems keep recurring in your account, request a free audit from Level Marketing and we will review the settings and give you a concrete fix plan.

## More on this topic

- [Meta ad account spending limits: account, daily and campaign](/en/blog/meta-ad-account-spending-limit/)
- [Ad account blocked: what to do and how to prevent it](/en/blog/ad-account-blocked/)
- [Before you increase your ad budget: the "multiplying zero" trap and 7 checks](/en/blog/before-increasing-ad-budget/)
