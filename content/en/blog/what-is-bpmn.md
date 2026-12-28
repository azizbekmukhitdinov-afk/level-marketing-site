---
title: What is BPMN? Symbols, an example and how to draw one
description: What BPMN is, what the core symbols mean and how to draw a diagram, with an online order example, a symbol table and a short checking routine for businesses.
date: 2026-12-25
slug: what-is-bpmn
type: article
tags: BPMN, business process, diagram, automation, analysis
key: bpmn-nima
rubric: biznes
cohort: biz
---

BPMN stands for Business Process Model and Notation, an international standard for drawing business processes as diagrams. Circles represent events, rounded rectangles are tasks and diamonds are decision points. Owners, managers and developers can read the same diagram in the same way, so it works for both discussion and automation.

## Who maintains the BPMN standard

The standard is maintained by the Object Management Group (OMG). As of December 2026, the current OMG version is 2.0.2, published on the [official BPMN page](https://www.omg.org/spec/BPMN/). The international standard [ISO/IEC 19510:2013](https://www.iso.org/standard/62652.html) corresponds to version 2.0.1. For a small business the difference hardly matters, since the basic elements are the same.

## BPMN symbols

Eight symbols are enough to begin. Learn the others when you need them.

| Element | Appearance | Meaning |
|---|---|---|
| Start event | Thin circle | What triggers the process |
| Intermediate event | Double circle | Waiting, message, timer |
| End event | Thick circle | Result |
| Task | Rounded rectangle | One piece of work |
| Exclusive gateway | Diamond (X) | Only one path is taken |
| Parallel gateway | Diamond (+) | Paths run at the same time |
| Sequence flow | Solid arrow | Order of steps |
| Pool and lanes | Large frame and rows | Participant and roles |

One rule matters a lot: sequence flow stays inside a single pool. Communication between a customer and a shop is shown with a dashed message flow.

## BPMN example: an online order

Below is an illustrative clothing shop process written as text. The lanes are manager, warehouse worker and courier.

1. Start: an order arrives in Telegram (message event).
2. The manager confirms size and address.
3. Gateway (X): is the item in stock? If not, offer a substitute; if the customer declines, the process ends.
4. Gateway (+): the warehouse packs while the manager sends a payment link.
5. Joining gateway (+): wait for both branches.
6. The courier delivers.
7. End: order handed over.

Place these lines into lanes and you have a finished BPMN diagram that shows at once who is waiting for whom.

## Why a business needs a BPMN diagram

A diagram reveals gaps that hide in long text: a case nobody handles, a step without an owner, data typed twice. It is easy to miss these in a written procedure, while an arrow leading nowhere is visible at once.

The benefit shows up in three places. A new employee understands the work faster. A developer building a CRM flow or bot gets a clearer brief. A manager can see which steps a change will affect before making it. Start with a process that repeats often, involves two or more people and is costly when it fails.

## From Level Marketing's experience: where a diagram saves money

We are Level Marketing, a Tashkent agency that is three years old, with more than 200 projects behind us. In marketing, the first thing worth drawing is the route of a lead from an ad. It usually has two participants: the team running ads and the sales team receiving enquiries. In BPMN terms that is two lanes, and the handover between them is the fragile spot.

Lead cost varies sharply by niche. Across our ad accounts, the average lead-form lead costs $1.59 in education, $4.39 in furniture and interiors, and $1.89 in B2B and production. These are advertising figures, not sales. Every unanswered lead is money spent for nothing, so we advise adding a timer event such as “no reply within 30 minutes” to the diagram.

In B2B a call button often works better than a form, which means the start event on your diagram will differ as well. To walk through your own lead route with us, [request a free audit](/en/request/).

## How to draw a BPMN diagram

Start by deciding where one particular process begins and where it ends.

1. Write down the start and end events.
2. Separate the participants into lanes.
3. Draw the main successful path.
4. Add rejections and delays.
5. Name tasks as verb plus object, for example “send invoice”.
6. Ask the person who does the work to read it.

If the diagram does not fit on one screen, group parts into sub-processes. You can use bpmn.io, Lucidchart or a similar editor; we have a separate article on [Lucidchart](/en/blog/lucidchart-for-business/).

## BPMN versus an ordinary flowchart

A flowchart can be drawn freely, while BPMN has strict rules. It marks events, roles and message exchange separately, and some systems can execute the diagram directly. For work done by one or two people a [plain process description](/en/blog/what-is-a-business-process/) is enough. When handovers between departments multiply, BPMN pays for itself.

## A checklist for reviewing a diagram

Before handing the diagram to the team, go through these questions.

| Check | What you should see |
|---|---|
| Is there a start event? | It is clear what triggers the process |
| Does every path reach an end? | No hanging arrows |
| Are gateway exits labelled? | “Yes” and “no” are written |
| Are tasks named with verbs? | “Confirm”, “send” |
| Does each lane have an owner? | A role is named |

Then take one real order and trace it with your finger. Wherever someone says “we actually do it differently”, fix the diagram. Add a date and an author, or people will work from an old copy.

## Where to start

For a first diagram choose a small, familiar process: a product return, onboarding a new employee or confirming a payment. It rarely has more than ten steps and can be drawn during a one-hour talk.

## Questions and answers

### Do I need to code to learn BPMN?

No. Reading and drawing the basic elements requires no technical background.

### Who uses BPMN?

Business analysts, project managers, automation specialists and managers who want to put order into operations.

### What are the most common mistakes?

Squeezing every exception into one diagram, forgetting the end event and drawing sequence flow between two pools.

### Can I draw it on paper?

Yes. For a first draft, a whiteboard or a sheet of paper is often better: the team argues and corrects quickly, and you move the result into an editor later.

## Conclusion

BPMN is a way to show a process so that everyone reads it the same way. Begin with eight elements and one real task. If you suspect losses between enquiry and sale, a free audit can help.

## More on this topic

- [What is a business process? Types, example and template](/en/blog/what-is-a-business-process/)
- [AI for business processes: from voice to a flowchart](/en/blog/ai-for-business-processes/)
- [Lucidchart explained: process maps, free plan and Lucid AI](/en/blog/lucidchart-for-business/)
