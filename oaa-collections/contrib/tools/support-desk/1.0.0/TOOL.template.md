---
type: oaa/Tool
kind: tool
name: support-desk
description: "Requests from people: each arriving email is screened, categorised, given a handler and a next step, and kept open until it is handled."
authority:
  never:
    - reply-to-sender
    - share-unscreened-body
    - share-security-body
    - share-without-untrusted-label
    - announce-without-receiving-address
    - share-sender-address
    - change-as-another-agent
    - file-without-handler
    - file-without-category
---

# Tool: support-desk

It records and announces; it never answers the sender.

An agent may call a function only when a node on its chain names it in `authority.decides` (`support-desk-list-new-mail`) and none names it in `never` or `escalates`.

## Declared Functions

| Function | Description | Side-effecting |
|---|---|---|
| `support_desk_list_new_mail` | Emails not yet filed, with their text and the addresses that received them | no |
| `support_desk_file_request` | Records one listed email with its screen, category, handler and next step, and tells the team under the rules | yes |
| `support_desk_rescreen_request` | Screens a request again and posts the result | yes |
| `support_desk_update_request` | Marks a request acknowledged or answered, or changes its category, handler or next step | yes |
| `support_desk_close_request` | Closes a handled request, with why | yes |
| `support_desk_get_request` | One request with its text and sender address | no |
| `support_desk_list_requests` | Counts and rows: open, stale and closed requests | no |
