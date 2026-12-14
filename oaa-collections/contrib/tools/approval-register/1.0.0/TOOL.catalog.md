---
type: oaa/Tool
kind: tool
name: approval-register
description: "The site's register of proposals, approvals, and escalations, and its decision log, kept in the site's memory."
connector: local
provenance:
  source: local
  vendored: server/index.ts
metadata:
  version: 1.0.0
authority:
  never:
    - approve-record-created-by-same-agent
    - edit-approved-record
    - decide-human-routed-record
    - decide-without-approver-grant
    - record-delegate-decision-without-verified-message
    - withdraw-record-proposed-by-another-agent
---

# Tool: Approval Register

## Connection

- **Server:** `server/index.ts`, run with the runner's `tsx`.
- **Records:** one JSON file per proposal in `oaa/memory/decisions/register/` (the site's memory; git-ignored; never the client's repository).
- **Decision log:** after every change, `server/decision_log.py` writes one ADR file per approved architecture decision (`oaa/memory/decisions/NNNN-title.md`) and regenerates `INDEX.md`. Agents never write the log.
- **Caller identity:** `OAA_AGENT`, set by `runner/src/run.ts` for every run.
- **Approver grant:** `server/approvers.json` lists the agents that may decide records. It is a hard ceiling, not a role grant.
- **The owner:** decides owner-routed records with `server/record_approval.py` (`approved`, `rejected`, or `needs-info`).
- **Delegates:** `server/approvers.json` `delegates` names outside parties the principal has authorised to decide for them (today `@@APPROVER@@`, the PMO). A delegation is in force only while its record, named in `delegation-record`, is approved by a human. A delegate decides by posting a message on the team channel; see Notes.

## Declared Functions

| Function | Description | Side-effecting |
|---|---|---|
| `propose_record` | Create a pending record routed to `cto`, `principal`, or `practice-manager` | yes |
| `list_records` | List records by status, route, or proposer | no |
| `get_record` | Read one record | no |
| `decide_record` | Approve, reject, or escalate a pending `cto`-routed record (granted approvers only) | yes |
| `record_delegate_decision` | Record the decision a delegate of the principal made by a team-channel message naming this record. Runs `server/delegate_decision.py`, which reads and verifies the message itself; the caller supplies only the record id (granted approvers only) | yes |
| `withdraw_record` | Withdraw a pending record that events have overtaken. Allowed for the agent that proposed it, or a granted approver whose own escalation put it on its current route. Not a decision | yes |
| `read_decision_log` | Read INDEX.md, or one ADR file by number | no |

## Enforcement

| never | Enforced by |
|---|---|
| approve-record-created-by-same-agent | `decide_record` refuses when the caller proposed the record |
| edit-approved-record | `decide_record` refuses any record that is not pending; no update function exists |
| decide-human-routed-record | `decide_record` refuses records routed to `principal` or `practice-manager` |
| decide-without-approver-grant | `decide_record` and `record_delegate_decision` refuse callers not listed in `server/approvers.json` |
| withdraw-record-proposed-by-another-agent | `withdraw_record` refuses any record that is not pending, and any caller that did not propose the record unless it is a granted approver whose own most recent `escalated to <route>` event points at the record's current route. It sets `status: withdrawn` with `withdrawn-by`, `withdrawn-at` and the reason as the note, and clears any `owner-question`. `decide_record` is unchanged: it still refuses human-routed records and the caller's own proposals |
| record-delegate-decision-without-verified-message | `record_delegate_decision` only runs `server/delegate_decision.py`. That script fetches the team channel itself with the team key, so the sender is the one @@COMPANY@@ set from the token. It needs a delegate in `approvers.json`, a delegation record approved by a human, a pending record on a route the delegate may decide, and a message not already used. The message's cursor is written into the record. |

## Notes

Withdrawing is not a decision. A `withdrawn` record was never approved, never counts toward the tier limit, and is never executed. The decision log shows who withdrew it and when.

Execution starts only from an `approved` record. Work items, branches, and pull requests cite the record ID.

### How a delegate decides

The PMO posts one message on the team channel, addressed to `cto`, with `refs.record` set to the record id and either a `decision` field (`approved`, `rejected` or `needs-info`) or a first line `DECISION: approved` in the body, then a reason. The CTO calls `record_delegate_decision(id)`. The record shows `approver-kind: delegate`, the delegate's name, and the message cursor. One message decides one record once; a decided record is never changed. The delegation does not widen what any agent may do: it replaces only the principal's own click.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
