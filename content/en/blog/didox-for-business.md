---
title: Didox for business: e-invoices, signing and first steps
description: What Didox is, which documents it handles, signing with an electronic key, API access and official per-document tariffs as of December 2026. Steps, tables, AI prompts.
date: 2026-12-12
updated: 2026-12-24
slug: didox-for-business
type: article
tags: Didox, electronic document flow, e-invoice, E-IMZO, Uzbekistan
key: didox-biznes-uchun
rubric: biznes
---

Didox (didox.uz) is an electronic document exchange service in Uzbekistan: you sign invoices and other primary documents with an electronic digital signature and send them to a counterparty without paper. Up to 10 outgoing documents a month are free; above that a document costs 350–800 soums ([official tariffs](https://didox.uz/tariffs), December 2026).

## What Didox is and who makes it

Didox is a web account plus a mobile app for exchanging electronic documents. The App Store listing names Venkon Group LLC as the developer and describes exchanging invoices and other primary documents electronically ([App Store](https://apps.apple.com/uz/app/didox-mobile/id1560122378)).

From the app listing and the official API documentation, these are confirmed:

- invoices (ESF), hybrid invoices (including a pharmaceutical variant), waybills (TTN) and custom documents;
- signing with an electronic key through the E-IMZO app, and in recent versions inside the app itself;
- Dipay: adding Uzcard cards and viewing transfer history (per the app listing);
- Russian and Uzbek interface (the API has `ru` and `uz` locales).

Contracts and powers of attorney: we could not confirm them on the official site, but [buxgalter.uz](https://buxgalter.uz/publish/doc/text168282_kak_zaklyuchit_dogovor_v_elektronnoy_forme_testiruem_novyy_funkcional) reports that Didox supports electronic contracts and powers of attorney. The counterparty's operator must support contracts too. Open those sections in your own account before you build a process on them.

## How much Didox costs: official tariffs

The price depends on how many documents you send in a month. The [tariff page](https://didox.uz/tariffs) showed this in December 2026:

| Outgoing documents a month | Price per document |
|---|---|
| up to 10 | 0 soums |
| 11–100 | 800 soums |
| 101–1,000 | 500 soums |
| more than 1,000 | 400 soums |
| more than 10,000 | 350 soums |

Once you pass a threshold, the new price applies to all documents of that month, so 101 documents (50,500 soums) cost less than 100 (80,000 soums). Deleted and rejected documents count too. Tariffs change, so open the page again before you pay.

Write down from your account or from support:

| Question | Why it matters |
|---|---|
| How many outgoing documents a month are free? | Above the limit, charges start |
| What does one document cost above the limit? | At 300 documents a month every soum counts |
| Is signing incoming documents charged? | A wholesaler receives many |
| Are API and integration with your accounting system extra? | If you connect 1C or an inventory app |

## Your first invoice, step by step

Interfaces change, so remember the logic.

1. **Prepare your electronic key.** The director's or authorised employee's key must be in E-IMZO. Without a key you cannot log in.
2. **Register in Didox.** On didox.uz sign in with the key under your company's tax ID and accept the service terms (offer).
3. **Find the counterparty** by tax ID. They must also use electronic document exchange.
4. **Fill in the document:** product name, IKPU code, unit, quantity, price, VAT. If rows can be uploaded from a file, use the Excel template.
5. **Sign and send.** The status is visible in your account: sent, signed or rejected.
6. **If it is rejected.** Read the reason, fix the error and send a new document. For rules and deadlines see our article on [electronic invoices in Uzbekistan](/en/blog/electronic-invoices-uzbekistan/) and the tax service's official guidance.

To avoid mistakes in VAT rows, see the worked calculation in [VAT basics in Uzbekistan](/en/blog/vat-basics-uzbekistan/).

## Signing an incoming contract

A contract from a counterparty appears in your incoming list. Before signing check three things: the parties' details, the payment term with its penalty, and the signatory's authority. To judge the company itself use [Checking a counterparty in Uzbekistan: a 15-minute checklist](/en/blog/counterparty-check-uzbekistan/).

## Didox and other operators: compare by criteria

There are several operators in Uzbekistan; ask the tax service for the current list. Compare by criteria, not by brand:

| Criterion | Confirmed for Didox | Ask the operator |
|---|---|---|
| Document types | ESF, hybrid ESF, waybill, custom | Contracts, powers of attorney, acts |
| Signing | E-IMZO, in-app signing | Which key types work |
| Language | Russian, Uzbek | Support hours |
| API | Yes, partner token required | Test environment, price |
| Mobile app | iOS app on the App Store | Android version, stability |

One important detail: Didox's API needs a partner token issued by an account manager ([API docs](https://api-docs.didox.uz)). So "we will connect our system" starts with a request to the vendor.

## Does Didox have AI?

Yes, in a separate paid service: Tuzuk reviews contracts and points out risks and disputed wording. The tariff page lists its Standart plan at 199,000 soums (December 2026). You can also check a text in ChatGPT, Claude or Gemini before you send it. For an important deal, still ask a lawyer.

**Prompt 1: review a contract draft.** Remove tax IDs, bank accounts and prices first:

> Below is a draft supply contract for Uzbekistan (data hidden). Make a checklist: is the payment term clear, are there a penalty and a delay period, is the acceptance procedure described, is the venue for disputes stated. For each gap suggest one sentence. This is a review list, not legal advice.

**Prompt 2: compare lines.** Give the order lines and the invoice lines as tables and ask for differences in name, quantity and price. You still check the result yourself.

## What a marketer takes from Didox

The invoice log is the most accurate list of your sales. Three tables come out of it:

- **Who bought how often.** Buyers who order more than once a month are regulars. They need a separate offer, not advertising.
- **Who disappeared.** Bought every month, nothing in the last 60 days: put them on the call list.
- **Average document value.** The same logic as [average order value](/en/blog/average-order-value-aov/): total divided by number of documents.

Use only your own customers' data and do not upload it to third-party services.

## From Level Marketing's experience: document speed is part of B2B sales

Level Marketing is a marketing agency in Tashkent: 3 years old, more than 200 projects, over $700,000 of ad budgets managed in Meta ad accounts. We have more than 10 B2B and production projects.

Across our ad accounts the average cost per lead-form lead in B2B and production is $1.89: $2.18 in Tashkent and $1.33 in the regions. These are ad numbers, not sales. The practical conclusion: in B2B a lead is cheap to get, but turning it into a contract depends on process speed.

Our rule is to reply to a lead within 30 minutes, and documents follow the same logic: when a buyer says yes, the contract and invoice should go out the same day. Waiting for a paper courier is where a client's decision cools down. A company on electronic exchange can say in its offer: "We sign the contract today with the e-key."

A second practical tip: in B2B a call button often works better than a form. After a call the manager needs the buyer's tax ID to send documents, so add a question to the script: "Tax ID and the email where documents should arrive."

For a public example of ads for a wholesaler: [TEH case: a power tools wholesaler goes online — 18,661 enquiries at $0.51 each](/en/blog/case-teh-power-tools/). In a free audit we will review your B2B funnel: [request an audit](/en/request/).

## Illustrative example: time saved by electronic documents

This is an illustrative example, use your own numbers. A wholesale company processes 300 documents a month (invoices, waybills, acts).

| Metric | On paper | Electronic |
|---|---|---|
| Time per document | 15 minutes (print, sign, courier) | 3 minutes |
| Per month | 300 × 15 = 4,500 minutes = 75 hours | 300 × 3 = 900 minutes = 15 hours |
| Difference | | 60 hours |

Multiply 60 hours by the cost of an employee hour and compare it with the Didox tariff: 300 documents cost 150,000 soums (300 × 500). Above all, a late document means late money, as a buyer sometimes holds payment until the document is signed. More in [accounts receivable and payable](/en/blog/accounts-receivable-and-payable/).

## Data safety

- Do not share signing keys between employees: the key owner answers for the document.
- Remove an employee's authority in the account when they leave.
- When pasting text into AI, hide tax IDs, accounts and prices.
- Keep copies of documents in your own archive too.

## Who needs Didox

| Situation | Verdict |
|---|---|
| VAT payer who issues e-invoices regularly | Needed: it is the core job |
| 5–10 documents a month, one operator | Enough; check the free limit first |
| Buyers use another operator | Find out whether they can exchange with you |
| You need inventory and cash desk automation | Use software like [BILLZ](/en/blog/billz-for-business/) or [REGOS](/en/blog/regos-for-business/); Didox connects to it |

If you have not chosen a tax regime yet, start with [choosing a tax regime in Uzbekistan](/en/blog/choosing-tax-regime-uzbekistan/): the e-invoice duty depends on the regime.

## Questions and answers

### What is Didox?
A service where invoices and other primary documents are signed with an electronic key and sent electronically. It has a web account and a mobile app.

### Is Didox free?
Up to 10 outgoing documents a month are free. From the 11th, a document costs 800 soums, and larger volumes cost less per document.

### Do I need an electronic key for Didox?
Yes, sign-in and document signing go through E-IMZO. The API also has password login, but documents are still signed with the key.

### How do I get Didox API access?
You need a partner token from the account manager. A test environment exists ([api-docs.didox.uz](https://api-docs.didox.uz)).

## Conclusion

Didox speeds up document flow, but it is a part of the sales process, not marketing. Do not promise clients a deadline until you have checked the tariff, the counterparty's operator and the document types. If you want to see where your funnel stalls, ask Level Marketing for a free audit.

## More on this topic

- [Electronic invoices in Uzbekistan: who issues them and when](/en/blog/electronic-invoices-uzbekistan/)
- [VAT basics in Uzbekistan: who pays, the rate and an example](/en/blog/vat-basics-uzbekistan/)
- [What is ERP: modules, ERP vs CRM and a requirements list](/en/blog/what-is-erp/)
