---
title: What is ERP: modules, ERP vs CRM and a requirements list
description: What ERP is in plain words: modules, ERP vs CRM vs accounting software, when it pays off in soums, a 12-week rollout plan and a 12-point requirements template.
date: 2026-12-06
slug: what-is-erp
type: article
tags: ERP, CRM, automation, inventory, business processes
key: erp-nima
rubric: sotuv
---

ERP is software that runs a company's sales, purchasing, warehouse, production, finance and staff records in one shared database. The letters stand for Enterprise Resource Planning. An order is entered once, and every department immediately sees the same figures: stock, customer debts and profit.

## What an ERP system is and how it works

An ERP system is a set of modules on top of a common database: each department works in its own window, but the data sits in one place. The term was [coined by Gartner in the 1990s](https://www.ibm.com/think/topics/enterprise-resource-planning).

Here is the path of one order in a furniture workshop:

1. The manager enters "4 chairs, Samarkand, 12 December".
2. The system reserves 2 finished chairs in stock for that customer.
3. The workshop gets a job for the other 2, and the buyer gets a warning that fabric is short.
4. The storekeeper packs the order and the invoice is prepared.
5. Payment arrives and the customer's debt is closed.
6. The owner sees how much profit the order left.

In a workshop run on spreadsheets, those steps are copied by hand five times, with a chance of error each time.

## ERP modules

Modules are the parts of the system that match departments. You don't have to take them all; a small company usually starts with three.

| Module | What it solves | Who uses it | When to connect |
|---|---|---|---|
| Sales | Orders, prices, discounts, customer limits | Managers | Stage 1 |
| Warehouse | Stock, reservations, stocktaking | Storekeeper | Stage 1 |
| Purchasing | Supplier orders, lead times | Buyer | Stage 1 |
| Finance | Payments, debts, profit, cash flow | Accountant, owner | Stage 2 |
| Production | Recipes, jobs, unit cost | Workshop head | Stage 2 |
| HR | Timesheets, pay, leave | HR | Stage 3 |
| CRM | Enquiries and contact history | Sales team | If you have no separate CRM |

## ERP vs CRM: the difference

The difference is simple: a CRM handles the customer until they pay, and an ERP handles everything after. The CRM question is "where did this [lead](/en/blog/what-is-a-lead/) get stuck?" The ERP question is "was the order fulfilled, and what did it leave us?"

| Feature | Spreadsheet | CRM | Accounting software (such as 1C) | ERP |
|---|---|---|---|---|
| Main job | Any record | Sales and communication | Tax and bookkeeping | The whole process |
| For whom | 1–5 people | Sales team | Accountant | All departments |
| Real-time stock | No | Usually not | After a document is entered | Yes |
| Handling enquiries | Hard | Yes | No | If it has the module |
| Time to set up | 1 day | 1–4 weeks | 1–4 weeks | 2–6 months |
| Cost of a mistake | Goes unnoticed | A lost deal | A wrong report | Every department stops |

Times are approximate. If your pain is "enquiries get lost", you need a CRM, not an ERP: see [which CRM suits a small business](/en/blog/crm-for-small-business/). If it is "we sold it but the shelf is empty", look at ERP.

## When you need ERP: an eight-question test

You need ERP when errors between departments cost more than the software. One point for each "yes":

- Is one order written by hand in two or more places?
- Do you sell out-of-stock items at least three times a month?
- Do you have two or more warehouses or branches?
- Do you manufacture or assemble goods yourself?
- Is monthly profit known only after the 10th?
- Do you have to phone someone to learn what a customer owes?
- Will more than 10 people use the system?
- Are stocktaking differences above 2%?

**0–2 points:** a spreadsheet and discipline will do. **3–4:** warehouse software and a CRM. **5–8:** time to cost out an ERP.

## Worked example: will ERP pay for itself?

ERP pays off when the recoverable part of your monthly losses exceeds its monthly cost. An illustrative example: a wholesaler in Tashkent, 22 working days, each order retyped 3 times at 4 minutes, an hour costs 25,000 soums, and 2% of orders contain a 150,000-soum error.

| Per month, soums | 15 orders a day | 40 orders a day |
|---|---|---|
| Hours spent retyping | 66 | 176 |
| Cost of those hours | 1,650,000 | 4,400,000 |
| Errors | 1,050,000 | 2,700,000 |
| Cost of money in excess stock | 300,000 | 800,000 |
| Total losses | 3,000,000 | 7,900,000 |
| What ERP recovers (70%) | 2,100,000 | 5,530,000 |
| ERP cost: subscription 1.5m + rollout 60m ÷ 24 months + support 1m | 5,000,000 | 5,000,000 |
| **Result** | **−2,900,000** | **+530,000** |

Even at 40 orders a day the gain is barely visible. So use the free measures first (one sheet, one responsible person, a [reorder point](/en/blog/inventory-planning/)) and then repeat the sum.

## ERP requirements template

Write requirements before the demo, or you will choose what looks nice rather than what you need. Copy the table and delete what doesn't apply.

| Requirement | Must have? | How to check at the demo |
|---|---|---|
| 1. An order is entered once | Yes | Run one of your real orders from start to finish |
| 2. Stock reserved for a customer | Yes | Have two managers sell the same last unit |
| 3. Electronic invoices and MXIK product codes | Yes | Send a test invoice |
| 4. Online till and labelling code | For retail | Scan a code and print a receipt |
| 5. Several warehouses, transfers | Yes | Do a stocktake from a phone |
| 6. Recipes and unit cost | For production | Change the fabric price and see the new cost |
| 7. Debt limit | For wholesale | Try to ship to a customer over the limit |
| 8. Soum and dollar accounting | For imports | Ask who enters the rate and for which date |
| 9. Uzbek or Russian interface | Yes | The storekeeper does 3 tasks unaided |
| 10. Roles and a change log | Yes | Find out who changed a price yesterday |
| 11. Full export and API | Yes | Export all customers and stock to a file |
| 12. Backups and exit terms | Yes | In the contract: how soon is data returned? |

Points 3 and 4 cause the most trouble in Uzbekistan: a system without links to [electronic invoices](/en/blog/electronic-invoices-uzbekistan/) and the [online till](/en/blog/online-cash-register-requirements/) brings manual entry back.

## Rollout stages

Twelve weeks is realistic for a small company, and half of that goes on order rather than software:

- **Weeks 1–2: draw the process.** Put the order path on one sheet and cross out needless steps. Automate a mess and you get a faster mess.
- **Weeks 3–4: clean the data.** Remove duplicate products and customers and do a full stocktake. [SKU and assortment management](/en/blog/sku-assortment-management/) will help.
- **Weeks 5–7: configure** stage 1 modules only.
- **Week 8: pilot.** Five people, one warehouse, real orders.
- **Weeks 9–10: run in parallel.** Old and new side by side. If stock differs by more than 1%, postpone the switch.
- **Weeks 11–12: full switch.** The spreadsheet becomes read-only.

Don't start in peak season or at year-end. The project needs one owner inside the company, whose [KPI](/en/blog/what-is-kpi/) is stock accuracy and the share of orders entered on time.

## Why ERP projects stall

The software is rarely to blame. Usually it is one of three things:

- **Asking for everything at once.** Each department copies its old habits into the system and the price doubles. Rule: no customisation for the first 90 days, only configuration.
- **The old spreadsheet stays open.** People write in both, then keep the familiar one. From switch day, an order in the spreadsheet is not an order.
- **Nobody asked the storekeeper.** If the person entering the most data never saw the demo, they will be back on paper within a week.

## Questions and answers

### Is 1C an ERP system?

1C, popular in Uzbekistan, is a platform. Both simple bookkeeping and [1C:ERP](https://v8.1c.ru/erp/) for medium and large companies run on it. "We have 1C" doesn't mean you have ERP: ask which configuration it is and which departments use it.

### How much does ERP cost?

There is no single price; it depends on users, modules and customisation. Compare offers by the 24-month total rather than the licence: subscription, rollout, training and support.

### What is erp.maktab.uz?

[erp.maktab.uz](https://dgov.uz/en/solution/detail/29/) is Uzbekistan's state system for managing public schools, with data on schools, classes, pupils and teachers. It shares only the idea with business ERP.

### Can ERP and CRM work together?

Yes, and in many companies they do: a deal won in the CRM automatically becomes an order in the ERP. Before connecting them, decide which system holds the master customer card, or you will get duplicates.

## Conclusion

ERP doesn't create order; it speeds up the order you have. If you scored under 5, save your money: a CRM and a stock sheet are enough. And if the trouble isn't the warehouse but the number or quality of enquiries, request Level Marketing's free audit: we will look at your ads and sales path together.

## More on this topic

- [What a CRM is and which one suits a small business](/en/blog/crm-for-small-business/)
- [How much a CRM really costs: licences, setup and 12-month TCO](/en/blog/crm-cost/)
- [Inventory planning: reorder point, safety stock and lead time](/en/blog/inventory-planning/)
