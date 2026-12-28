---
title: AI for technical drawings: what it can and can't do, liability
description: AI for technical drawings: concept from a sketch, cutting lists and briefs, and what AI does not do. Prompts for furniture and construction, plus a human-check table.
date: 2026-12-11
slug: ai-for-technical-drawings
type: article
tags: drawings, AI, furniture, AutoCAD, artificial intelligence
key: chizma-uchun-neyroset
rubric: biznes
---

AI for technical drawings is a helper that paints a concept from a sketch, puts a list of dimensions into a table and writes the text of a technical brief. It does not turn a photo into a finished, dimensioned drawing that meets standards. The signature and the liability for a drawing always stay with the engineer or designer.

## What AI can do for drawing work

AI helps with three parts of drawing work: ideas, documents and checking calculations. What it cannot do reliably is draw the drawing itself, meaning dimension chains, sections and cut-aways.

| Task | Tool type | Result | What a human checks |
|---|---|---|---|
| Concept from a hand sketch | Image model | A picture to show the client | Dimensions and proportions are not official |
| Cutting list from a list of sizes | Chat assistant | A tidy table: name, length, width, quantity | Every number, which side gets edge banding |
| Brief for a draughtsman | Chat assistant | A structured brief | Completeness, standards requirements |
| Layout options (in text) | Chat assistant | 3–4 ideas with pros | Walls, utilities, regulations |
| Checking a calculation | Chat assistant + spreadsheet | Finds illogical spots | You compute the result |
| Assistants inside CAD | The CAD software's own features | Command search, repetitive tasks | The vendor's current documentation |

We do not list the AI features of CAD programs by name: they change often and depend on version and plan. Whether a feature exists in your version, check on the vendor's official help page.

## Can AI make a drawing from a photo

AI does not turn a photo into a finished drawing to standards. An image model produces a picture "that looks like a drawing": the lines are neat, but the dimensions are invented, the labels are meaningless and the sections do not match.

The reason is simple: an image model builds a picture from pixels and does not "understand" geometry or dimension chains. The result looks like a drawing but you cannot build from it. This is AI hallucination appearing in an image; more in [AI hallucinations: why AI invents facts and how to check them](/en/blog/ai-hallucinations/).

What a photo does give you: a general description of the room, ideas for a materials list, a list of questions for the person who measures. The working drawing is made after measuring.

## AI for drawings in AutoCAD: what is ready and what is not

"AI for AutoCAD" is understood in two ways. The first is the program's own assistant (finding commands, repetitive operations). The second is an outside chat assistant that writes a script or a sequence of commands.

In the second case be careful: a chat assistant can invent a command name that does not exist. Test the script first on a copy, in a separate file. Do not apply it straight to the original drawing.

## AI for drawings: 5 copyable prompts

Write them into a chat assistant, replacing the parts in square brackets. Rules for writing prompts: [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/).

**1. Cutting list.**
"Below are the part sizes of a [kitchen cabinet] (mm): [list]. Build a table: name, length, width, quantity, sides for edge banding. Do not calculate the area yourself, I will do it in a spreadsheet. If you see an illogical size or a missing part, write it as a separate question."
Check: compare every number with the list by hand.

**2. Brief for a draughtsman.**
"I am a [furniture manufacturer]. Write a technical brief for a draughtsman: object [type], dimensions [list], material [type], required views [front, side, section], output format [PDF, DWG]. Mark unclear points as 'needs clarification'."
Check: read the brief together with the draughtsman.

**3. Concept from a sketch.**
"Based on the attached hand sketch show a [kitchen]: [white fronts, wooden worktop], natural light, 3/4 angle. This is only an idea, the dimensions are not official. Do not add any text."
Check: tell the client it is "a concept, not a dimensioned drawing".

**4. Checking a calculation.**
"Here is a chain of dimensions along a wall: [A, B, C ... mm]. Total length [total] mm. If the sum does not match, say where the error might be. Do not tell me it is 'correct' yourself."
Check: verify the sum in a spreadsheet.

**5. Explaining to the client.**
"Describe the sketch below for the client in 5 plain sentences: what changed, what did not, which dimension is still unconfirmed. Keep technical terms to a minimum."
Check: mark the "unconfirmed" dimensions yourself.

## Free online AI for drawings: what to look at

Free online options exist, but use them with checks. When choosing, ask three questions:

- where does the service store your images and sizes, and for how long;
- is it confidential to upload your drawing (a client's site);
- in what format do you get the result (PDF, DWG, DXF, image).

A client's drawing and the site address are commercial information. Before uploading them to an outside service, read [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/). Check the service's terms on its official page; this article reflects the situation as of December 2026.

## From Level Marketing's experience: made-to-order production and selling with a drawing

Level Marketing is a marketing agency in Tashkent: 3 years in business, 25+ specialists, more than 200 projects and more than $700 000 of ad budgets managed in Meta accounts. In furniture and interiors we have more than 20 projects.

Average figures across our ad accounts:

| Area | Lead-form spend | Leads | Average cost per lead |
|---|---|---|---|
| Furniture and interior | ≈ $20 000 | ≈ 4 600 | $4.39 |
| B2B and production | ≈ $37 000 | ≈ 20 000 | $1.89 |

These are ad numbers, not sales. In furniture and interiors a lead is expensive, and interior design is the most expensive part. The practical conclusion: every lead costs money, so answering it fast and to the point matters. We have a rule of replying to a lead within 30 minutes, and in made-to-order production a sketch or concept shown quickly can bring a sale back to life. This is where AI helps: it prepares a concept fast, while the exact drawing is made by a specialist. We advise labelling such a sketch as a "concept" and saying straight away when the dimensioned drawing will be ready: the client sees they were heard and does not mistake the picture for a finished design.

In B2B production a call button often works better than a form. In our own CRM an AI assistant checks the quality of sales calls and reminds the team about leads with no call, so automation also exists to avoid losing leads.

We wrote about where to put AI in a furniture business in [AI for a furniture business: room visuals, quotes, catalogue](/en/blog/ai-for-furniture-business/). If you want to analyse your business's lead flow, [leave a request for a free audit](/en/request/).

## Worked example: a kitchen cutting list (illustrative example)

Illustrative example: a furniture maker prepares a table for a kitchen of 9 cabinets. There are 46 parts.

| Step | By hand | With AI |
|---|---|---|
| Putting the list into a table | 40 minutes | 8 minutes |
| Checking every number | 20 minutes | 25 minutes |
| Area and sheet count (spreadsheet) | 15 minutes | 15 minutes |
| **Total** | **75 minutes** | **48 minutes** |

The saving is small: most of the work is in checking. Calculation is not handed to AI either. For example, the area of 6 panels of 600×720 mm: 0.6 × 0.72 × 6 = 2.592 m². Total area 14.2 m², waste 15%: 14.2 × 1.15 = 16.33 m². If a board is 2800×2070 mm (5.796 m²), then 16.33 / 5.796 ≈ 2.82, which means 3 sheets. Do this calculation in a spreadsheet with a formula and do not trust a chat assistant with it: it can make mistakes in multiplication.

## Engineer and designer liability

A drawing is a document. Whoever signs it is responsible. AI does not take liability.

- Decisions on load-bearing structures, electrical and water systems belong only to a specialist.
- The engineer decides which standard or norm applies; check the rules in force in the national legislation database [lex.uz](https://lex.uz) and in the client's requirements.
- A separate task table for engineers is in [AI for engineers: 6 tasks, prompts and a human-check table](/en/blog/ai-for-engineers/), and concepts and limits for architects in [AI for architects: concepts, moodboards and limits](/en/blog/ai-for-architects/).

## AI for a cost estimator

For an estimator, AI organises the bill of quantities, drafts clarification requests and builds the report. It does not "know" unit prices: you take prices and the regulatory base from an official source. On estimates and reports in construction see [AI in construction: estimates, site reports and offers](/en/blog/ai-in-construction/).

## What not to hand to AI

- The final price and warranty terms.
- Decisions on load-bearing elements and safety.
- A client's personal data and the site address, into a public service.
- The final drawing that carries a signature.

A general list is in [What not to delegate to AI: 7 costly business mistakes](/en/blog/what-not-to-delegate-to-ai/). For interior ideas see [AI for interior design: concepts from a photo or floor plan](/en/blog/ai-for-interior-design/).

## When you need an engineer or a designer

| Situation | What you need |
|---|---|
| Showing an idea to a client | AI is enough |
| Cutting and production | A craftsman checks, AI builds the table |
| Official document, permit | An engineer or a design organisation |
| Load-bearing structure | Only an engineer |
| Reconfiguring a space | A designer and the relevant permit |

## Start plan

1. Pick one repetitive task (for example, a cutting list).
2. Test the prompt on 3 past orders and compare the result by hand.
3. Keep a log of where time was saved.
4. Give the team the check table: who checks what and when.
5. Set a rule not to upload client data.

## Questions and answers

### Can AI draw a technical drawing?

It draws a picture that looks like a drawing, but it does not produce a working, dimensioned drawing to standards. Where it helps: concepts, tables, briefs and checking calculations.

### Can AI get dimensions from a photo?

A photo can give an approximate idea, but exact dimensions need a laser or tape measurement. Do not start production on dimensions taken from a photo.

### Is free AI enough for drawings?

For concepts and text tasks it often is. Do not upload drawings of confidential sites to a free, unknown service, and read its terms.

### Will AI replace the engineer?

No, it speeds up part of the tasks. The signature, liability and decisions on load-bearing structures stay with a human.

## Conclusion

AI for drawings speeds up ideas, tables and documents, but it does not take on the working drawing or the liability. If every number is checked by hand, the benefit is real. If you want ideas on increasing the lead flow of a furniture or construction business, [leave a request](/en/request/) for Level Marketing's free audit.

## More on this topic

- [AI for a furniture business: room visuals, quotes, catalogue](/en/blog/ai-for-furniture-business/)
- [AI for engineers: 6 tasks, prompts and a human-check table](/en/blog/ai-for-engineers/)
- [AI for architects: concepts, moodboards and limits](/en/blog/ai-for-architects/)
