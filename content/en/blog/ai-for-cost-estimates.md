---
title: AI for cost estimates: 8 prompts and a price check
description: What AI can and cannot do in a renovation cost estimate: work list, quantity formulas, 8 copyable prompts and a worked example in soums for a repair crew in Tashkent.
date: 2026-12-12
slug: ai-for-cost-estimates
type: article
tags: cost estimate, AI, renovation, construction, prompts
key: smeta-uchun-neyroset
rubric: biznes
---

AI for cost estimates is a chat assistant that drafts a list of works and quantities quickly, but it should never set prices. Give it the room dimensions and it lists the work types and lays the formulas out in a table. Take prices only from your own price list, because AI invents them. A foreman or estimator checks the final estimate.

## Which type of AI tool you need for an estimate

An estimate has several steps, and each needs its own tool type. Do not believe promises of a "one-button" estimate: an estimate is a calculation, and calculations belong in a spreadsheet.

| Step | Tool type | What a human still checks |
|---|---|---|
| Work list from a room description | chat assistant | demolition, preparation and waste removal not forgotten |
| Quantities (m², m, pieces) | chat assistant + spreadsheet | dimensions and formulas, door and window subtracted |
| Applying prices | your own price list (a table) | that AI did not write prices itself, only yours |
| Materials and allowance | spreadsheet + agreement with the foreman | consumption rate from the package, waste percentage |
| Offer text for the client | chat assistant | tone, promises, deadlines and payment terms |
| Measuring from a plan or drawing | image-reading model or a person | scale: models often misread dimensions |

We cover spreadsheet work in [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/). The wider renovation picture is in [AI for renovation: room design, estimate and work plan](/en/blog/ai-for-renovation/).

## AI for renovation estimates: what comes out right and what does not

What comes out right: listing work types, putting them in order (demolition, then electrics, then levelling), writing formulas, and producing a "what did I forget" list.

What goes wrong:

- **Price.** The model quotes an "average market" price it made up. It does not know your city, your foreman or your material grade. The estimate looks neat but the numbers come from thin air. The mechanism is explained in [AI hallucinations: why AI invents facts and how to check them](/en/blog/ai-hallucinations/).
- **Arithmetic.** In a long list the assistant can get a sum wrong. So the total is always computed by a spreadsheet formula (SUM), not by the chat.
- **Openings.** It may count wall area without subtracting the door and window, or subtract them twice.
- **Waste.** An allowance for laminate, tiles or wallpaper is either missing or a made-up percentage.
- **Norms.** Building norms and consumption rates change. When you need an exact norm, open the current edition of the document or ask an estimator, and do not rely on "the norm is this" from an AI answer.

One rule: **AI provides quantities and structure; prices and totals come from your spreadsheet.**

## 8 copyable prompts for cost estimates

General writing rules are in [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/). Below are eight templates to copy. Replace the square-bracket parts with your own data.

1. **Work list.** "You are a renovation estimator. Room: bedroom 4 × 3.5 m, ceiling height 2.7 m, old wallpaper, concrete floor. The client wants wall painting, ceiling painting, laminate. List the works in order as a table: work name, unit of measure. Do not write prices."
2. **Quantity formulas.** "For the list above, write the formula for each work's quantity. Dimensions: width 4, length 3.5, height 2.7; door 0.9 × 2.1; window 1.4 × 1.5. Show each step and put the result in the table."
3. **Only my prices.** "Here is my price list (table). Use only these prices in the estimate. If a work is not in the price list, write 'NO PRICE' instead of a price and do not invent anything."
4. **What is missing.** "This estimate is for a full room renovation. List the missing works: demolition, preparation, priming, protection, waste removal, cleaning, transport. List only, no prices."
5. **Materials.** "From the work list, build a materials table: material, unit, consumption rate [I will enter it from the package], and an empty column for the waste percentage."
6. **Sequence.** "Order the works in time: what starts after what, and why. Leave the days column empty; I will fill it after talking to the foreman."
7. **Client offer.** "Turn the estimate below into a short plain-language offer for the client: what is included, what is not, timing, payment stages. Do not change prices. Do not promise deadlines; leave '[deadline]'."
8. **Extra works.** "During the job the client asked for [new work]. Write a short change agreement: what was added, how much time and money it adds (I will supply them), client confirms."

The first answer is usually a draft. Correct it precisely on the second pass: "Put priming on a separate line" or "Add a threshold at the door".

## Quantity calculation: the formula table

Quantities are the cheapest place to make a mistake: one wrong square metre spreads through the whole estimate. Core formulas for a bedroom (4 × 3.5 m, height 2.7 m, one door 0.9 × 2.1, one window 1.4 × 1.5):

| Quantity | Formula | In the example |
|---|---|---|
| Floor (and ceiling) area | width × length | 4 × 3.5 = 14 m² |
| Wall perimeter | 2 × (width + length) | 2 × 7.5 = 15 m |
| Gross wall area | perimeter × height | 15 × 2.7 = 40.5 m² |
| Openings area | door + window | 1.89 + 2.1 = 3.99 m² |
| Net wall area | gross − openings | 40.5 − 3.99 = 36.51 m² |
| Skirting length | perimeter − door width | 15 − 0.9 = 14.1 m |

Note: when painting, some foremen price door and window reveals separately. It depends on the rules in your foreman's price list. Ask the AI "when are openings not subtracted?", but check the answer with your foreman.

## From Level Marketing's experience: what a lead costs in renovation and construction

An estimate starts after a client enquiry, and the client has to be found first. Level Marketing is a marketing agency in Tashkent: 3 years old, more than 200 projects and more than $700,000 of ad budgets managed in Meta accounts. For owners of repair, construction and furniture companies the most useful numbers come from these niches.

Averages across our ad accounts (lead-form ads, through November 2026):

| Niche | Projects | Average cost per lead |
|---|---|---|
| Real estate and construction | more than 10 | $2.02 (whole country $1.29, regions $2.75) |
| Furniture and interior | more than 20 | $4.39 |

Interior design gives the most expensive leads on this list, ready furniture and mattresses run $0.2–3, and a message to Direct costs about $1.2. These are ad numbers, not sales. The rules that follow for an estimator:

- **Build the lead cost into the estimate margin.** Illustrative example: an interior lead costs $4.39; of 5 leads one asks for an estimate, and of 3 estimates one becomes a contract. Advertising per contract is then 4.39 × 5 × 3 ≈ $66. The faster and more accurate your estimate, the better the second step works.
- **Reply speed beats a pretty estimate.** We answer a lead within 30 minutes: the client writes to several crews and the first to reply leads the conversation. If AI produces a draft in minutes, speed becomes your edge.
- **Regions cost more.** In real estate and construction the regional lead price ($2.75) is above the country-wide average ($1.29), so losing any estimate request there hurts more.

Our public work in real estate: [Global Avenue case: 100 apartments sold in 6 months](/en/blog/case-global-avenue/). To go through the flow of enquiries in your repair or furniture business together, [leave a request for a free audit](/en/request/).

## Worked example: a bedroom estimate (illustrative prices)

The prices below are an **illustrative example**; replace them with your own price list. Quantities come from the formulas above.

| Work | Quantity | Price, soums | Total, soums |
|---|---|---|---|
| Walls: preparation and painting | 36.5 m² | 45,000 | 1,642,500 |
| Ceiling painting | 14 m² | 40,000 | 560,000 |
| Laminate laying (labour) | 14 m² | 30,000 | 420,000 |
| Laminate (material, +10% waste) | 15.4 m² | 150,000 | 2,310,000 |
| Skirting (material and fitting) | 15 m | 35,000 | 525,000 |
| **Subtotal** | | | **5,457,500** |
| Contingency reserve 10% | | | 545,750 |
| **Total** | | | **6,003,250** |

Time (illustrative): by hand, the work list, quantities and table take about 2 hours; with AI, the draft and table take 25–30 minutes including checks. Saving 1.5 hours on one estimate is barely noticeable, but at 10 requests a week it is 15 hours. The price column still comes from your own price list.

## Estimate and commercial offer: how to connect them

The estimate is an internal document: works, quantities, prices. The client gets an offer: what is included, what is not, how much, when and how to pay. AI helps with the second: turn the estimate into offer text as in prompt 7. We covered the offer structure in [Commercial proposals with AI: a prompt template and checks](/en/blog/ai-commercial-proposal/). For construction companies, reports and control are in [AI in construction: estimates, site reports and offers](/en/blog/ai-in-construction/).

A furniture order is calculated the same way: dimensions, material, hardware, labour. Furniture owners will find price-calculation ideas in [AI for a furniture business: room visuals, quotes, catalogue](/en/blog/ai-for-furniture-business/).

## Privacy: keep client data out of the chat

For an estimate the AI does not need an address, phone number or name. A room description and dimensions are enough. Do not upload a copy of the client's passport, the contract, the full address or personal data from drawings. How data is handled on different plans is in [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/). Your price list is a trade secret: check the plan's rules before uploading it to a general chat.

## When you need an estimator or a specialist

An AI draft is not enough when:

- it is a tender or a state order that requires an estimate in an official form;
- the job touches load-bearing walls, re-planning, electrics, gas or water systems;
- the object is large (a whole house, commercial premises), where a one-percent error is a big sum;
- the estimate will be a document in a dispute with a client.

In these cases AI stays a helper, and a specialist confirms the calculation and signs it.

## Questions and answers

### Can AI write a cost estimate completely on its own?

The work list and a draft of quantities, yes. Prices and the final sum, no. Prices must come from your price list, the sum from a spreadsheet formula, and the check from a foreman.

### Which AI is best for cost estimates?

No single name can be given: tools change every month. The tool type matters: a chat assistant for text and a spreadsheet for calculation. Test the chosen tool on 2–3 real rooms to see how well it understands descriptions in Russian and Uzbek.

### Can AI take dimensions from a drawing or a photo of a room?

Some models can "see" an image, but they often misjudge scale. Take dimensions with a laser measure and type them in.

### Can I update estimate prices through AI?

Only from the prices you supply yourself. Update your price list once a month and say: "Use only this table".

## Conclusion

AI speeds up the part of an estimate that eats time: the list, the formulas, the offer text. Prices and totals stay with you. If a repair, construction or furniture business lacks a steady flow of enquiries, Level Marketing will review your ads and leads in a free audit: [/en/request/](/en/request/).

## More on this topic

- [AI for renovation: room design, estimate and work plan](/en/blog/ai-for-renovation/)
- [AI in construction: estimates, site reports and offers](/en/blog/ai-in-construction/)
- [Commercial proposals with AI: a prompt template and checks](/en/blog/ai-commercial-proposal/)
