---
title: What is a firewall and does an office need it?
description: What is a firewall and does an office need it: how it filters traffic, the types, router and Windows firewall checks, a sample office rule and a list.
date: 2026-12-27
slug: what-is-a-firewall-and-does-an-office-need-it
type: article
tags: firewall, network security, router, office network, protection
key: firewall-nima-va-ofisga-kerakmi
rubric: biznes
cohort: biz3
---

A firewall is a device or program that allows or blocks traffic between networks according to rules. An office needs one, and usually already has it: in the router and in Windows itself. What matters is that these are on, updated and set up properly; a separate expensive appliance is not always required.

[NIST SP 800-41](https://csrc.nist.gov/pubs/sp/800/41/r1/final) defines firewalls as devices or programs that control the flow of network traffic between networks or hosts with differing security postures.

## How a firewall works

Every connection has a source, destination, port and protocol. The firewall compares them with its rules: allowed traffic passes, the rest is blocked. Staff browsing to websites is permitted, for instance, while unsolicited entry from the internet to a computer is not. It does not see deception inside a message: if someone types a password into a fake page, it usually will not help.

## Types of firewall

[CISA describes](https://www.cisa.gov/news-events/news/understanding-firewalls-home-and-small-office-use) two main categories, hardware and software.

| Type | Where it sits | What it protects |
|---|---|---|
| Built into the router | network entrance | the whole office from outside |
| Separate appliance | network entrance | more control, branches, VPN |
| Software on the device | each computer | that computer, also outside the office |
| Web application firewall | in front of a site | the site from harmful requests |

According to [Microsoft's documentation](https://learn.microsoft.com/en-us/windows/security/operating-system-security/network-security/windows-firewall/), Windows Firewall filters traffic both into and out of the device and comes with the system.

## Does your office need more?

| Situation | Sufficient solution |
|---|---|
| 3–5 laptops, everything in the cloud | router firewall and device firewalls |
| A server or file store in the office | router setup and a rule review |
| Many cameras, printers, guest Wi-Fi | split the network into segments |
| Branches, remote access | managed appliance and a specialist |
| Website and payments | hosting or CDN protection |

## What to check on the router and Windows

1. The router admin password is not the factory one.
2. Router firmware is updated.
3. Management from the internet is off unless needed.
4. The port-forwarding list has been reviewed.
5. UPnP is off if not required.
6. Guest Wi-Fi is separate from the work network.
7. Windows Firewall is on in all profiles.
8. Anything switched off "for a minute" is back on.

## A sample office rule

> We do not turn off firewalls on work computers. When a new program asks for permission, the person responsible decides. Only they and their deputy change router settings, and each change is logged with a date. Guests use a separate Wi-Fi. Remote access goes only through the agreed tool.

## From Level Marketing's experience: start with where the data lives

Level Marketing is a Tashkent marketing agency with more than 25 specialists; over 30 brands trust us. Lead-form enquiries always land somewhere: a CRM, a spreadsheet or Telegram. In our own CRM an AI assistant checks the quality of sales calls and reminds the team of leads without a call.

Our advice: begin a security plan by asking where customer data sits. If the database is on an office computer, the firewall and backups matter most; if it is in the cloud, accounts and a second factor come first. A firewall is needed in both cases but replaces nothing else.

A simple sketch on paper helps too: which services and devices an enquiry passes through from the ad, who sees it and where a copy stays. If it reveals a device with no owner or a shared password, start there.

To review your enquiry path and access rules together, [request a free audit](/en/request/).

## Splitting an office network (example)

In a small office the most useful step is often not a new device but separating the network:

| Network | Who connects | What it can reach |
|---|---|---|
| Work | staff laptops | internet, printer, file store |
| Guest Wi-Fi | customers, personal phones | internet only |
| Devices | cameras, TV, smart gadgets | their own service only |

Many routers offer a guest network ready-made; for a third segment check what your device can do. The aim is simple: if a cheap camera or a stranger's phone is compromised, the attacker should not reach the accountant's computer.

## A change log (template)

| Date | What changed | Why | Who |
|---|---|---|---|
| ____ | guest Wi-Fi switched on | customers were on the work network | ____ |
| ____ | port forwarding removed | unused | ____ |

With a log you can find the latest change at once when something fails and undo it. Save a copy of the router settings first if the device allows it, and make changes after working hours so a mistake does not cut the office off mid-day.

## What a firewall does not stop

Phishing, a stolen password, a flaw in an allowed program, your own employee's actions and an infected USB stick. So it works alongside [antivirus](/en/blog/do-business-computers-still-need-antivirus-software/), updates and [two-factor sign-in](/en/blog/what-is-two-factor-authentication/).

## Questions before buying an appliance

How many users and what speed is it rated for, is the licence yearly, who configures it, who replaces it if it fails and how long are logs kept? An expensive device left unconfigured may be no better than an ordinary router.

## If something stops working

When a printer or till program cannot connect, do not switch the firewall off entirely. Find which program and port are blocked, add a narrow rule for the internal network only and note the date.

## Questions and answers

### With a router, do we still need Windows Firewall?

Yes. On someone else's network the office router does not protect a laptop.

### Does a VPN replace a firewall?

No, they do different jobs: one encrypts the route, the other filters traffic.

### Is the built-in one enough?

In a small office it usually is, when set up correctly.

### How often should rules be reviewed?

After every change and at least every six months.

## Conclusion

Check what you already have first: router, Windows Firewall, guest network. As things grow complex, bring in a specialist and a managed solution.

## More on this topic

- [What is cybersecurity: threats and a plan for business](/en/blog/what-is-cybersecurity/)
- [What is a server: types, jobs and which one a business needs](/en/blog/what-is-a-server/)
- [What is two-factor authentication and how to enable it](/en/blog/what-is-two-factor-authentication/)
