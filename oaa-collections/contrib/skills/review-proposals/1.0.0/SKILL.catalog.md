---
type: oaa/Skill
kind: skill
name: review-proposals
description: "Reviews proposals routed to this role and records an approve, reject or revise decision with reasons. Use when a proposal is waiting for a technology decision."
requires:
  # - ../../../tools/mailbox/1.0.0
  - ../../../tools/approval-register/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - withdraw-own-proposal
duty:
  produces:
    - proposal-decisions
---

# Skill: Review Proposals

## Workflow

1. Read the proposal, its requester and the evidence attached.
2. Check it against the technology strategy, architecture and budget limits.
3. Decide approve, reject or revise, and write the reasons.
4. Write the decision up as a decision record, record it and tell the requester and any affected role.
5. A proposal routed to this role is this role's to resolve: approve, reject, put on the `technical-debt-register`, or hand back with direction. Escalate only what matches an `escalates` entry, with a recommendation. Never escalate because a proposal is hard. Route everything else:

   | Item | Goes to |
   |---|---|
   | Tool or instrument fault | `technical-debt-register` (`manage-technical-debt`) |
   | Data source unavailable | `technical-debt-register` |
   | Evidence insufficient | `technical-debt-register`, or reject as incomplete |
   | Agent reliability concern | `technical-debt-register` |
   | Question this role can answer | answered here, no record |
   | Sound work, wrongly shaped | handed back to the proposer with the scope that would pass |
   | Fix needs a permission grant | `agent-permission-change` (the grant only) |

6. Each run, list the pending records that sit with a human because this role proposed or escalated them. When events have overtaken one, withdraw it with a one-line reason. A withdrawal neither approves nor rejects.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
