---
title: Claude Artifacts and Projects: calculators and team assistants
description: What Claude Artifacts and Projects are and what each plan includes as of December 2026. Prompts for an installment calculator, a sales assistant and team instructions.
date: 2026-12-11
slug: claude-artifacts-and-projects
type: article
tags: Claude Artifacts, Claude Projects, Anthropic, AI assistant, calculator
key: claude-artifacts-va-projects
rubric: biznes
---

Claude Artifacts are standalone results that Claude builds beside the chat: a document, a presentation, a dashboard or a small working program such as a calculator. Projects are workspaces inside Claude with their own chats, files and instructions. The first answers "what to build", the second "how Claude gets to know your company".

## What Claude Artifacts are and how they differ from a normal reply

In short, an artifact is a finished piece in its own window rather than text in the chat. Per the official help page ([support.claude.com](https://support.claude.com/en/articles/9487310-what-are-artifacts-and-how-do-i-use-them)), an artifact can be a document, design, deck, dashboard or small interactive tool. You edit it by talking to Claude or directly in the window, come back to it and share it.

In a normal reply, code or text gets lost in the chat. In an artifact you see the result at once: you type numbers into a calculator or open a page draft. Artifacts are private to you by default; you turn sharing on yourself.

An important condition: to create artifacts, the setting "Cloud code execution and file creation" must be on.

## Claude Artifacts examples: 3 ideas for a business

Searches for "claude artifacts examples" and "claude artifacts showcase" mostly return games. More useful for a business:

| Idea | What it gives | Who uses it |
|---|---|---|
| Installment calculator | The customer sees the monthly payment alone | Sales manager |
| Landing page draft | A first version without a developer | Marketer |
| Ad budget calculator | Estimate leads and their cost in advance | Owner |

A note on landing pages: an artifact is a draft, not a finished website. Putting it on a domain and connecting a form or payment is separate work.

### Copyable prompt: installment calculator

```
Build an artifact: an installment calculator for our store.
Fields: product price (UZS), down payment (%), term (3, 6, 12 months),
markup (to start: 3 months 10%, 6 months 18%, 12 months 30%, I will change them).
Output: monthly payment and total. A "Leave a request" button at the bottom.
Design: white background, blue button, comfortable on a phone. All text in English.
```

Illustrative example: price 10,000,000 UZS, down payment 20% (2,000,000), term 6 months, markup 18%. The remainder is 8,000,000, with markup 9,440,000, which is 1,573,333 UZS a month. Check the numbers yourself: an artifact can confidently show a wrong formula. The percentages must be your real terms; those above are only an example.

## Your first artifact: 5 steps

1. Open a new chat in Claude and check that file creation is switched on in settings.
2. Describe the task in one sentence: what to build, who will use it, in which language.
3. List the fields, formulas and design. Do not leave unclear parts for Claude to decide.
4. Open the first version and test it with real numbers.
5. Fix errors in the conversation: "for 6 months the markup is 18%, you used 15%".

After 3–4 corrections a draft usually becomes workable. To need fewer corrections, put your real terms and one complete example in the first prompt.

## Artifacts or Projects: which to choose

| Situation | Choose |
|---|---|
| You need a one-off tool (calculator, table) | Artifacts |
| You need daily answers using the same company knowledge | Projects |
| A page draft to show a customer | Artifacts |
| Staff must work to the same rules | Projects (Team) |
| Both | Create the artifact inside a project: knowledge and result in one place |

## Claude Projects: what they are and what they include

For anyone searching "claude projects": Projects are workspaces with their own chat history and knowledge base. Per the help page, you upload documents, text and files and write a separate instruction for each project (for example "write in a formal tone" or "you are a sales manager"). Then you do not have to explain the company again in every new chat.

Key differences as of December 2026:

| Feature | Free | Pro, Max | Team, Enterprise |
|---|---|---|---|
| Projects | up to 5 | yes | yes |
| Artifacts (in chat) | yes | yes | yes |
| Extended mode for many files (RAG) | no | yes | yes |
| Sharing a project with a colleague | no | no | yes (view or edit) |
| Price | $0 | from $20 a month ($17 annual) | from $25 per seat a month ($20 annual) |

Sources: [claude.com/pricing](https://claude.com/pricing) and the Projects help page. The help page also says Anthropic is rolling out a new beta version of projects, where sharing is not available yet, so your interface may differ.

Claude works with Uzbek, but test the quality on your own documents. For an overview read [how to use Claude for business](/en/blog/claude-for-business/).

## A project with company knowledge: an assistant for managers

Upload three files: a price list, delivery and payment rules, and answers to common objections. Project instruction:

```
You are the sales assistant of "Nur Mebel" store (a placeholder name).
Rely only on the uploaded files. If the answer is not in the files, say
"I don't know, ask the manager". Never guess a price.
Reply in at most 3 sentences, friendly and respectful, end with one question.
I send a customer message, you write a draft reply.
```

Illustrative example: a manager pastes a customer's Telegram message and gets a draft reply in 20 seconds. But the manager reads it first and only then sends. For ready answers see [a saved replies library](/en/blog/saved-replies-library/).

## From Level Marketing's experience: when a calculator and an assistant make money

Level Marketing is a marketing agency in Tashkent, 3 years in business, with 25+ specialists, more than 200 projects and over $700,000 of ad budgets managed. AI is part of our daily work: in our own CRM an AI assistant checks the quality of sales calls and reminds the team about leads with no call, and we transcribed about 3,000 of our own ad videos and compared hook and hold rates with lead cost.

The practical rule from this: a tool pays off only when it shortens the customer's path. An installment calculator is such a path. Across our ad accounts, electronics and tool stores that offer installments see lead cost fall to $0.16–0.47, against an overall average of about $0.39. When the page answers "how much will I pay a month?" straight away, leaving a request is easier. You can see this logic in a store example: [iComfort case: Instagram and paid ads for an electronics store](/en/blog/case-icomfort/).

| Question | Rule |
|---|---|
| Who sees the artifact? | First us and 2–3 colleagues, then customers |
| Who checks the numbers? | Finance or the head of sales, every formula by hand |
| Do we upload customer data? | No, only general rules and prices |

These are ad numbers, not sales. To find out which tool will pay off in your business, leave a request for a [free audit](/en/request/).

## Shared team instructions: sharing on the Team plan

The third use: one good project used by the whole team. Per the help page, projects can be shared only on Team and Enterprise and only for classic projects; members get "can view" or "can edit". The owner can turn sharing off.

Three rules for the instruction:

- Write role, audience and tone as separate sentences.
- Add a "do not" list: do not guess prices, do not promise deadlines.
- Describe your brand voice on one page: [Brand tone of voice](/en/blog/brand-tone-of-voice/).

On Free and Pro there is no sharing, so keep the instruction text in a document and each employee pastes it into their own project. Crude, but it works.

## Limits and privacy

- Requests to Claude made inside an artifact count against the user's own plan limit, not yours.
- Take other people's artifacts from the public gallery (Explore, beta) only from trusted sources: some run their creator's code.
- Do not upload customers' personal data, contract numbers or passwords to a project. More: [AI and data privacy](/en/blog/ai-data-privacy/).
- The overall cost picture: [what AI costs a small business](/en/blog/ai-costs-for-business/).

## Questions and answers

### Are Claude Artifacts free?

Yes, artifacts in chat are available on the Free plan too (help page, December 2026). Data storage and connecting apps start at Pro.

### What are Claude Projects for?

So you do not explain the company in every new chat: files and instructions live in the project. Free allows up to 5 projects.

### Can an artifact replace a finished website?

As a draft yes, as a full site no. Domain, form, payment and security have to be solved separately.

### Can I share a project with employees?

Only on Team and Enterprise (classic projects). On other plans copy the instruction text.

## Conclusion

Artifacts turn an idea into a working draft in an evening, and Projects remind Claude about your company. Start with a small installment calculator and a price file. If you want to see how your marketing is working, use Level Marketing's free audit.

## More on this topic

- [How to use Claude for business: plans, Projects and 10 tasks](/en/blog/claude-for-business/)
- [ChatGPT Projects and GPTs: a reusable assistant for your team](/en/blog/chatgpt-projects-and-gpts/)
- [Claude Cowork: what it is and what it can do with your files](/en/blog/claude-cowork-for-business/)
