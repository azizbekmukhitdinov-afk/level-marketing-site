---
title: What to do during a DDoS attack on your site: 8 steps
description: What to do during a DDoS attack on your site: confirm it, call your host, switch on protection, tell customers, keep logs. Includes a message template.
date: 2026-12-27
slug: what-to-do-during-a-ddos-attack-on-your-site
type: article
tags: DDoS, website security, hosting, Cloudflare, business
key: ddos-hujumi-paytida-sayt-egasi-nima-qiladi
rubric: biznes
cohort: biz3
---

During a DDoS attack a site owner should first confirm it really is an attack, then contact the hosting provider and protection service, switch on defensive mode, tell customers another way to reach the business, and keep logs and timestamps. Rebooting the server again and again will not help. If a ransom is demanded, do not pay; get help.

A DDoS is an attempt to take a site down with a flood of requests from many devices. How it differs from other threats is clear from the overview [what cybersecurity is](/en/blog/what-is-cybersecurity/).

## First check: is it really a DDoS?

A site can be down for many reasons: a hosting outage, an unpaid domain, a bad update or unexpected traffic from an ad. The [CISA explanation](https://www.cisa.gov/news-events/news/understanding-denial-service-attacks) lists unusual slowness and unavailability as signs, but ordinary faults produce them too.

| Sign | Likelihood of DDoS | What to check |
|---|---|---|
| Sharp rise in requests, scattered sources | high | server or CDN statistics |
| Every request hits one page | above medium | access logs |
| Traffic on the day an ad or post went live | low | analytics sources |
| Error 500 right after an update | low | latest changes |
| Domain has expired | none | registrar account |

## Eight steps

1. **Record the time.** The starting minute and a screenshot.
2. **Contact your host.** A network-level flood can only be stopped upstream.
3. **Turn protection on.** With Cloudflare, [DDoS protection is available on all plans](https://developers.cloudflare.com/ddos-protection/), and in a serious case Under Attack mode can be enabled.
4. **Temporarily disable heavy features:** search, reports, file uploads.
5. **Tell customers** through Telegram, Instagram and phone.
6. **Pause ads or point them elsewhere,** or money goes to a site that does not work.
7. **Keep the logs** and make sure the disk does not fill up.
8. **Report if needed:** the [Cybersecurity Center](https://csec.uz/uz/) website lists 555-02-1010 for incidents (as of December 2026).

## What Under Attack mode does

According to [Cloudflare's documentation](https://developers.cloudflare.com/fundamentals/reference/under-attack-mode/), the mode shows visitors an extra checking page to soften application-layer (layer 7) attacks. It is meant as one of the last resorts and affects analytics and some integrations. Switch it off afterwards and check that payments, APIs and bots still work. Setup is described in the [Cloudflare guide](/en/blog/cloudflare-for-business/).

## A message to your provider (template)

> Hello. Since [date, time] our site [domain] has not loaded or has been very slow. Requests are far above normal. We suspect a DDoS. Please check the network statistics, enable the available filtering and confirm in writing what has been done. Contact: [name, phone].

## From Level Marketing's experience: do not let ad money burn

Level Marketing is a marketing agency in Tashkent; we have worked on more than 200 projects and managed over $700,000 of Meta ad budgets. Where advertising is running, a site outage turns into lost money at once.

Our advice is to prepare a fallback in advance. A Meta lead form or a Telegram form does not depend on your website, so enquiry intake can move there while the site is down. Write on one page who may pause the ads and which number to call. Then a night or weekend incident will not leave people guessing.

To look for weak spots on the way to an enquiry, [request a free audit](/en/request/).

## What not to do

- Pay the attacker: a transfer guarantees no peace.
- Launch a "counter-attack": that is unlawful too.
- Put unknown "protection" scripts from the web on the server.
- Delete logs without a copy to free space.
- Move on without studying the cause.

## After the attack

Within a day or two write a short report: when it started, when service returned, what helped, what was slow. The [CISA DDoS guide](https://www.cisa.gov/sites/default/files/2024-03/understanding-and-responding-to-distributed-denial-of-service-attacks_508c.pdf) advises having a response plan before it is needed. Check that the server's real IP address is not exposed, the provider contact is current and backups restore.

## Estimating the damage (illustrative example)

A site brings 20 enquiries a day, 10 % buy, and profit per sale is 400,000 so‘m. One day down: 20 × 10 % × 400,000 = 800,000 so‘m of lost profit plus wasted advertising. If ads cost 500,000 so‘m a day, the total is 1,300,000 so‘m. The figure shows how much protection is worth paying for each month.

## A one-page plan, prepared in advance

People rush during an attack, so write the essentials down beforehand:

| Question | Answer (fill in) |
|---|---|
| Host support number and contract number | ____ |
| Domain registrar and who has access | ____ |
| Where DNS is managed | ____ |
| Who switches protection on | ____ |
| Who writes to customers | ____ |
| Address of the backup enquiry form | ____ |

Do not keep the page only on the site or server, because you cannot open it when they are down. Keep one copy on a phone and one on paper. Call the numbers every six months.

## A customer message (template)

> Our website is having temporary problems and we are working on it. Send orders and questions on Telegram: [address] or call [number]. Pay only to our usual details; we are not sending new card numbers during the outage.

The last sentence matters, as fraudsters may use an outage to write in your name.

## Questions and answers

### Is data stolen in a DDoS?

Its aim is to take the service down. It can, however, distract from another attempt, so check logins and files.

### Can a small site be attacked?

Yes, out of rivalry, extortion or random selection.

### Will cheap hosting protect me?

It depends on the contract. Ask in writing whether there is filtering and what the provider does during an attack.

### How long does an attack last?

It cannot be predicted: from minutes to days. That is why a backup contact channel matters.

## Conclusion

Check calmly, bring in the provider, switch protection on, inform customers and write everything down. The best time to prepare is beforehand.

## More on this topic

- [What is Cloudflare: DNS, SSL and site protection setup](/en/blog/cloudflare-for-business/)
- [What is a server: types, jobs and which one a business needs](/en/blog/what-is-a-server/)
- [What is cybersecurity: threats and a plan for business](/en/blog/what-is-cybersecurity/)
