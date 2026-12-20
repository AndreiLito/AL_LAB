---
name: mac-mini
description: >-
  Run Andrey's commands on his always-on Mac mini from the iPhone. Use when he
  asks to control this Mac from his phone, remote control, the mac-mini worker,
  or whether GitHub is required to reach the machine.
---

# Mac mini

This Mac is the machine. It stays on. System sleep is off. After a reboot he logs in once, and the worker named **mac-mini** starts again. The worker is signed in as litovchenko1997@gmail.com and watches the home folder.

GitHub is only for cloning the private `AndreiLito/security-tracker` repo. The phone does not need GitHub, a domain, or a tunnel.

## From the iPhone

The Cursor account on the phone is the same one.

- To steer the open chat, type `/remote-control` in that chat on the Mac and send it. The chat then appears in the phone inbox. Until that is sent, the phone cannot reach that chat.
- For a new command, open [cursor.com/agents](https://cursor.com/agents) and choose **mac-mini**. The command runs on this Mac.
- The iPhone app's machine list hides a folder that is not a GitHub checkout. The Remote Control list is for a new agent. It is not the inbox for the current chat. Enable Remote Control under Cloud Agents at [cursor.com/dashboard](https://cursor.com/dashboard) if the app offers it.

Do not start a second worker while one holds the lock. Do not point the worker at a placeholder path.
