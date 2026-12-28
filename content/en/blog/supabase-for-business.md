---
title: Supabase explained: pricing, security and how Lovable uses it
description: What Supabase is, why your Lovable app asks for it, December 2026 prices (Free and Pro), the row-level security mistake, keys and a 12-month cost estimate.
date: 2026-12-12
slug: supabase-for-business
type: article
tags: supabase, database, lovable, security, app building
key: supabase-biznes-uchun
rubric: biznes
---

Supabase is an open-source backend service: it holds an app's database (Postgres), user sign-in (auth), file storage and small server-side functions. The screens are drawn in Lovable or Bolt, while the customer list, orders and files live in Supabase. The key question for a business owner is whose data it is and how well it is protected.

## What Supabase is and why Lovable asks for it

An app has two parts: the visible one (buttons, forms) and the invisible one (storing data, checking passwords, uploading files). AI builders such as [Lovable](/en/blog/lovable-ai-for-business/) and [Bolt.new](/en/blog/bolt-new-for-business/) build the visible part quickly. For storing data they need a ready backend, which is why they offer to connect Supabase.

Put simply: Lovable is the carpenter, Supabase is the warehouse and the lock. You can change the carpenter, but what sits in the warehouse stays.

We took prices and limits from the official page (as of December 2026): [supabase.com/pricing](https://supabase.com/pricing). Terms change, so reopen it before paying.

## Supabase pricing (as of December 2026)

| Plan | Price | What is included |
|---|---|---|
| Free | $0 | 500 MB database, 50,000 monthly active users, 1 GB files, 5 GB egress, 2 active projects |
| Pro | from $25/month | 8 GB disk, 100,000 monthly active users, 100 GB files, 250 GB egress, first project included |

Pro overage: disk $0.125/GB, each extra active user $0.00325, files $0.0213/GB, extra egress $0.09/GB, additional projects from $10/month.

The key limit: **on Free, a project is paused after 1 week of inactivity**. For a working app that clients use this does not fit: even an internal table opened once a week may fall asleep. Paid plans are not paused for inactivity.

The official page does not say whether Supabase works smoothly from Uzbekistan or how to pay from here. Try the Free plan and check payment in advance with your own card.

## What is stored in Supabase and who owns the data

Supabase has four parts:

- **Database** — tables: customers, orders, bookings, leads.
- **Auth** — users, emails and passwords, sign-in tokens.
- **Storage** — photos, documents, uploaded files.
- **Edge Functions** — small server code: a payment or a message.

Whose data? Normally the project should be created in your own Supabase account. If Lovable "connected it for you", open the Supabase dashboard and check which account the project belongs to. The goal: your email owns the project and the developer is an invited member. Otherwise, when the developer leaves, the database stays in their account.

## 3 business uses of Supabase

### 1. Customer cabinet

A client signs in with a phone number or email and sees only their own orders. Auth handles sign-in, the database holds the orders. The "see only your own" rule is written as RLS policies (below).

### 2. Database for a booking app

A bookings table for a salon, clinic or training centre: service, master, date, client. An example prompt for Lovable:

```
Create a bookings table: service, master, start_time, client_name, phone, status.
Do not allow two bookings for one master at the same time.
A client sees only their own booking, an admin sees all (enable RLS).
```

### 3. Lead storage for a landing page

A site form writes the lead into a Supabase table and the manager sees it in a panel. Losing a [lead](/en/blog/what-is-a-lead/) means losing ad money, so set up a Telegram or email notification for every new row.

## The 2 most common security mistakes

### A table without RLS

Row Level Security (RLS) is a rule that limits access to rows at table level. According to the official documentation, a table without RLS in an exposed schema is readable and writable by any role that holds a grant on it. In existing projects the `anon` role may by default hold all privileges on new `public` tables. As a result an outsider could read your whole customer table. See the [RLS guide](https://supabase.com/docs/guides/database/postgres/row-level-security).

Rule: RLS is on for every table and policies are written as "only your own". With RLS on and no policies, nothing can be read with the public key: that is safe, but the app will not work either.

### A secret key in code

In Supabase the publishable key may sit in the browser, but the secret (`service_role`) key bypasses RLS and must live only on the server. If an AI builder put the secret key into your site code, anyone gets full access to your database.

### Checklist

| Question | Right answer |
|---|---|
| Is RLS on for all tables? | Yes |
| Is the secret key in browser code? | No |
| Whose email owns the project? | Yours |
| Is there a backup? | Yes, tested |
| Are test and live projects separate? | Yes |

## 12-month cost (illustrative example)

Illustrative example: a small booking app, two projects (test and live), at an assumed rate of 12,500 soums per $1.

| Part | Calculation | Result |
|---|---|---|
| Pro, first project | $25 × 12 | $300 |
| Second (test) project | $10 × 12 | $120 |
| Supabase total | | $420 ≈ 5,250,000 soums |

On top: a domain, a Lovable or Bolt subscription, developer time. Without a test project it is $300 ≈ 3,750,000 soums a year. If the app is only for internal tests, Free is enough, but remember the one-week pause.

## From Level Marketing's experience: a lost lead is lost ad budget

Owners often think the app is ready while the database is not set up. Our job sits somewhere else: bringing leads from advertising. Level Marketing is a Tashkent agency that in 3 years has run 200+ projects and managed more than $700,000 of ad budgets.

A database like Supabase on your landing page is the warehouse for leads, so ad numbers are worth knowing. Across our ad accounts the average lead cost (lead-form ads) is $1.89 in B2B and production, $2.02 in real estate and construction and $1.59 in education. These are ad numbers, not sales. Illustrative arithmetic: 50 leads that never reached the database at $1.89 are about $95 of ad budget.

Three practical rules follow:

- Make the new-lead notification instant. We hold a rule of replying to a lead within 30 minutes, because a cold lead disappears fast. A database without alerts becomes a silent warehouse.
- Keep a "source" column (which ad) in the leads table, or you cannot judge the ads.
- Lock the table with customer data using RLS from day one, before you spend money on ads.

In our own CRM an AI assistant reminds the team about leads with no call. Keep a "was contact made" column in your own table too.

Want to check that leads from your site and ads are not getting lost? [Request a free audit](/en/request/).

## Supabase AI and MCP: what to watch

Supabase MCP is a server that connects AI tools (for example Cursor or Claude) to your Supabase project. The official documentation warns about risks: on a production project turn on read-only mode, scope the server to one project, approve queries manually and beware of hidden instructions in data (prompt injection). Do not give MCP to customers: it works with your developer permissions. Source: [Supabase MCP](https://supabase.com/docs/guides/getting-started/mcp).

You can also build with [Cursor AI](/en/blog/cursor-ai-for-business/) or [Base44](/en/blog/base44-for-business/): the database and security questions there are similar.

## Questions and answers

### Where is the Supabase dashboard and login?

The dashboard opens on Supabase's own site through your account. Take the link only from supabase.com.

### Is Supabase free?

There is a Free plan: 500 MB database and 2 active projects. But a free project is paused after a week of inactivity. For an app used by customers you need Pro (from $25/month).

### What is Supabase Storage?

It is file storage for photos and documents. Free includes 1 GB, Pro 100 GB. Access to files is also limited with RLS policies.

### What is the Supabase CLI?

It is a command-line tool for developers: run the project on a computer and manage changes. A business owner does not need it.

## Conclusion: who it is for

Supabase suits apps with data: a customer cabinet, bookings, a lead store. For a working project plan Pro, be the owner yourself and enable RLS from the start. To check that leads from ads are not getting lost, [request a free audit](/en/request/).

## More on this topic

- [Lovable AI for business: build a site or app, prices](/en/blog/lovable-ai-for-business/)
- [Bolt.new for business: prototypes, tokens and limits](/en/blog/bolt-new-for-business/)
- [Base44 explained: no-code apps, pricing, credits and limits](/en/blog/base44-for-business/)
