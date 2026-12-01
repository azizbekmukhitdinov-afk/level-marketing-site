---
title: Click and Payme payments: links, integration, reconciliation
description: How an online store in Uzbekistan connects Click and Payme: what you need, payment links vs site integration, fee logic, refunds and weekly payment reconciliation.
date: 2026-12-01
slug: click-payme-online-payments
type: article
tags: Click, Payme, online payments, online store, integration
key: click-payme-ulash
rubric: biznes
---

When people in Uzbekistan talk about paying online, most of them mean Click and Payme: these apps are on millions of phones. Connecting them lowers a store's share of cash on delivery and refusals, and the money arrives faster. This article covers what you need to connect, how payment links differ from site integration, how to handle fees, refunds and reconciliation.

Terms and requirements change over time, so get the exact list and rates from the payment provider itself.

## What you need to connect

Both systems work with businesses under a contract: you become a "merchant" (provider), and payments go to your bank account.

The main requirements:

- **Legal status.** Payme's [developer documentation](https://developer.help.paycom.uz/) states that cash desks are opened for legal entities and individual entrepreneurs (sole traders, LLCs, joint-stock companies and others). For Click the business also needs to be registered. If you are self-employed, ask the provider whether your status qualifies.
- **A bank account.** Payments are transferred to it.
- **A contract.** After your application is reviewed, you sign a contract. It sets the fee, payout timing and refund procedure.
- **A website or another sales channel.** You will usually be asked what you sell and where. If you have a website, the offer, prices, contacts and return terms should be visible on it.

We explain how to write return terms in [online store returns policy](/en/blog/ecommerce-returns-policy/).

After the contract, both Click and Payme give you a merchant account with transactions, reports and settings.

## Connection options: from a link to full integration

There are several levels of accepting payments. Choose by the size of the business.

| Option | How it works | Who it suits |
|---|---|---|
| Payment link | An operator enters the amount and sends the customer a link | Sales via Instagram and Telegram, few orders |
| Payment through a Telegram bot | The bot takes the order and opens a payment page | Stores active in Telegram |
| CMS plugin | A ready module installed on the site platform | Sites on ready-made platforms |
| API integration | The site talks to the payment system directly | High-volume stores with their own system |

Click's [official documentation](https://docs.click.uz/) has sections on Shop API, Merchant API, payment links, CMS plugins and Telegram payments. In Shop API the provider's system must support two requests: Prepare and Complete. Payme's documentation has sections on Merchant API, Subscribe API, payment initialisation and CMS plugins.

**A payment link** is the fastest route: no developer needed. The downside is that an operator creates a link and checks the payment manually for every order. Up to 10–15 orders a day this works fine.

**API integration** links order and payment automatically: the customer pays and the order status switches to "paid" by itself. It needs a developer and testing in a sandbox. We covered the basics of building a bot for a Telegram store in [how to create a Telegram bot](/en/blog/create-a-telegram-bot/).

### Which option to choose: a simple rule

- **Up to 15 orders a day and no website** — payment links. Write the operator a short guide on creating a link and checking the payment.
- **Most sales happen in Telegram** — payment through a bot. The customer pays without leaving the chat.
- **A site on a ready-made platform** — first check whether there is an official plugin for it; that cuts developer costs.
- **Dozens of orders a day and your own system** — API integration. At this stage manual errors cost more than the integration.

You can switch later: many stores start with links and move to integration as orders grow.

## Fees and their effect on price

The payment system takes a percentage of each payment. The exact rate is set in the contract and may depend on business type, turnover and negotiation, so ask the provider directly.

How should the fee be reflected in price? Add it as a separate line in your unit economics.

**Illustrative example.** The average order is 300,000 soums and the fee is, say, 2%. Each online payment sends 6,000 soums to the payment system. With 500 online payments a month that is 3,000,000 soums. Now compare with cash on delivery: as we calculated in the previous article, one refused order costs the store about 65,000 soums (the same illustrative example). If online payment prevents just 50 refusals a month, the saving is 3,250,000 soums, more than the fee. The full calculation is in [cash on delivery](/en/blog/cash-on-delivery/).

Passing the fee to the customer as a surcharge is usually a bad idea: people feel online payment is a penalty. Instead, reward it: free delivery, a small bonus or faster dispatch. When calculating margin, don't confuse [margin and markup](/en/blog/margin-vs-markup/).

## Refunds

Plan the refund process in advance, or panic starts on the day of the first dispute.

The main rules:

- **Refund the way it was paid.** If the customer paid by card, the money normally goes back to the same card. The law also sets this as the default rule unless the parties agree otherwise.
- **Cancellation and refund are different.** Cancelling a transaction (for example, before the order ships) and a later refund may be handled differently. Check what is possible in each case, and the deadlines, in your contract and merchant account.
- **Who decides.** Only a designated employee approves refunds, and every refund is recorded in the CRM with a reason.
- **Message the customer.** "Your refund has been sent; the bank may take a few days to credit your card" prevents a lot of calls.

## Payment reconciliation

Reconciliation means checking that payments in the merchant account, money in the bank and orders in the CRM all match. Without it, "where did the money go?" questions pile up.

A weekly reconciliation routine:

1. Export the week's transaction list from the merchant account.
2. Pull the orders marked "paid online" for the same period from the CRM.
3. Match the two lists by order number.
4. Check the bank statement: the sum of transactions minus the fee.
5. Write discrepancies on a separate sheet and find the cause.

| Discrepancy | Likely cause | What to do |
|---|---|---|
| Payment exists, no order | Operator didn't enter the order | Add it to the CRM, call the customer |
| Order "paid", no payment | Wrong manual status | Ask the customer for the receipt, fix the status |
| Amount doesn't match | Discount or partial payment | Update the order amount |
| Less arrived in the bank | Fee or refund | Check against the contract |

Tracking cash and online receipts separately lowers the risk of a [cash gap](/en/blog/cash-gap/).

Fiscal receipts are a separate question: check the current requirements for receipts and product codes for online payments with your accountant. Click's documentation has a dedicated fiscalisation section.

## Common mistakes

- **Only one system.** Some customers use Click, others Payme. Connect both if you can.
- **Hiding the payment button.** Online payment should be the first, visible option at checkout.
- **Not testing.** After integration, test a real small payment, a cancellation and a refund.
- **Leaving reconciliation to the end of the month.** Finding a month of discrepancies is much harder than a week.
- **Everyone has merchant account access.** Give access only to the people who need it and turn on two-step protection.

## Questions and answers

### Can I connect Click and Payme without a website?

Often yes: payment links and payments through a Telegram bot don't require a site. But each provider reviews applications its own way, so ask about requirements for your sales channel in advance.

### How long does connection take?

It depends on how complete your documents are and which option you choose. A payment link goes live quickly after the contract; API integration takes longer because of developer work and testing.

### What if the customer pays and then cancels the order?

If the order hasn't shipped yet, refund quickly and record it in the CRM. Check cancellation deadlines and methods in your contract.

### Can we pass the fee on to the customer?

Technically you can raise the price, but it reduces the share of online payments. So that customers don't see payment as a penalty, it is better to build the fee into the overall price and margin.

## Conclusion

Connecting Click and Payme is one of the fastest-paying steps for an online store: fewer cash-on-delivery refusals and money arriving sooner. At low volume start with payment links, move to API integration as orders grow, put the fee into your unit economics and reconcile payments every week. If payments and orders are in order but ads are not delivering the expected sales, a free audit from Level Marketing will show where the problem is.

## More on this topic

- [How to create a Telegram bot: from BotFather to your first lead](/en/blog/create-a-telegram-bot/)
- [A landing page that converts: the structure, block by block](/en/blog/landing-page-that-converts/)
- [Customer database and personal data in Uzbekistan: a guide](/en/blog/customer-database-personal-data-uzbekistan/)
