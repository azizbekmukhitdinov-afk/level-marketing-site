---
title: Gemini Canvas: landing page, calculator and slides in 3 prompts
description: What Gemini Canvas is, what it builds, how to export to PDF and Docs, and the risk of public links. Copyable prompts for a landing page, a price calculator and slides.
date: 2026-12-12
slug: gemini-canvas-for-business
type: article
tags: gemini canvas, landing prototype, calculator, presentation, google gemini
key: gemini-canvas-biznes-uchun
rubric: biznes
---

Gemini Canvas is a workspace inside Gemini: chat on one side, and on the other a document, code, web page, infographic, quiz or slides that you edit in place. For a business owner it is a prototyping tool: a one-page landing, a price calculator or a presentation built from a report. It is not hosting for a finished website. Details as of December 2026, from Google's help page.

## What Gemini Canvas is and what it creates

Gemini Canvas turns a chat into a separate workspace. According to [Google's help page](https://support.google.com/gemini/answer/16047321), Canvas can create documents, apps and code, slide presentations, quizzes, infographics, web pages and Audio Overviews. Apps can also get Gemini features such as text and image generation.

The flow is simple: you set the task in chat, Gemini puts a first version in Canvas, and you select a fragment and ask to "shorten this" or "change the colours". For code-based pages the result is shown live on the right.

## What Gemini Canvas is for: 3 tasks

### 1. A one-page landing prototype

The goal is not a finished site but a mock-up to show a designer and a developer. Prompt:

> Build a one-page landing for a dental clinic in Tashkent. Blocks: a headline and one button "Leave a request", 3 services, 4 questions and answers, address and opening hours. Colours: blue and white. Do not invent a phone number or prices, write [PHONE] and [PRICE]. Make it responsive for a mobile screen.

For the block order use [A landing page that converts: the structure, block by block](/en/blog/landing-page-that-converts/). If you have not yet decided whether you need a site, read [Does your business need a website, or is Instagram enough?](/en/blog/does-a-business-need-a-website/).

### 2. An interactive price calculator

Customers keep asking "how much does it cost". A calculator answers in 10 seconds and leads to a request. Prompt:

> Build a price calculator for a stretch ceiling. Fields: room area (m²), number of rooms, number of spotlights. Formula: area × 120,000 soums + spotlights × 80,000 soums. Result: "Estimated price" and below it a button "Leave a request for an exact price". The numbers are my illustrative example; put them in variables at the top of the code so I can change them.

Illustrative example: an 18 m² room, 5 spotlights. 18 × 120,000 = 2,160,000, 5 × 80,000 = 400,000, total 2,560,000 soums. Check on three simple numbers that Gemini calculates by the formula before you put it on a site.

### 3. Slides and an infographic from a report

Paste an ad or sales report (a table, numbers) into the chat and ask: "Make a 6-slide presentation: slide 1 conclusions, then one slide per section, 3 next steps at the end. Do not change the numbers." Slides can be moved to Google Slides or saved as PDF. For a comparison with other tools see [Presentations with AI: for clients and investors](/en/blog/ai-presentations/).

## Gemini Canvas export: PDF, Docs and code

Export options per the help page:

| What you made | How to export |
|---|---|
| Text document | Export to a new Google Doc; copy |
| Slides | To Google Slides or PDF |
| Python code | Export to Colab |
| Document with LaTeX | PDF (with a preview before download) |
| Any result | Link (g.co/gemini/share) or copy |

So the answer to "gemini canvas to pdf": slides can be saved as PDF directly, and a normal document can be exported to Google Docs first and saved as PDF from there. You copy the page or calculator code and put it on your own hosting: Canvas does not publish a page on your domain.

## Public links: who sees what

Per the help page, when you share by link, anyone with the public link can view and edit the data associated with a shared app. Shared links also open only on gemini.google.com, not in the Gemini mobile app. Users under 18 cannot create from a Canvas doc or copy shared Canvas content.

If you use a work Google Workspace account, ask IT about the sharing policy: in May 2025 Google Workspace Updates reported that business and education accounts could not share Canvas content, and the rules may have changed. So do not paste proposals, customer lists or price terms into Canvas, and do not leave a link open.

## Gemini Canvas, ChatGPT Canvas and Claude Artifacts: table

| Criterion | Gemini Canvas | ChatGPT Canvas | Claude Artifacts |
|---|---|---|---|
| What it creates | Documents, code, web pages, infographics, quizzes, slides | Side window for text and code; React/HTML render in a sandbox | Documents, code, one-page sites, dashboards, small tools |
| Export | Docs, Slides, PDF, Colab, copy | PDF, Markdown, Word; code with the right extension | Publishing and storage on the Artifacts page |
| Sharing | g.co/gemini/share link | Check in your account | Private first, sharing is configurable |
| Limits | Check your current plan | Not available with Pro-series models | Depend on the plan |

More on Claude: [Claude Artifacts and Projects: calculators and team assistants](/en/blog/claude-artifacts-and-projects/). For ChatGPT, check export options and the Pro-model limit in [OpenAI's help article](https://help.openai.com/en/articles/9930697): they change fast.

## From Level Marketing's experience: making a calculator and landing bring leads

Level Marketing is a marketing agency in Tashkent, 3 years old: 25+ specialists, 200+ projects and more than $700,000 of ad budgets managed in Meta ad accounts. The most common mistake we see: the landing is pretty, but a person from an ad does not know what to do next.

If you build a landing or calculator in Canvas, check:

- One main action on the page: leave a request. The calculator result should lead to the same button.
- Reply to a request within 30 minutes. A calculator is ready, but if nobody picks up the phone it does not work.
- In electronics and tools stores, instalments lower the lead cost: across our ad accounts the average lead is about $0.39, and with instalments $0.16–0.47. Show the monthly payment in the calculator: it moves the customer closer to a request.

| Niche | Average lead cost across our ad accounts |
|---|---|
| Electronics and tools stores | about $0.39 |
| Education | about $1.59 |
| Furniture and interior | about $4.39 |

These are averages for lead-form ads, not sales. A practical example: [iComfort case: Instagram and paid ads for an electronics store](/en/blog/case-icomfort/). If you want a prototype reviewed together with ads, leave a request for a [free audit](/en/request/).

## Limits of Gemini Canvas

- No hosting: you publish the page yourself, and connecting a request form to a CRM or Telegram may need a developer.
- Accuracy: Gemini can get numbers, prices and facts wrong; check every figure by hand.
- Design: the result looks like a template; a brand look needs a designer.
- A complex site (payments, accounts, a database) is not a Canvas job.
- Uzbek texts: before publishing, proofread spelling and the letters o‘, g‘. If you need a full app, see the route in [Google AI Studio: what it is and how to use it for business](/en/blog/google-ai-studio-for-business/).

## Conclusion: who Gemini Canvas is for

It is for owners who need a mock-up and a quick prototype, marketers who build presentations from reports, and managers who explain a site idea to a developer. It is not for people expecting a finished, secure site that takes payments.

This week, build one calculator prototype, show it to three people and write down where they stop. To review marketing and the flow of requests together, sign up for Level Marketing's free audit.

## Questions and answers

### What is Gemini Canvas in simple words?

A workspace inside Gemini: next to the chat you create and edit a document, code, web page, infographic, quiz and slides.

### How do I turn on Gemini Canvas?

You pick Canvas in the Gemini app, or Gemini suggests it when the task fits. The exact button position depends on the interface, so look in the app.

### Can I make games in Gemini Canvas?

Because Canvas writes code, simple browser games (a quiz, a memory game) are possible. For business it is a mock-up of a contest that brings leads, but check prize terms and the law separately.

### Is my data safe in Gemini Canvas?

If a link is open, everyone who knows it can see it, and in apps also edit the data. Do not publish confidential material.

## More on this topic

- [How to use Gemini for business: 10 practical tasks](/en/blog/how-to-use-gemini-for-business/)
- [Claude Artifacts and Projects: calculators and team assistants](/en/blog/claude-artifacts-and-projects/)
- [Presentations with AI: for clients and investors](/en/blog/ai-presentations/)
