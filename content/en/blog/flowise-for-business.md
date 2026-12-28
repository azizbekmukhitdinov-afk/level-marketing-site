---
title: Flowise explained: project archived, what to use instead
description: Flowise is a visual builder of AI agents and chatbots. As of December 2026 the project is archived: compare Langflow, n8n and Dify and see 3 business tasks and a cost example.
date: 2026-12-12
slug: flowise-for-business
type: article
tags: Flowise, Langflow, AI agent, chatbot, RAG
key: flowise-biznes-uchun
rubric: biznes
---

Flowise is an open-source visual builder in which AI agents and chatbots are assembled from blocks joined by lines, with no code. The important news: as of December 2026 the project has been officially wound down, its GitHub repository is archived and no new features will come. So for a new project it is better not to start in Flowise but in living alternatives: Langflow, n8n or Dify.

## What Flowise is and who makes it

Flowise is a visual builder from FlowiseAI: on screen you drag blocks (model, documents, memory, tool), connect them and get a working chatbot or "agent". Such bots usually work by RAG: before answering, the bot finds the right passage in your documents (price list, FAQ) and answers from it, so it is less likely to make things up. More background: [AI agents for business](/en/blog/ai-agent-for-business/).

One of Flowise's latest major modes was "AgentFlow" for several agents and step sequences. But what happened next changes how those features should be judged for business.

## Flowise is archived: what happened and what it means

The official announcement "The Future of Flowise" (flowiseai.com/sunset) gives three dates:

| Date (2026) | Event |
|---|---|
| 29 July | Announcement and code freeze: no new features, new pull requests not accepted |
| 10–13 August | The GitHub repository goes into archive; issues and PRs are locked, npm packages and Docker images are marked deprecated |
| 31 August | The official team leaves Discord and GitHub |

The site and the GitHub discussion give different archive dates (10 or 13 August), so we do not rely on the exact day. The code stays open (Apache 2.0) and the team encourages forks. The announcement does not say what happens to Flowise Cloud (the paid hosted version), so ask for an official answer before buying a cloud subscription.

The conclusion for an owner: if you already have a bot on Flowise it will not stop in a second, but there will be no updates or security fixes, so you or your developer must maintain it. For a new project choose a living tool.

## Flowise vs Langflow: what is different

Langflow is also a visual builder. According to its GitHub README it is MIT-licensed, the repository is active (updates continue in December 2026), and it offers a visual editor, Python customisation of components, deployment as an API and as an MCP server, and Langflow Desktop for Windows and macOS. The idea resembles Flowise, but only Langflow is developing now.

### Comparison: Flowise, Langflow, n8n and Dify

| Tool | Status (December 2026) | Main job | Best for |
|---|---|---|---|
| Flowise | Archived, no updates | Building chatbots and agents | Only maintaining an existing bot |
| Langflow | Active, MIT licence | Visual building of agents and flows | A team with technical skills |
| [n8n](/en/blog/n8n-for-business/) | Active | Process automation (lead → CRM) | Those who need to connect leads and messages |
| [Dify](/en/blog/dify-ai-for-business/) | Active | Chatbot and knowledge base | Those building a helper for staff |

Details change fast: before choosing, open each project's GitHub and official page. More in our articles on [n8n](/en/blog/n8n-for-business/) and [Dify](/en/blog/dify-ai-for-business/).

## Flowise GitHub and Docker: installing it yourself

For self-hosting, the Flowise README gives `npm install -g flowise` and `npx flowise start`, or Docker Compose, with the app opening at `localhost:3000`. That is simple for a technical person, but you will need a server, a domain, protection (password, HTTPS), backups and API keys. Because after archival the npm packages and Docker images are deprecated, remember that the same preparation is needed for Langflow or n8n for long-term work.

## Three tasks for a visual agent builder

The tasks below fit Langflow, Dify and similar tools too; what you build in is secondary, define the task first.

### 1. A chatbot on your price list and FAQ

Steps: put the price list and 20–30 frequent questions into one text file; in the visual builder connect the chain "document → split into chunks → vector store → model". Sample system instruction: "You are the assistant of [shop name] in Tashkent. Answer only from the given documents. If the answer is not in the documents, say 'Our manager will call you' and ask for a phone number. Never invent prices." Putting it on a site: [an AI chatbot for a website](/en/blog/ai-chatbot-for-website/).

### 2. An agent that qualifies a lead

The customer writes, the agent asks 3 questions (what is needed, budget, when), writes the result to a sheet or CRM and sends a hot lead to a manager. Important: the agent promises nothing, it only collects data. Ways to connect: [connecting a Meta lead form to a CRM](/en/blog/connect-meta-lead-form-to-crm/).

### 3. An internal knowledge helper for staff

An "ask a question, get an answer" bot built on internal instructions, sales scripts and product documents. Keep confidential data (salaries, the client base) out of it, and limit access by employee. The general approach: [how to build an AI agent](/en/blog/build-an-ai-agent/).

### Cost calculation (illustrative example)

Suppose the bot handles 1,500 conversations a month, each with 6 exchanges, and each exchange uses about 2,000 tokens (including a document chunk): 1,500 × 6 × 2,000 = 18 million tokens. At an assumed blended price of $0.5 per 1M tokens that is about $9 for the model. An assumed $10 for the server. Total about $19, or about $0.013 per conversation. The numbers are invented: plug in your own model's price. Many people do not calculate this and think only "the software is free": the main costs are the server, tokens and your time.

### Moving a bot off Flowise: a short plan

1. Export the documents, the system instruction and the list of connected keys from Flowise: they are the base of any bot.
2. Pick the new tool by task (table above) and build a copy of the bot on a test account.
3. Ask the old and the new bot 20 real customer questions and compare the answers.
4. Switch the site or Telegram to the new bot and keep the old one for a week as a fallback.
5. Replace every key the old bot used and switch it off.

## From Level Marketing's experience: what to watch when a bot works with leads

Level Marketing is a marketing agency in Tashkent: we have worked for 3 years, with more than 25 specialists, more than 200 projects and over $700,000 of ad budgets managed. The numbers are averages across our Meta ad accounts and describe lead-form ads, not sales.

A rule from working with leads: answer a request within 30 minutes. A chatbot or agent can speed up exactly that first reply, but the real value appears when it hands the conversation to a person: the bot must not lose an interested customer and must deliver full data to the manager. In our own CRM an AI assistant checks the quality of sales calls and reminds the team about leads with no call; the lesson is that automation does not replace a person, it watches their work.

How many requests arrive decides whether you need a bot at all:

| Niche | Average cost per lead in lead-form ads |
|---|---|
| Clinics and medicine | $0.49 |
| Education | $1.59 |
| B2B and production | $1.89 |
| Furniture and interior | $4.39 |

The rule: in a niche with a cheap lead, like clinics, hundreds of requests arrive a day and a qualifying agent pays back quickly. Where a lead is expensive, requests are few, and it is better to improve ad quality first and move to a bot later. The minimum for a bot: human control of every answer, the right to say "I don't know" and a rule for storing customer data.

We will go through which process is worth automating together: [leave a request for a free audit](/en/request/).

## Security and privacy

- **Documents go to the model.** In RAG, document chunks are sent to the AI provider. Do not add anything confidential: [AI and data privacy](/en/blog/ai-data-privacy/).
- **Open to everyone.** On a builder you host yourself, set a password and HTTPS; if left open, outsiders can use your keys.
- **Keys.** Use a separate API key and a monthly limit for each bot.
- **Wrong answers.** If the bot states a wrong price or term, you are responsible. Write the rule "not in the documents: hand over to a manager".

## Questions and answers

### What does Flowise do?

It is a visual program in which chatbots and agents are assembled from blocks: without code you can make a bot that answers from your documents. As of December 2026 the project is archived.

### Is Flowise free?

The code is open (Apache 2.0, except an enterprise folder under a commercial licence) and you can host it yourself. Prices of paid cloud plans appear in third-party reviews, but we could not confirm them on the official page and the cloud's future is unclear, so do not pay for the cloud.

### What to use instead of Flowise?

For a visual agent, Langflow; to connect processes (lead → CRM → message), n8n; for a staff knowledge bot, Dify. The choice depends on the task.

### What to do with a bot that already runs on Flowise?

No need to switch it off urgently, but updates will not come. Back it up, check the keys and set a migration deadline, for example half a year.

## Conclusion: who it suits

Flowise is not recommended for a new project: it has been wound down. Its idea, a no-code visual agent, lives on in Langflow, n8n and Dify. If you have a technical person, start with one simple bot and measure the result by the number of leads and reply speed. To decide which process to automate, use Level Marketing's free audit.

## More on this topic

- [n8n explained: business automation, pricing and lead → CRM flow](/en/blog/n8n-for-business/)
- [Dify AI explained: pricing, self-hosting and staff knowledge bot](/en/blog/dify-ai-for-business/)
- [AI chatbot for a website: when it pays off and how to set it up](/en/blog/ai-chatbot-for-website/)
