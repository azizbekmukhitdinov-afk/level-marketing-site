---
title: What is Multicard and how to use it: payment gateway
description: What is Multicard and how to use it: gateway features, payment links, card binding, the sandbox, a launch checklist and fee comparison.
date: 2026-12-26
slug: what-is-multicard-and-how-to-use-it
type: article
tags: Multicard, payment gateway, integration, API
key: multicard-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Multicard is a payment gateway for collecting money online on a website, app or CRM. One integration lets customers pay by card or from a payment app while your system receives the result automatically. It works through an API, so you need a developer.

## Who needs Multicard

It suits online shops, service apps and subscription projects that want several payment methods in one place. If all you need is a counter QR, this is unnecessary work: a direct merchant account such as [Payme Business](/en/blog/what-is-payme-business-and-how-to-use-it/) or [Click Business](/en/blog/what-is-click-business-and-how-to-use-it/) starts faster.

## Multicard features

According to the [official documentation](https://docs.multicard.uz/) (as of December 2026):

| Feature | What it does | Example |
|---|---|---|
| Payment page (invoice) | creates a link and redirects the buyer | order payment |
| Card binding | stores Uzcard and Humo cards | repeat service |
| Holding | blocks a sum and charges later | rental deposit |
| Split payment | divides money between receivers | marketplace |
| Payout to card | sends from the deposit to a card | courier or seller pay |
| Refund | full or partial | returned goods |

On the page the buyer enters a card or pays from Payme, Click, Uzum Bank, Anorbank, Oson, Alif, Xazna, Beepul or Trastpay. A separate quick method charges by a QR from the payer’s app.

## How a payment flows

1. Your server gets a token and creates an invoice.
2. The answer contains a link to the payment page (checkout_url).
3. The buyer pays there.
4. Multicard sends a callback to your server.
5. The order is marked paid; if unsure, you query its status.

Webhooks on each status change can also be configured. Never keep API keys in the browser or a public repository.

## From Level Marketing's experience: from lead to payment

Level Marketing is a marketing agency in Tashkent, working for 3 years with more than 30 brands. Our process has 6 steps: brief, strategy, content, launch, optimisation and report. Payment integration is what lets you measure point B: how many payments each campaign produced.

We advise storing the lead source next to the order number, so the channel and the payment sit in one CRM row. Our own CRM has an AI assistant that checks sales call quality and reminds the team about leads with no call; a similar reminder for unpaid invoices is useful too. To review marketing and the payment path together, [book a free audit](/en/request/). In the first month track the share of unpaid invoices: if it is high, the cause is often the payment page or a missing reminder rather than the ads.

## Sandbox and launch

The documentation names two addresses: `dev-mesh.multicard.uz` for testing and `mesh.multicard.uz` for production, and supplies a test card and SMS code. First check success, decline, refund and a repeated callback.

A pre-launch checklist:

- Do you have a contract and store details?
- Is the callback reachable over HTTPS?
- Is one payment never counted twice?
- How is the fiscal receipt link passed?
- Will you collect card data on your own page? The documentation says adding a card through the API is open to partners with PCI DSS certification.

## Fees and cost

The public documentation shows no commission rate, so request it in a commercial offer. Compare offers in a table (illustrative rates):

| Option | Rate | Cost on 40,000,000 soum |
|---|---|---|
| Offer A | 1.2% | 480,000 soum |
| Offer B | 2.0% | 800,000 soum |

Beyond the rate, record setup charges, developer hours and support times, since a low percentage can come with an expensive integration.

## A developer brief you can copy

> **Goal:** online payment for website orders.
> **Methods:** card and payment apps through the payment page.
> **Statuses:** created, paid, declined, refunded.
> **Callback:** HTTPS address; a repeated request counts once.
> **Refunds:** who, within what time, partial or full.
> **Report:** daily list of payments for the accountant.
> **Security:** keys stay on the server, card numbers are not stored.
> **Acceptance:** four scenarios passed in the sandbox.

A clear brief gives a clear price and deadline, because developers quote against the same list.

## When another route is better

With one or two orders a day, a linked invoice is enough. For an offline shop a QR is cheaper and faster. If you are building a marketplace with several sellers, split payments and payouts matter, and that is where a gateway earns its place. A subscription needs card binding: state plainly what the customer agrees to and how to cancel.

## What to monitor after launch

Once a week check three numbers: invoices created, the share paid and refunds. If unpaid ones grow, open the page on your own phone; it should work on a weak connection too. Schedule a status re-check for missing callbacks. Once a month reconcile the gateway report with the bank statement together with your accountant.

Agree in advance who handles disputed payments and within what time, and write that into the procedure that sales staff read, together with a contact for the developer.

## Questions and answers

### Is Multicard a bank card?

No. It is a payment gateway, an API for taking money from cards and apps.

### Can I connect without a developer?

The documentation is written for API users. Without one, start with a ready merchant account.

### Are refunds possible?

Yes, there are cancellation and partial refund methods.

### Are international cards accepted?

The public documentation mentions Uzcard and Humo; ask separately about others.

## Conclusion

Multicard fits development teams that want several payment methods in one integration. Write requirements, test scenarios in the sandbox and only then compare fees. To see whether ad leads reach payment, try a [free audit](/en/request/).

## More on this topic

- [What is an API? A plain explanation for business](/en/blog/what-is-an-api/)
- [Click and Payme payments: links, integration, reconciliation](/en/blog/click-payme-online-payments/)
- [What is Payme Business and how to use it in Uzbekistan](/en/blog/what-is-payme-business-and-how-to-use-it/)
