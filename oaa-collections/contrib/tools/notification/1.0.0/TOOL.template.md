---
type: oaa/Tool
kind: tool
name: notification
description: "Reaching the humans an organization lets its agents reach."
authority:
  never:
    - send-outside-site-contact-list
    - contact-client-executive
---

# Tool: notification

The set of recipients is fixed by the implementation's settings.

An agent may call a function only when a node on its chain names it in `authority.decides` (`notification-notify`) and none names it in `never` or `escalates`.

## Declared Functions

| Function | Description | Side-effecting |
|---|---|---|
| `notification_notify` | Sends a message to one of the configured contacts and keeps a copy | yes |
