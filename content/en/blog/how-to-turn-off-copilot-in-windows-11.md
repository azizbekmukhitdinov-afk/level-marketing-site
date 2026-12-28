---
title: How to turn off Copilot in Windows 11: every method
description: How to turn off Copilot in Windows 11: uninstall the app, remap the Copilot key, disable it in Word, Excel and PowerPoint, and manage it for a team.
date: 2026-12-27
slug: how-to-turn-off-copilot-in-windows-11
type: article
tags: Windows 11, Copilot, Microsoft 365, settings
key: windows-11-da-copilot-ni-ochirish
rubric: biznes
cohort: biz3
---

To turn off Copilot in Windows 11, open Settings, go to Apps and then Installed apps, click the three dots next to Microsoft Copilot and choose Uninstall. The Copilot key on the keyboard is remapped under Personalization, and the assistant inside Word, Excel and PowerPoint is switched off separately in each program.

## Uninstall the app

This is the most direct route and it is described in [Microsoft's documentation](https://learn.microsoft.com/en-us/windows/client-management/manage-windows-copilot).

1. Open Start, then Settings.
2. Go to Apps and then Installed apps.
3. Find Microsoft Copilot.
4. Click the three dots and select Uninstall.

If you change your mind, reinstall it from the Microsoft Store. If only the taskbar icon bothers you, right-click it and unpin it.

## Remap the Copilot key

Newer laptops have a dedicated Copilot key, and it stays on the keyboard even after the app is removed.

Open Settings, Personalization, Text input, then the option "Customize Copilot key on keyboard", and pick Search or Custom with an app of your choice. The list only shows apps that have registered for the key, so not every program appears.

## Turn it off in Word, Excel and PowerPoint

Removing the Windows app does not affect Copilot inside Office. Following [Microsoft's instructions](https://support.microsoft.com/en-us/privacy/turn-off-copilot-in-microsoft-365-apps):

- Windows: File, Options, Copilot, clear "Enable Copilot" and restart the program.
- Mac: the program's Preferences, then the Copilot pane.
- Repeat in every program and on every device.
- Mobile and web versions have no such checkbox.
- Microsoft says this guide applies to personal Microsoft accounts only; on a work or school account ask your administrator.

## Which method do you need

| Goal | Method | What remains |
|---|---|---|
| Remove the separate window | Uninstall the app | The button in Office |
| Stop accidental presses | Remap the key | The app itself |
| Stop AI suggestions in documents | Clear Enable Copilot | The Windows app |
| Restrict a whole company | Administrator policy | Staff cannot re-enable it |

For organisations Microsoft recommends an AppLocker policy, which blocks installation and launch of the app. The legacy "Turn off Windows Copilot" policy is announced for deprecation, so do not rely on it.

## First work out which Copilot you see

Microsoft uses the name for several products with separate settings: the taskbar app (Settings, Apps), the keyboard key (Settings, Personalization), the ribbon icon in Word or Excel (that program's options) and Copilot Chat on a work account (administrator settings). On computers signed in with a Microsoft Entra account the experience differs from a home PC, and some settings belong to IT.

## From Level Marketing's experience: write the rule down

Level Marketing is a marketing agency in Tashkent whose founder, Aziz Mukhitdinov, has spent six years in marketing. The agency is three years old and has run more than 200 projects. Whenever a new assistant appears on a work computer, we advise answering three questions: which tasks need it, which data it must not see, and who checks its output. The answers differ for an accountant, a designer and a sales manager.

Start with the machines that hold customer lists and advertising reports. Where there is no clear task, switch the assistant off and note it in writing, so nobody forgets to reapply the setting after a system update.

A practical tip for companies: keep a simple list of devices where it is switched off, with the computer, the user, the date and the reason, so the decision is not reopened each time hardware changes.

For an outside view of your marketing and lead handling, [request a free audit](/en/request/).

## If Copilot comes back

A large update can bring the app back. At a company, the administrator solves this with AppLocker; on a home PC, uninstall it again. Microsoft also documents a PowerShell command for confident users:

`Get-AppxPackage -Name "Microsoft.Copilot" | Remove-AppxPackage`

Run it only on your own computer and only if you understand it. On a device signed in with a work account, your organisation may control these settings and some options will be greyed out.

## Check the result

Restart and confirm three things: Microsoft Copilot is gone from the installed apps list, the key does what you chose and the button in Word is inactive. We found no single official switch that removes every Microsoft AI feature at once, so review each separately.

## Why a setting may be missing

Check the Windows version and updates, search Settings for "Copilot" in case the menu names differ in your language, and remember that a work computer may have settings locked. Avoid third-party "Copilot remover" tools, which edit the registry and may carry malware.

## Questions and answers

### Does uninstalling cancel my subscription?

No. Removing the app does not stop billing; manage subscriptions in your Microsoft account.

### Why is there no Enable Copilot checkbox?

The program may be outdated or your plan may not include Copilot. Update Office and look again.

### Can I undo it?

Yes: reinstall from the Microsoft Store and tick the box again where you cleared it.

### Does the checkbox affect Outlook?

No. Microsoft gives Outlook a separate setting.

## Bottom line

Decide what actually bothers you: the app, the key or the helper inside Office. Each has its own switch. If you choose to keep it, start with [Microsoft Copilot for business](/en/blog/microsoft-copilot-for-business/).

## More on this topic

- [ChatGPT vs Copilot: which suits office work](/en/blog/chatgpt-vs-copilot/)
- [How to create slides with Copilot in PowerPoint](/en/blog/how-to-create-slides-with-copilot-in-powerpoint/)
- [PowerPoint explained: free web version, Copilot, 10 slides](/en/blog/powerpoint-for-business/)
