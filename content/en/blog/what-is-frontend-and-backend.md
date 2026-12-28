---
title: What is frontend and backend: difference and tools
description: What is frontend and backend: the visible and hidden halves of a website. Technologies, a comparison table, full stack and what to ask a developer.
date: 2026-12-25
slug: what-is-frontend-and-backend
type: article
tags: frontend, backend, development, website
key: frontend-va-backend-nima
rubric: biznes
cohort: biz
---

Frontend is the part of a website that people see and click: buttons, forms, text and animations. Backend is what happens behind the scenes: storing data, calculating, checking permissions and answering requests. Compare it to a restaurant, where the frontend is the dining room and menu and the backend is the kitchen and storeroom.

## Frontend vs backend

| Point | Frontend | Backend |
|---|---|---|
| Runs in | browser or app | the [server](/en/blog/what-is-a-server/) |
| Job | look and usability | logic and data |
| Technologies | HTML, CSS, JavaScript, React, Vue | Python, PHP, Node.js, Java, Go |
| Visible | yes | no |
| Example fault | a button out of place | an order not saved |

## What a frontend developer does

They turn a designer's mock-up into a working page, make it display properly on phones and computers, speed it up and validate forms. They talk to both the designer and the backend developer.

## What a backend developer does

They design the [database](/en/blog/what-is-a-database/), write business rules such as prices, discounts and stock, manage user rights and connect payments and the CRM. They usually talk to the frontend through an API; see the article on [API keys](/en/blog/what-is-an-api-key/).

## What is full stack

A full stack developer can work on both halves. That suits small projects and prototypes. Larger products usually want specialists, because one person can rarely keep everything at a high level.

## Example: what sits where in an online shop

Product cards, photos, filter buttons and the basket window are frontend. Checking stock, calculating discounts, confirming payment and passing the order to the warehouse are backend. A finished design mock-up is only a picture of the frontend, so describe both halves in your brief.

## Questions before you order

- Does the site only inform, or does it need orders, accounts and payment?
- Are frontend and backend done by different people or one?
- Who receives the code and admin access?
- Where would a [CMS](/en/blog/what-is-a-cms/) or ready service be enough?
- Who maintains it afterwards?

Illustrative example: a simple landing page hardly needs a backend, since the form connects to a ready service. An online course platform needs accounts, payments and permissions, so the cost differs several times over. For prices see [website cost](/en/blog/website-cost/).

## From Level Marketing's experience: a lead crosses both sides

Level Marketing is a Tashkent agency with more than 200 projects behind it. A visitor from an ad meets the frontend first: did the page open quickly, is the form easy on a phone. Then the backend takes over: was the enquiry saved and did it reach a manager. A fault on either side wipes out the ad money.

Our process has six steps: brief, strategy, content, launch, optimisation and report. A website is one link in that chain, so we advise writing down at the brief stage where an enquiry lands and who receives it. Give that answer to the developer with the task and there will be less rework.

When you accept a site, we advise going beyond the design review: send a real enquiry, confirm it shows up in the CRM or Telegram and try submitting twice. We can check whether your site is ready to take requests in a [free audit](/en/request/).

## What to learn

If you like seeing results quickly, start with frontend: HTML, CSS, then JavaScript. If logic and data attract you, choose backend: one language, SQL and server basics. Git and reading English documentation help in both. Pay and demand depend on experience and stack, so compare current vacancies on job sites.

## Practice: the path of one enquiry

The easiest way to see the difference is to follow one button. A visitor presses Send: the frontend checks the fields and sends a request. The backend checks the phone format again, catches duplicates, writes to the database and notifies a manager. The frontend then shows a thank-you page. At every step an error should produce a clear message.

## Speed depends on both sides

A slow page can be caused on either side. On the frontend it is heavy images, video and unused scripts; on the backend, slow queries or a weak server. Run a speed test first, then ask the developer which part takes the time. Compressing images is often the cheapest win.

## Where security lives

Frontend checks help the user, but real protection belongs in the backend. Anyone can read browser code, so secret keys must not be there. The server has to recheck permissions, prices and payment amounts. Ask your contractor how this is done, and make sure the form is protected from spam.

## A sample specification for one form

The clearest way to divide frontend and backend work is to describe one element in two columns. Copy this illustrative sample for every form and button.

| Situation | Frontend does | Backend does |
|---|---|---|
| Phone left empty | highlights the field | rejects the request |
| Sent correctly | disables the button, shows a thank-you page | saves it and alerts a manager |
| Repeat enquiry | shows the same reply | adds it to the existing record |
| Server not responding | “please try again” message | logs the error |
| Spam | basic check | limits request frequency |

The table pays off twice. A developer estimating time and price sees the hidden work. At handover you test each row, and the argument about who is at fault gets shorter because you can see which promise in which column was broken. Attach the table to the contract.

## Questions and answers

### Can there be a backend without a frontend?

Yes. A Telegram bot or an API service can work with no page of its own.

### Which is harder?

Each has its own difficulties and both take serious study.

### Do no-code tools replace both?

Partly, in simple projects. See [no-code and low-code](/en/blog/what-is-no-code-and-low-code/).

## Conclusion

The frontend is the face the customer sees; the backend does the work. When ordering a site, test both with a trial enquiry.

## More on this topic

- [What is a server: types, jobs and which one a business needs](/en/blog/what-is-a-server/)
- [What is a CMS: types, examples and which to pick](/en/blog/what-is-a-cms/)
- [What is no-code and low-code: differences and tools](/en/blog/what-is-no-code-and-low-code/)
