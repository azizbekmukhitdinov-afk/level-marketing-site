---
title: ChatGPT Projects and GPTs: a reusable assistant for your team
description: ChatGPT Projects and GPTs in late 2026: building an assistant for brand voice, sales replies and onboarding, an instructions template and team sharing.
date: 2026-12-01
slug: chatgpt-projects-and-gpts
type: article
tags: ChatGPT, AI, Projects, GPTs, teamwork
key: chatgpt-loyihalar-va-gpts
rubric: biznes
---

In many teams, working with ChatGPT ends the same way: every employee re-explains the company each time, the tone varies from person to person, and a good prompt gets lost in someone's personal chat. ChatGPT has a reusable workspace for this — Projects. Custom GPTs used to do the same job, but OpenAI retired them on 11 December 2026. This article covers what works now, what to use instead of an old GPT and how to build an assistant for your team.

## Three tools: Project, GPT and plugin

First, let's separate the names, because they are often mixed up.

| Tool | What it is | Best for | Status (December 2026) |
|---|---|---|---|
| Project | Chats, files and instructions in one place | Ongoing work in one area | Available on all plans |
| Custom GPT | A separate assistant with instructions and knowledge files | Formerly: the same task repeated many times | Retired on 11 December 2026 (exceptions below) |
| Plugin | A bundle of instructions, reference files and connected apps | The replacement for GPTs | Availability depends on the account |

According to the OpenAI Help Center, a project groups related chats, files and instructions; project instructions apply only inside that project and override your global custom instructions ([Projects in ChatGPT](https://help.openai.com/en/articles/10169521)). The file limit depends on the plan: 5 on Free, 25 on Go and Plus, 40 on Pro, Business, Enterprise and Edu, with up to 10 uploaded at once. Numbers change, so check the page before you start.

## What happened to GPTs

According to OpenAI's [GPT retirement FAQ](https://help.openai.com/en/articles/20001519) (as of December 2026):

- custom GPTs were retired on 11 December 2026;
- Enterprise workspaces with an approved deferral and FedRAMP workspaces retire on 28 February 2027; your account or workspace notice shows which date applies;
- a retired GPT no longer works, although its chat history stays; upgrading to a paid plan does not restore it.

Plugins and Projects take its place ([OpenAI help](https://help.openai.com/en/articles/8554407)). In migration, knowledge files become the plugin's reference files, but custom actions (calls to external APIs) do not transfer and must be rebuilt. Since 11 December, migration in the ChatGPT interface is open only to deferred customers.

The practical conclusion is simple: **build a new assistant as a Project, not as a GPT.** For a small business the main tool is a Project. If you kept the instructions and files of an old GPT, move them into a project.


## Which assistants are worth building

One rule: **the task repeats at least 10 times a week and needs the same context every time.** If every question is different, a normal chat is enough.

The three most useful assistants for a small business:

- **Brand voice editor.** Brings posts, ad copy and newsletters in line with the company voice. It needs your [brand tone of voice](/en/blog/brand-tone-of-voice/) guide, a list of banned words and 10 good examples.
- **Sales reply helper.** A manager pastes a customer question and the assistant drafts a reply based on the price list and script. The basis is your [sales script](/en/blog/ai-sales-script/) and FAQ.
- **New employee onboarding.** Answers from your SOPs, job descriptions and common questions. It complements an [onboarding plan](/en/blog/new-employee-onboarding/) but does not replace a mentor.

What not to turn into an assistant: one-off tasks, decisions on discounts and refunds, replies to complaints with legal consequences, and anything that needs fresh CRM or stock data that isn't in the files. There the assistant answers confidently but from an outdated picture. A simple test: if you can't check the answer against a document in a minute, the task isn't ready for a project yet.

## Instructions template

Project instructions are the assistant's "job description". OpenAI recommends putting rules, tone and workflow in the instructions and reference material in files. Fill in this template:

```
ROLE: You are [company]'s assistant for [task].
WHO YOU WORK WITH: [sales managers / SMM / new staff].
GOAL: [e.g. an accurate draft reply to a customer within 5 minutes].
SOURCES: Use only the information in the project files. Do not invent prices,
deadlines or promises that are not in the files; write "a manager will confirm".
TONE: [3-4 rules: polite form of address, short sentences, no emoji].
FORMAT: [e.g. 3-5 sentences, ending with one clear next step].
DO NOT: discuss competitors, promise discounts,
or ask for personal data.
LANGUAGE: Reply in the language the customer used.
```

The most important line is SOURCES. Without it, the assistant confidently makes up what it doesn't know. More on this in [what not to delegate to AI](/en/blog/what-not-to-delegate-to-ai/).

## Preparing the files

About 70% of an assistant's quality depends on its files. Rules:

- **One topic, one file.** "Prices", "Delivery" and "FAQ" should be separate.
- **Text format.** Simple structured documents are read better than PDFs with complex layouts.
- **Add a date.** Start every file with a line such as "updated: 01.12.2026".
- **Nothing confidential.** Customer databases, passwords and staff salaries do not go into files.
- **One owner.** Decide in advance who updates the file when prices change.

## Sharing with the team

Project sharing is available on all plans, but the number of collaborators is limited: 5 people on Free, 10 on Go and Plus, up to 100 on Pro and Business (per the help page above). Roles:

- **owner** — invites people, sets permissions, deletes the project;
- **editor** — changes files and instructions, can invite others;
- **chat member** — only uses it.

In shared projects, memory works only within the project. That is a good thing: an employee's personal chats don't mix with work. Rule: only 1–2 people edit instructions and files; everyone else is a chat member.

## The maths: is it worth it (illustrative example)

Illustrative example. A shop has 3 managers, each answering 40 customer questions a day.

| Metric | Without assistant | With assistant |
|---|---|---|
| Time per reply | 3 minutes | 1.5 minutes (draft + check) |
| 3 managers, 120 replies a day | 360 minutes | 180 minutes |
| Per month (24 working days) | 144 hours | 72 hours |

The 72 hours saved equal roughly half of one employee's working time. At 25,000 soums per manager hour, that is 1.8 million soums a month. Three paid subscriptions cost noticeably less. But the maths only works under two conditions: the files are up to date, and the manager reads the draft before sending.

## Rolling it out: 4 weeks

1. **Week 1.** Pick one task, collect 20 real questions, write the files and instructions.
2. **Week 2.** 1–2 employees test it and record every bad answer.
3. **Week 3.** Fix the instructions and add missing information to the files.
4. **Week 4.** Open it to the whole team and measure the time saved.

A detailed preparation plan is in [training your team on AI](/en/blog/train-team-on-ai/).

## Pre-launch check

Before opening the assistant to the team, give it 10 "hard" questions and check the answers:

- when asked for a price that isn't in the files, does it say "a manager will confirm" or invent a number;
- does it answer a Russian question in Russian and an Uzbek one in Latin script;
- when asked for a discount, does it follow the rule without making promises;
- does the reply length match the format.

Don't hand the assistant to the team until at least 9 out of 10 answers are correct.

## Common mistakes

- **One assistant "for everything".** The result is average at everything. One project per task works better.
- **Outdated prices.** The assistant quotes last month's price and the customer takes a screenshot.
- **Sending without checking.** AI writes a draft; responsibility stays with the employee.
- **Personal accounts.** When an employee leaves, the project leaves too. Keep important projects in a company account.

## Questions and answers

### Is the free plan enough?

For a trial, yes — Projects exist on Free too. But the file limit is small and collaborators are capped at 5. For ongoing team work a paid plan is more practical; check prices and limits on OpenAI's site.

### What do we do with our old GPTs?

On personal and ordinary team accounts they no longer work. If you have a copy of the instructions and files, create a project, add them and test it with 10 questions. Old GPT chats cannot be moved into a project. If your workspace has a deferral, plan the migration with your admin before 28 February 2027.

### Can the assistant reply to customers on its own?

A Project is an internal tool that drafts replies for staff. Automatic replies to customers need a bot or an integration — see [a Telegram AI assistant](/en/blog/telegram-ai-assistant/).

### Is this unique to ChatGPT?

No, other AI assistants have similar project features. For a comparison, see [ChatGPT or Gemini](/en/blog/chatgpt-or-gemini-for-business/).

## Conclusion

A reusable assistant lets your team spend time on results rather than on writing prompts. At the end of 2026 the most reliable route is a Project: clear instructions, clean files, one owner and a human check of every reply. If you want to know where AI would help your marketing and sales, book a free audit with Level Marketing — we will review your processes and suggest a first step.

## More on this topic

- [How to use ChatGPT for business: a starter guide for owners](/en/blog/how-to-use-chatgpt-for-business/)
- [50 ready-to-use marketing prompts: posts, ads, customer replies](/en/blog/marketing-prompts/)
- [How to build an AI agent: a first no-code agent for your business](/en/blog/build-an-ai-agent/)
