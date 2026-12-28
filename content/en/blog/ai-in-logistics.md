---
title: AI in logistics: 6 tasks and ready-to-use prompts
description: What AI really does in a freight or forwarding company: quotes, document checks, load tables, status updates. Prompts, a cost example and a 2-week start plan.
date: 2026-12-10
slug: ai-in-logistics
type: article
tags: ai in logistics, logistics, freight, prompts, automation
key: logistikada-suniy-intellekt
rubric: biznes
---

AI in logistics is an assistant that takes routine work off a dispatcher or freight forwarder: replies, quotes, document comparison and tables. It does not drive a truck or set your tariff. It drafts the text and the table, and a person checks the numbers and documents and makes the call.

## How AI is used in logistics: where it pays and where it is hype

Large carriers use AI for demand forecasting, warehouse robots and dynamic routing. That needs years of data, a dedicated system and developers. It is not the starting point for a small or mid-sized company in Uzbekistan.

For a small haulage or forwarding firm the real gain is elsewhere: in daily repetitive work. A dispatcher answers the same questions dozens of times: "How much for 20 tonnes from Tashkent to Samarkand?", "Where is my cargo?", "Which documents do I need?". That is the part AI speeds up most.

The table shows the task, the type of tool and what a person still checks.

| Task | Tool type | What a human checks |
|---|---|---|
| Reply to a request and quote | Chat assistant | Price, lead time, cargo type |
| Cargo status for the client | Chat assistant + template | The real status and time |
| Finding mismatches in documents | Chat assistant (file upload) | Originals, signatures, customs codes |
| Trip and load plan | Spreadsheet + AI | Vehicle capacity, driver rest rules |
| Summary of a call or voice note | Transcription | Figures and agreements |
| Replies in three languages | Translation/chat | Terms, Incoterms |

## Task 1: replying to requests and writing quotes

A client writes: "Andijan to Tashkent, 3 tonnes of furniture". The dispatcher has to give a price, a date and terms. AI assembles them into a tidy offer, and you insert the number.

Prompt: "You are a dispatcher at a logistics company. Client request: [text]. Using the data below, write a short offer: route [..], cargo [..], price [..] UZS, loading date [..]. Do not invent the price; write [price] in its place. Business tone, at most 5 sentences."

The main rule: never ask AI to calculate the price. Take it from your own tariff sheet; AI only formats the text. More on templates: [commercial proposals with AI](/en/blog/ai-commercial-proposal/).

## Task 2: cargo status messages

The client's most common question is "where is my cargo?". The driver sends a voice note from the road and the dispatcher turns it into a clear message.

Prompt: "Turn the driver's voice message into a two-sentence message for the client. Use only the facts in the text: [text]. Do not add an estimated arrival time." A transcription tool does the voice-to-text step; test Uzbek quality on 10 messages first.

## Task 3: checking documents

Invoice, CMR, packing list: if the data in the three documents does not match, the shipment is delayed at the border. AI can compare the texts and list differences: weight, number of packages, sender and consignee names.

Prompt: "Below are the texts of three documents. Show in a table any differences in sender, consignee, goods description, gross and net weight, number of packages. If there are none, write: no differences. Do not guess."

AI is only a second pair of eyes here. For customs rules, codes and duties use an official source such as [customs.uz](https://customs.uz). Never use an AI answer about a tariff code or rate unchecked; such errors are explained in [AI hallucinations](/en/blog/ai-hallucinations/). Before uploading documents, read [AI and data privacy](/en/blog/ai-data-privacy/).

## Task 4: load and trip planning

Tomorrow there are 14 orders and 6 vehicles. Put the table into Excel or Google Sheets and ask AI to group them: combine loads going the same way and flag where capacity is exceeded.

Prompt: "The table lists orders: address, weight, volume, deadline. Vehicles: 20 t and 82 m³. Assign orders to vehicles, show total weight and volume per vehicle and flag any overload. Ignore driver working hours; I will check that." On formulas: [AI for Excel and Google Sheets](/en/blog/ai-for-spreadsheets/).

If you need genuine optimisation, ready services exist. For example, the Route Optimization API in Google Maps Platform builds plans for several vehicles and stops with time windows and capacity limits ([official description](https://developers.google.com/maps/documentation/route-optimization/overview)). Connecting it is a developer's job, so start with the spreadsheet.

## Task 5: call summaries

A dispatcher agrees a price and a date by phone, and later the client says "I never asked for that". Recording the call (after telling the client) and a short summary reduce such disputes. Related: [AI call analysis](/en/blog/ai-call-analysis/).

## Task 6: replies in three languages

Partners write in Uzbek, Russian and English. AI translates, but Incoterms (FCA, DAP and so on) and freight terms must stay as in your glossary. Add to the prompt: "Do not change these terms: ...". More: [AI translation for business](/en/blog/ai-translation-for-business/).

## From Level Marketing's experience: logistics and finding B2B clients

We are a marketing agency in Tashkent, three years old, with more than 200 projects and more than $700,000 of ad budgets managed in Meta. Logistics is not a separate niche in our portfolio, but we have run 10+ B2B and production projects, and that experience carries over.

Averages across our ad accounts (lead-form ads, all periods to November 2026; these are ad numbers, not sales):

| Segment | Ad spend | Leads | Average cost per lead |
|---|---|---|---|
| B2B and production | ≈ $37,000 | ≈ 20,000 | $1.89 |
| of which Tashkent | — | — | $2.18 |
| of which the regions | — | — | $1.33 |

The practical lesson: in B2B a "call" button often beats a form. Logistics is the same: a person with cargo wants a price fast. So the rule we follow ourselves, answer a lead within 30 minutes, is worth backing with AI reply templates.

Two more facts. We transcribed about 3,000 of our own ad videos and compared hook rate and hold rate with lead cost. The takeaway: AI speeds up the analysis, but customer response shows what actually works. And the AI assistant in our CRM checks the quality of sales calls and reminds the team about leads with no call. In logistics the costliest loss is the request nobody answered.

A public case on wholesale B2B sales: [TEH case: a power tools wholesaler goes online](/en/blog/case-teh-power-tools/). How to build a client flow for your company is something we go through in a [free audit](/en/request/).

## Illustrative example: 40 requests and dispatcher time

A company gets 40 requests a day. Today each reply takes 12 minutes: read, set the price, write, translate. With AI the text and translation are ready at once, and the dispatcher inserts the number and reads it through: about 5 minutes.

- Time saved: 40 × 7 minutes = 280 minutes, about 4.7 hours a day.
- At an illustrative 25,000 UZS per dispatcher hour: 4.7 × 25,000 ≈ 117,000 UZS a day.
- Over 22 working days: about 2.6 million UZS, or roughly 100 hours a month.

This is an illustrative example; your figures will differ. The main gain is speed, not hours: a client asks several firms for a price, and the one who answers first usually gets the conversation.

## What not to give to AI

- **The final price and tariff.** AI does not know your costs for fuel, road and waiting time. The price comes only from your sheet.
- **Customs codes, rates and rules.** Official site only.
- **Dangerous goods and certificates.** A specialist decides.
- **Personal data of clients and drivers.** Do not paste passports, phone numbers or plate numbers into public services; replace them with "Client A".
- **Guesses about arrival.** Do not promise "tomorrow"; send only confirmed information.

The general list: [what not to delegate to AI](/en/blog/what-not-to-delegate-to-ai/). Put the team rules on paper with a [company AI policy](/en/blog/company-ai-policy/) template.

## AI agents in logistics: ready or not yet?

An AI agent is a program that answers the client itself and enters data into a system. It is promising for logistics, but the risk is high: a wrong price or promise costs money. Start in "draft" mode that a person approves. More: [AI agents for business](/en/blog/ai-agent-for-business/). For taking requests through a messenger: [collecting leads with a Telegram bot](/en/blog/telegram-bot-for-leads/).

## A 2-week start plan

| Day | What to do |
|---|---|
| 1–2 | List the 10 most frequent client questions |
| 3–4 | Build quote and status templates with AI |
| 5–7 | One dispatcher tries them and times the work |
| 8–9 | Test document comparison on 10 old sets |
| 10–11 | Try a draft load plan from the table |
| 12–14 | Count the effect, write the rules, train the team |

For prompts, [how to write prompts](/en/blog/how-to-write-prompts/) and [how to use ChatGPT for business](/en/blog/how-to-use-chatgpt-for-business/) are enough.

## Questions and answers

### Which task should AI in logistics start with?

Reply templates for requests and cargo status messages. They are safe, and the effect shows within the first week.

### Can AI plan a route by itself?

For a small table it gives a draft allocation, but a person checks driver hours, road conditions and vehicle limits. Large volumes need a dedicated routing service.

### Will AI replace a dispatcher?

No. It cuts text and table work, but agreements with clients, emergencies and responsibility stay with the dispatcher.

### Is it safe to upload client documents to AI?

Only without personal data and only in a service your company rules allow. Do not send passports, price contracts or bank details to public services.

## Conclusion

AI in logistics is not about robots; it is about a fast reply and a mistake caught in a document. Start with one task, time it, and always set the price yourself. To grow your client flow with ads and tidier lead handling, ask for Level Marketing's free audit.

## More on this topic

- [Commercial proposals with AI: a prompt template and checks](/en/blog/ai-commercial-proposal/)
- [Finding B2B clients: 9 channels for reaching companies](/en/blog/finding-b2b-clients/)
- [AI agents for business: what they are and how they work](/en/blog/ai-agent-for-business/)
