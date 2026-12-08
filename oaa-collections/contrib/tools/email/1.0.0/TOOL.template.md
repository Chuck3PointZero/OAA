---
type: oaa/Tool
kind: tool
name: email
description: "Email from the organization."
authority:
  never:
    - send-to-external-recipients
    - send-attachments
    - send-more-than-one-email-per-call
    - expose-api-key
---

# Tool: email

The narrow sending function only. Reading mail and wider sending are added as further functions by a later version, each with its own limits.

An agent may call a function only when a node on its chain names it in `authority.decides` (`email-send-admin-alert`) and none names it in `never` or `escalates`.

## Declared Functions

| Function | Description | Side-effecting |
|---|---|---|
| `email_send_admin_alert` | One plain-text report or alert to the one configured owner address | yes |
