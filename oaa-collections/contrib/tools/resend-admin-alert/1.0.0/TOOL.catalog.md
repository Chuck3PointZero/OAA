---
type: oaa/Tool
kind: tool
name: resend-admin-alert
description: "Emails one plain-text report or alert to the site owner from one fixed sender; cannot email anyone else, attach files, or send lists."
connector: local
auth: api-key
provenance:
  source: local
  vendored: server/index.ts
metadata:
  version: 1.0.0
authority:
  never:
    - send-to-external-recipients
    - send-attachments
    - send-more-than-one-email-per-call
    - expose-api-key
---

# Tool: Resend Admin Alert (email)

Sends the owner an email through Resend.

## Connection

- **Server:** `server/index.ts`, run with the runner's `tsx`. The pure parts (validation, escaping, building the message) are in `server/lib.ts`, with tests in `server/lib.test.ts`.
- **No runner credential gate.** The runner blocks a whole role when a tool's `env:` variable is empty, so this tool declares no `env:`. It checks its own settings and answers "email is unavailable" until they are set, which keeps the rest of the operations manager running.
- **Settings, all in `runner/.env`, none passed by the caller:**
  - `RESEND_API_KEY`: a Resend key permitted to send;
  - `MAIL_FROM`: the one sender, for example the `operations` mailbox on @@MAIL_DOMAIN@@;
  - `OPS_REPORT_EMAIL`: the one recipient, exactly one plain address;
  - `REPORT_REPLY_TO`: optional; where a reply to the report goes (for example a role mailbox whose mail is queued by @@COMPANY@@).

## Declared Functions

| Function | Description | Side-effecting |
|---|---|---|
| `send_admin_alert` | Email the owner. Arguments: `subject` (one line, at most 200 characters) and `text` (plain text, at most 20,000 characters). Returns `{sent, id}`. | yes |

## Enforcement

| never | Enforced by |
|---|---|
| send-to-external-recipients | The function has no recipient or sender argument; anything extra a caller passes is ignored. The only recipient is `OPS_REPORT_EMAIL`, which must be exactly one plain address (no list, no display name), and the only sender is `MAIL_FROM`. |
| send-attachments | The function has no attachment argument, and the message is built from `subject`, `text` and the escaped HTML of that text only. |
| send-more-than-one-email-per-call | One call builds one message to one address. There is no batch function. |
| expose-api-key | The key is read from the environment and sent only to `api.resend.com` as a bearer header. Errors name a missing setting, never its value. |

A subject is flattened to one line, so a line break cannot inject an email header.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
