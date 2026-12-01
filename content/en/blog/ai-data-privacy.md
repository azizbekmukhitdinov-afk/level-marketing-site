---
title: AI and data privacy: what never to paste and which plan to use
description: Which data never to enter into AI tools, how business plans differ from personal ones, training settings, anonymising data and Uzbekistan's personal data law.
date: 2026-12-01
slug: ai-data-privacy
type: article
tags: AI, data privacy, personal data, security, ChatGPT
key: ai-va-maxfiy-malumotlar
rubric: biznes
---

An employee pastes the customer database into ChatGPT and types "split this into segments" — fast, convenient, and nobody sees a risk. But that data has now left your control: which account it sits in, how long it is kept and whether it is used to train a model are things most people do not know. This article covers what never to enter into AI, how business plans differ from personal ones, how to anonymise data, and what matters under Uzbekistan's law.

## What happens to data once it goes into AI

Text typed into an AI chat can "live" in three places:

1. **Chat history** — stored in the account and visible to anyone who logs in. An account with a shared password is the biggest hole here.
2. **The provider's servers** — kept for a period for safety and legal reasons.
3. **Model training** — on some plans and settings, conversations may be used to improve future models.

The third point causes the most fear, but in practice the first two cause more trouble: a customer list left in the personal account of an employee who has left, or a stolen password.

## Data you should never enter

| Category | Examples | Why |
|---|---|---|
| Login data | Passwords, API keys, SMS codes, tokens | Opens the account directly |
| Payment data | Card number, CVV, account numbers | Fraud risk |
| Documents | Passport, ID card, personal ID number (PINFL) | Identity theft |
| Health data | Diagnoses, test results | Especially sensitive category |
| Biometrics | Face photo database, voice recordings | Separate legal requirements |
| Trade secrets | Cost structure, unsigned contracts, supplier prices | Competitive advantage is lost |
| The full customer base | Name + phone + purchase history | Personal data, outside the scope of consent |

The rule is simple: would it cause harm if this data reached a competitor or a public channel? If yes, do not give it to AI without anonymising it.

## Business plans vs personal plans: the difference

The major providers apply different rules to personal (consumer) and business products. What the official pages said as of December 2026:

| Provider | Personal plan | Business plan and API | Source |
|---|---|---|---|
| OpenAI (ChatGPT) | Chats may be used for training; the "Improve the model for everyone" setting can be turned off. Temporary chats are not used for training but may be kept up to 30 days for safety | Business data is not used for training by default | [help.openai.com](https://help.openai.com/en/articles/7730893-data-controls-faq), [openai.com](https://openai.com/enterprise-privacy/) |
| Anthropic (Claude) | The user chooses in privacy settings; incognito chats are not used for training | Commercial product and API data is not used for training by default | [privacy.claude.com](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training), [commercial](https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training) |
| Google (Gemini, Workspace) | Check personal account settings separately | Workspace does not use customer data for training without permission | [Workspace privacy hub](https://knowledge.workspace.google.com/admin/gemini/generative-ai-in-google-workspace-privacy-hub) |

Important caveats:

- These rules change. Reread the official page yourself before choosing a plan.
- Thumbs up/down buttons matter too: according to the OpenAI and Anthropic pages, a conversation you leave feedback on may be used for training.
- "Not used for training" does not mean "not stored anywhere". Retention is a separate question.

For a general comparison of tools, see [ChatGPT or Gemini](/en/blog/chatgpt-or-gemini-for-business/).

## Anonymising: keeping data useful but safe

For most tasks AI does not need exact names and phone numbers. It needs structure and patterns. Three methods:

**1. Remove.** Delete columns the task does not need. A sales analysis does not need phone numbers.

**2. Replace (pseudonymise).** Swap a name for a code: "Customer-014". The key table (code → real name) stays only on your computer. You swap the codes in AI's answer back yourself.

**3. Generalise.** Give a range instead of an exact value: "25–34" instead of a date of birth, "Chilanzar" instead of an address, "1–3 million soums" instead of an exact amount.

Be careful: in small groups, several general traits together can identify a person. "Sergeli, 50+, dentist" may match exactly one person in a small database.

## Worked example: segmenting a customer base

Illustrative example. A cosmetics store has a 4,200-row customer base: name, phone, date of birth, district, number of purchases, total spend, last purchase date. The owner wants AI to find segments for a repeat-purchase campaign.

| Column | Action | Goes to AI? |
|---|---|---|
| Name | Replaced with a code (C-0001…) | Code only |
| Phone | Deleted | No |
| Date of birth | Turned into an age range | Range |
| District | Kept | Yes |
| Purchases, total spend | Kept | Yes |
| Last purchase date | Turned into "days ago" | Yes |

AI proposed 5 segments, for example "no purchase for 90+ days, 3+ purchases" — 610 codes. In their own spreadsheet the owner swapped the codes back to phone numbers and kept only customers who had consented to marketing messages — 430 people. AI did the analysis, but not a single phone number or name left the company. Preparation took an extra 25 minutes.

## Connections: Drive, email and CRM

AI tools now read not only the text typed into a chat but also connected services: Google Drive, email, calendar, CRM. This is convenient, but the risk is different: you grant access to a whole folder, not one file. Before connecting, answer three questions:

- What exactly will AI see — every folder and record, or only selected ones?
- Whose account makes the connection — an employee's personal account or the company's?
- Who removes the connection, and how, when an employee leaves?

Practical rule: create a separate folder for AI and put only anonymised files, or files that could be public anyway, into it. Connecting the whole Drive or the whole CRM is almost the same as pasting your entire customer base.

## Uzbekistan's law: what to know

Customer and employee data falls under the Law "On Personal Data" No. ZRU-547 ([lex.uz](https://lex.uz/docs/4396419)). Practical takeaways for a business owner:

- data is used for the purpose it was collected for — consider whether AI analysis fits that purpose;
- passing data to a third party, including a foreign service, must meet the law's requirements;
- the rules on where data must be stored changed in 2026 — details in [customer database and personal data](/en/blog/customer-database-personal-data-uzbekistan/).

For new legal changes related to AI, see [AI and the law in Uzbekistan](/en/blog/ai-law-uzbekistan-business/). This is not legal advice: in complex cases talk to a lawyer and check the current version on lex.uz.

## 7 rules for your team

1. Work only in company-issued AI accounts, not personal ones.
2. No shared passwords: each employee has their own login, removed immediately when they leave.
3. The "never enter" list is posted where everyone can see it.
4. Customer and employee data only in anonymised form.
5. Documents containing trade secrets only with a manager's permission.
6. Connecting files and apps to AI (Drive, CRM) only after checking the scope of access.
7. If something was entered by mistake, report it to the manager at once without hiding it: the chat is deleted and passwords changed if needed.

How to train your team on these rules is in our [plan for training your team on AI](/en/blog/train-team-on-ai/). The special case of CVs is covered in [AI for hiring](/en/blog/ai-for-hiring/), and financial data in [AI in accounting](/en/blog/ai-in-accounting/).

## Questions and answers

### Is a paid plan automatically safe?

No. A personal paid subscription may still count as a consumer product. Check the business or team plan and its terms separately.

### If I delete a chat, is the data gone?

It is gone from your history, but the provider may keep it for a period for safety or legal reasons. That is why the main protection is not entering confidential data at all.

### What if we must work with highly sensitive data?

Then consider strict settings on a business plan, or local models that run inside the company. That costs more and needs technical skills, so first check whether anonymising really is not enough.

### How do I stop staff from using personal ChatGPT?

Full control is hard. It works better to give people a good company tool and explain the rules. Without a convenient official tool, people go back to personal accounts.

## Conclusion

The main risk with AI is not model training but uncontrolled accounts and entering data that was never needed. Choose a business plan, check the settings on the official pages, anonymise data and teach your team seven simple rules. If you want to use your customer base properly in advertising, book a free audit with Level Marketing — we will look at your ads and lead system together.

## More on this topic

- [Customer database and personal data in Uzbekistan: a guide](/en/blog/customer-database-personal-data-uzbekistan/)
- [AI and the law in Uzbekistan: what business owners need to know](/en/blog/ai-law-uzbekistan-business/)
- [How to use ChatGPT for business: a starter guide for owners](/en/blog/how-to-use-chatgpt-for-business/)
