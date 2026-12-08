---
type: oaa/Tool
kind: tool
name: notifier
description: "Delivers agent messages to the principal or this site's practice manager - the only humans agents may reach."
connector: local
env: PRINCIPAL_WEBHOOK_URL
provenance:
  source: local
  vendored: server/index.ts
metadata:
  version: 1.0.0
authority:
  never:
    - send-outside-site-contact-list
    - contact-client-executive
---

# Tool: Notifier

## Connection

- **Server:** `server/index.ts`, run with the runner's `tsx`.
- **Contact list:** two Discord webhooks: `PRINCIPAL_WEBHOOK_URL` and `PRACTICE_MANAGER_WEBHOOK_URL`. There is no other destination.
- **Outbox:** every message is also saved to `outbox/` (git-ignored), so nothing is lost if a webhook fails.

## Declared Functions

| Function | Description | Side-effecting |
|---|---|---|
| `notify` | Send a message to `principal` or `practice-manager`; copy saved to the outbox | yes |

## Enforcement

| never | Enforced by |
|---|---|
| send-outside-site-contact-list | `target` accepts only `principal` or `practice-manager`; the server refuses anything else |
| contact-client-executive | The server has no destination for the client executive; the practice manager is the only channel |

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
