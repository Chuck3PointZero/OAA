---
type: oaa/Skill
kind: skill
name: process-team-inbox
description: "Reads the role's shared inbox, sorts each message and routes it to the right skill or person. Use whenever new messages arrive for a role."
requires:
  # - ../../../tools/mailbox/1.0.0
metadata:
  version: 1.0.0
duty:
  produces:
    - team-inbox-log
---

# Skill: Process Team Inbox

## Workflow

1. Read new messages in the role's inbox.
2. Sort each one: request, information, decision needed or noise.
3. Route requests to the right skill or role and answer what the role can answer.
4. Log what was routed and what is still open.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
