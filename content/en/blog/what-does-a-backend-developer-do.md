---
title: What does a backend developer do? APIs and databases
description: What a back-end developer does: server logic, databases, an API example, a security checklist, how it differs from front-end work and how to order it.
date: 2026-12-25
slug: what-does-a-backend-developer-do
type: article
tags: back-end developer, server, database, careers
key: backend-dasturchi-kim
rubric: biznes
cohort: biz
---

A back-end developer is the specialist who builds the invisible part of a website or app: server logic, the database, payments, accounts and links to other services. What gets saved after a button press, who is allowed in and what answer returns are all decided on the back end. They are responsible for reliability and security.

## What a back-end developer does

Core tasks:

- design the database structure;
- write APIs, the link between app and server;
- handle registration, roles and permissions;
- connect payments, SMS and CRM;
- backups and error logs;
- keep things working as load grows.

## An API example

An API is the agreed way programs talk to each other. An illustrative case: an app sends a new enquiry to the server.

| Step | What happens |
|---|---|
| Request | the app sends name and phone |
| Check | the server verifies the fields |
| Save | the enquiry is written to the database |
| Notify | the owner gets an alert |
| Reply | the app receives "accepted" |

Describe in advance what the user sees if any step fails. On connecting services see [AI APIs for business](/en/blog/ai-api-for-business/).

## A simple database example

An illustrative case: a lead system might have three tables.

| Table | Fields | Purpose |
|---|---|---|
| Customers | name, phone, source | each person recorded once |
| Leads | customer, date, status, owner | history of requests |
| Calls | lead, time, outcome | what was discussed |

If phone numbers are stored in one format, repeat customers do not split in two. Agree statuses in advance: new, contacted, meeting, paid, lost. A status typed as free text cannot be counted later.

## From Level Marketing's experience: not losing an enquiry is back-end work
Our three-year-old Tashkent agency has more than 25 specialists and over 200 projects. Our CRM has an AI assistant that checks call quality and reminds the team about leads with no call. Behind it is a simple requirement: the enquiry is stored, it has an owner, and a reminder fires if status does not change. We advise putting these three conditions in the developer brief. We answer leads within 30 minutes, and such a rule can appear in software as a reminder. To check that ad enquiries reach your system correctly, [book a free audit](/en/request/).

One more tip: fill the source field automatically the moment a lead arrives, because it is hard to recover by hand afterwards.

## A security checklist

| Question | Expected answer |
|---|---|
| How are passwords stored | hashed, never plain text |
| Who sees what | limited by role |
| Backups | regular, restore tested |
| Error messages | no secrets exposed |
| Access keys | not left open in code |

A non-technical client can ask these too. Check personal data requirements with a specialist.

## Difference from the front end

| Aspect | Back end | Front end |
|---|---|---|
| Visible | no | yes |
| Runs on | server | browser |
| Risk | data leak | awkwardness |

The interface side is covered in [what a front-end developer does](/en/blog/what-does-a-frontend-developer-do/).

## How to learn

One language (Python, JavaScript, Java, PHP or Go), SQL, HTTP basics and Git. Write a small program that stores enquiries: add, list, delete, then registration. Make a habit of logging each error.

## Ordering and pay

State user roles, data types, services to connect and expected load in the brief. Agree ownership of code, database and server accounts. Pay depends on experience, technology and complexity; compare vacancies. Ask a candidate what broke on their last project and how they fixed it, which shows experience well.

## After launch

The back end is never finished once. Server updates, library security, database size and changes in payment services need watching, so put support period, response time and price in the contract. Agree who reports errors and how, and ask for documentation of the structure, integrations and restore steps.

## Being ready for failure

What does the business do if the server is down for a day? The answer belongs in the brief. A minimum plan: daily backups stored elsewhere; restores tested now and then; errors reported to the developer automatically; if a payment or SMS service does not reply, the lead is kept and sent again.

Plan for load too: a promotion day can bring several times the usual number of requests. Ask the developer to run a test before the campaign and look at the result. Rotate access keys when someone leaves.

## Questions for a candidate

Even a non-technical client can ask: have you built a similar system and is it running; how and where do you back up the database; what happens if the payment service does not reply; whose name are our accounts opened in; what will another developer read to carry on if you leave.

Expect concrete examples, not "everything is secure". Write the answers into the contract. As a small test, ask for an API that accepts a lead and lists them: it shows whether the code is clear and errors are handled.

## Questions and answers

### Does a back-end developer design the site?

Usually not; that is front-end and design work.

### Why is an API needed?

It lets sites, apps and other services exchange data.

### Does a small site need a back end?

A form service may be enough; accounts, payments and complex logic need one.

## Conclusion

A back-end developer guards data and logic. Write roles, integrations and security questions in the brief. We can check the enquiry path in a [free audit](/en/request/).

## More on this topic

- [What does a front-end developer do: tasks, tools and checks](/en/blog/what-does-a-frontend-developer-do/)
- [What does a software developer do: tracks and how to hire](/en/blog/what-does-a-software-developer-do/)
- [Using AI through an API: tokens, integrations and cost control](/en/blog/ai-api-for-business/)
