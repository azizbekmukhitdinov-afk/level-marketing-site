---
title: Reviewing contracts with AI: risky clauses and lawyer questions
description: How to use AI to pre-check a contract: payment, liability and termination clauses, a prompt template, a list of questions for your lawyer and what never to upload.
date: 2026-12-01
slug: ai-contract-review
type: article
tags: AI, contracts, legal risk, business
key: ai-bilan-shartnoma-tekshirish
rubric: biznes
---

A supplier sends a 14-page contract on Friday evening and wants it signed by Monday. Most owners skim it, check the price and sign. AI can read those 14 pages in a minute and point at the clauses that deserve a second look. It cannot tell you whether the contract is safe. This article shows how to use AI as a first filter, which clauses to ask about, and where the lawyer's work begins.

## What AI does well, and what it cannot do

Language models are good at reading long text, structuring it and spotting asymmetry: one side has rights, the other only obligations. They are poor at knowing which rule of Uzbek law applies, how courts read a clause in practice, and what your side deal with the supplier was. They also sometimes invent: a clause number that doesn't exist, an article of a code that says something else. That is why legal texts sit on the list in [what not to delegate to AI](/en/blog/what-not-to-delegate-to-ai/).

| Task | AI alone | AI + human | Lawyer |
|---|---|---|---|
| Summarise a contract in one page | Yes | — | — |
| Find payment terms, deadlines, penalties | — | Yes, check against the text | — |
| Compare two versions of a contract | — | Yes | — |
| Say whether a clause is legal in Uzbekistan | No | No | Yes |
| Draft a counter-offer on a risky clause | — | Draft by AI, final by lawyer | Yes |
| Decide to sign | No | No | Owner + lawyer |

The rule is simple: AI finds and explains, a person decides. For the wider legal picture of AI use, see [AI and the law in Uzbekistan](/en/blog/ai-law-uzbekistan-business/).

## Before you upload: confidentiality

A contract contains names, tax numbers, bank details, prices and sometimes personal data of employees or customers. Before pasting it into any AI tool, do three things.

- **Check the plan.** Business plans of major AI vendors usually state that your data is not used for model training by default. OpenAI, for example, says this on its [business data page](https://openai.com/business-data/). Consumer plans may work differently; check the current settings of the tool you use.
- **Anonymise.** Replace company names with "Party A" and "Party B", remove tax numbers, bank accounts, passport data and addresses. Keep the amounts if you need them analysed, or replace them with round numbers.
- **Remember personal data rules.** If the contract includes personal data of individuals, Uzbekistan's law on personal data ([ZRU-547 on lex.uz](https://lex.uz/docs/4396419)) applies. When in doubt, remove those fields.

A useful habit: keep an "AI copy" of each contract with the sensitive fields removed, and work only with that copy.

## The clauses to check first

Most expensive surprises in contracts come from a small set of clauses. Ask AI to extract each one and quote it word for word, so you can find it in the original.

### Payment

Who pays, how much, when, and what happens if payment is late. Watch for prepayment of 100% with no delivery deadline, prices "in the equivalent of USD" without a stated exchange rate source, and the right of one side to change prices unilaterally. Ask AI: "List every amount, deadline and condition for payment. What happens if the buyer pays late? What happens if the seller delivers late?" Late payments are a direct path to a [cash gap](/en/blog/cash-gap/), so this clause deserves the most attention.

### Liability and penalties

Look for asymmetry: a penalty for your late payment but none for their late delivery; a cap on their liability but unlimited liability on yours; "the supplier is not responsible for indirect losses" combined with a broad definition of what is indirect. Ask AI to put both sides' penalties in one table.

### Termination

How each side can exit, with what notice period, and what happens to prepayments. Typical traps: automatic renewal for another year unless you give notice 60 days in advance; the other side can terminate "at any time", you only "for material breach"; prepayment is not refunded on termination.

### Other clauses worth a question

- Acceptance: how and when work is considered accepted. "Accepted if no objections within 3 days" can turn a defect into an accepted job.
- Intellectual property: who owns designs, texts, videos, code. In marketing contracts this matters a lot.
- Confidentiality and non-compete: how long, what scope, what penalty.
- Disputes: which court or arbitration, which city, which language of the contract prevails.
- Hidden documents: "the terms in the annex / on the website apply". Ask for those documents too.

## A prompt template

Ask for structure, quotes and doubts, not a verdict.

> You are helping a business owner prepare for a meeting with a lawyer. Below is a contract (names removed). I am Party B, the buyer. Do not give legal conclusions. Do this: 1) a one-paragraph summary; 2) a table of all amounts, deadlines and penalties for each party, with a direct quote and clause number; 3) clauses where obligations are unbalanced against Party B, with a quote; 4) terms that are unclear or can be read two ways; 5) documents the contract refers to that are not attached; 6) ten questions I should ask a lawyer. If something is not in the text, write "not found", do not guess.

The last line matters. Without it, a model may fill gaps with "typical" terms that are not in your contract. Basic prompting is covered in [how to use ChatGPT for business](/en/blog/how-to-use-chatgpt-for-business/).

## Checking AI's answer in 10 minutes

- Open the original and find every quote AI gave. If a quote is not in the text, discard that point and treat the rest with suspicion.
- Check numbers: amounts, days, percentages. Models confuse "10 working days" and "10 calendar days".
- Check that AI didn't skip annexes. Ask: "List all annexes and their contents."
- Ask the reverse question: "What in this contract protects Party B?" If the answer is "nothing found", that itself is information for the lawyer.

## Worked example

An illustrative example. A café signs a one-year contract for equipment rental: 9,000,000 soums a month, 108,000,000 soums a year. AI found three points:

| Clause | What it says | Possible cost |
|---|---|---|
| Penalty for late payment | 0.5% per day of the overdue amount | 10 days late on one month = 450,000 soums |
| Supplier's penalty for late repair | Not found | Café is closed, no compensation |
| Auto-renewal | Renews for 12 months unless notice is given 60 days before the end | Another 108,000,000 soums if notice is missed |

0.5% a day is about 15% a month on the overdue sum. AI cannot say whether this is acceptable under the law or usual in the market; that is a question for the lawyer. But the owner now goes to the lawyer with three specific questions instead of "please read this", and the consultation takes 30 minutes instead of two hours.

## Ten questions for your lawyer

- **1.** Are the penalties for both sides enforceable as written?
- **2.** Can the other side change prices or terms without my consent?
- **3.** What happens to my prepayment if the contract ends early?
- **4.** How exactly do I give notice so that it counts?
- **5.** What is considered acceptance of work, and how do I object?
- **6.** Who owns the results (designs, texts, video, code)?
- **7.** Which court resolves disputes, and is that convenient for me?
- **8.** Do the documents referred to (annexes, website terms) bind me?
- **9.** Does the currency clause create risk if the exchange rate moves?
- **10.** What should I ask to change, and what is a reasonable compromise?

For contracts with marketing agencies specifically, also read [KPIs in an agency contract](/en/blog/kpis-in-an-agency-contract/), and for founders' agreements, [business partnership agreement](/en/blog/business-partnership-agreement/).

## Common mistakes

- Asking "Is this contract good?" The answer will be confident and useless.
- Uploading the full contract with bank details into a personal account of a free tool.
- Trusting clause numbers without opening the original.
- Using AI to draft your own contract from scratch and signing it without a lawyer.
- Checking only the main text and ignoring annexes and price lists.

## Questions and answers

### Can AI replace a lawyer for small contracts?

For a one-off purchase of small value, an AI summary plus your own careful reading may be enough. For rent, supply, long-term services, partnership and anything with large penalties, no. AI does not answer for its mistakes; a lawyer does.

### Which AI tool is best for contracts?

Any modern chat assistant that accepts long documents will extract clauses well. The choice depends more on the data terms of the plan than on quality. Use a business plan where data is not used for training, and anonymise anyway.

### Does AI understand contracts in Uzbek and Russian?

Russian contracts are usually handled well. Uzbek contracts work, but terminology errors are more frequent, so check quotes and numbers even more carefully. If a contract exists in two languages, compare both versions and ask which one prevails.

### Can AI compare two versions of a contract?

Yes, and this is one of the most useful uses. Ask it to list every change between version 1 and version 2 with quotes. Then verify the list, because small edits in numbers are easy to miss.

## Conclusion

AI turns a 14-page contract into a one-page map: amounts, deadlines, penalties, exit terms and questions. That saves time and makes the lawyer's work faster and cheaper. The decision to sign stays with you and your lawyer. If you are reviewing a contract with a marketing agency, or want to know what your current marketing actually returns, Level Marketing offers a free audit — we'll show where the money goes before you sign anything new.

## More on this topic

- [Choosing a marketing agency: 10 red flags and the questions to ask before you sign](/en/blog/choosing-an-agency-red-flags/)
- [Deepfake fraud against businesses: fake director calls](/en/blog/deepfake-fraud-business/)
- [Analysing ad reports with AI: anomalies, CPL and decisions](/en/blog/ai-ad-report-analysis/)
