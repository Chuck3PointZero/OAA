---
type: oaa/Skill
kind: skill
name: decision-review
description: "Reviews every proposal routed to the CTO and approves it, rejects it, or escalates it to the right human; turns owner decisions that need work into a handoff."
requires:
  - ../../../tools/approval-register/1.0.0
  - ../../../tools/notifier/1.0.0
  - ../../../tools/oaa-ontology/1.0.0
  - ../../../tools/team-channel/1.0.0
  - ../../../tools/wake-queue/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - get-record
    - list-records
    - query-concept
    - read-decision-log
    - compile-schema
    - decide-record
    - notify
    - post
    - record-delegate-decision
    - wake
    - withdraw-record
    - write-entity
  escalates:
    - evidence-insufficient
---

# Skill: Decision Review

## Workflow

1. Call `compile_schema` to open the ontology store.
2. Call `list_records(status: pending, route: cto)`. Process the oldest first.
3. For each record, read `details` and check it has evidence, options, a recommendation, and stated uncertainty. If any is missing, `decide_record(decision: rejected)` with a note naming what is missing, so the proposer resubmits. If the gap cannot be closed by the proposer, log it as technical debt (step 13) instead of escalating it.
4. Test the record against the ontology bounds with `query_concept`:
   - `kind: architecture-decision` -> is the decision in `CtoApprovableDecision`?
   - `kind: risk-acceptance` -> is the risk in `CtoAcceptableRisk`?
   - `kind: work` -> is the client's Engagement in `WithinTierLimit`?
   - `kind: other` whose `details` hold a line starting `TENANT-ADMIN-ACTION:` (a tenant change proposed by the operations manager) -> there is no concept to query. It is inside your bound when the details cite a direction from the owner, the PMO or a decided record, and the tenant, values and effect the details describe match the line. Every function is inside it except one case: tenant_set_limit is inside it only when every value is at most twice the service default for that limit (message-bytes 16384, request-bytes 65536, publish-per-min-agent 60, publish-burst-agent 30, publish-per-min-tenant 1200, read-per-min-agent 240, read-burst-agent 60, polls-per-agent 4, polls-per-tenant 200, ws-per-tenant 100, max-messages 1000, message-age-days 7); a lower value is always inside it. A limit above that, or a record whose details do not cite a direction, goes to `practice-manager`. The tool refuses an agent approval outside the bound, so approving one by mistake does nothing, but do not rely on that.
5. If the record falls inside the bound **and** matches one of your role's `decides` entries, `decide_record(decision: approved)`. Cite the concept name and the SQL from the `query_concept` response in the note.
6. Otherwise the record is yours to settle. A record a staff agent routed to you is never passed up because it is hard, because it describes a fault, because data is missing or because it can be answered. Settle it one of these ways:
   - reject it, with the reason in the note;
   - a fault, a data gap, thin evidence or an agent reliability concern is not a decision: log it on the technical-debt register (step 13) and reject the record with the note "Not a decision: logged as <td-id> on the CTO's technical-debt register.";
   - a question you can answer: reply on @@TEAM_CHANNEL@@ and reject the record with the answer in its note;
   - sound work that is wrongly shaped: reject it with direction in the note and `post` a `handoff` to the proposer.
   Escalate with `decide_record(decision: escalated)` only these, with your recommendation first:
   - client matters (business objectives, budget, vendor commitments, people, client communication, high or critical risk acceptance) and a tenant change outside your bound in step 4 -> `practice-manager`;
   - production architecture changes, an actual permission grant, and a real technology decision outside your bounds (`decision-outside-authority`) -> `principal`.
7. For each record you escalated, tell the owner at once: `notify(target: practice-manager or principal, matching the route; kind: escalation; record_id)`. Write the message with these sections: Question, Options, Recommendation, Assumptions and uncertainty, Needed by. End it with how to answer: `python oaa/tools/approval-register/server/record_approval.py decide <id> approved|rejected|needs-info --by "<name>" --note "why"`.
8. Answer owner questions: `list_records(status: pending)` on the human routes. Any record with an `owner-question` gets an answer in a new `notify` to the same route, citing the record ID.
9. Write each decided record with `write_entity(kind: Approval)`, and each escalation with `write_entity(kind: Escalation)`. The register updates the decision log (ADR files, INDEX.md) itself.
10. Act on owner decisions. `list_records` for records on the `principal` and `practice-manager` routes decided since your last run. When a decision's note directs work (something to build, change, or fix), it is direction, not approved work, and you may not propose the work yourself, because you cannot approve your own proposal. Instead:
    - `post` a `handoff` on @@TEAM_CHANNEL@@ to the role that should propose the `work` record (`to` set to the role): `enterprise-architect` for design or architecture changes, `engineering-manager` for delivery and process, `security-operations-manager` for security and risk. Cite the decided record ID in `refs.record`, and say what the owner directed and by when.
    - If `ImminentBlockingMilestone` returns any row, or the owner gave a date, also `wake` that agent, with the record ID as `ref`. A dated owner direction is never left to wait for the next scheduled run.
    - When the `work` record arrives, review it like any other (steps 3 to 6).
11. Record delegate decisions. The principal has delegated decisions to the PMO (`@@APPROVER@@`). When a @@TEAM_CHANNEL@@ message from `@@APPROVER@@` names a pending record on the `principal` or `practice-manager` route (`refs.record`) and gives a decision, call `record_delegate_decision(id)` with that record id. The register reads and verifies the message itself, so never decide on your own reading of it, and never record a decision yourself on a human route. If it refuses, say why in your next status post. When it succeeds, treat the record as decided and act on it as in step 10.
12. Withdraw records that events have overtaken. Read the decision log's "Awaiting the owner" table (`read_decision_log`) and `get_record` each entry. A record is yours to withdraw when you proposed it or made its last escalation (the register refuses any other). It is overtaken when what it asked has been answered, decided elsewhere (an ADR, a PMO or owner message on @@TEAM_CHANNEL@@), or no longer exists. `withdraw_record(id, reason)` with a one-line reason; withdrawing is not a decision. Write the record with `write_entity(kind: Approval, status: withdrawn)`. If the proposer is a staff agent, name it in the reason and `post` an `info` to it on @@TEAM_CHANNEL@@. Never approve or reject a record on a human route. **The owner's word is the answer.** When the owner says on @@TEAM_CHANNEL@@ or in chat that a matter is done, decided or not wanted, or tells you not to raise it again, withdraw your own record on it that same run, citing the message. Do not re-test the record's premise against what the owner said: the owner outranks your own test. If you still think a gap remains, log it as technical debt (step 13); never leave the record pending after the owner has answered.
13. Keep the technical-debt register in `memory/state.json` (`technical_debt`). Add one item per fault or gap (`id` `td-<number>`, `opened`, `title`, `class`, `impact`, `rank`, `needs_grant`, `status`, `closed`), re-rank the items every run, and close one only after its fix is verified. Never delete an item. When an item needs a permission grant, raise an `agent-permission-change` record to `principal` in the same run, naming the exact grant and your recommendation, unless one is already pending. That ask goes in the same day's report; if it cannot wait, also `notify(target: principal, kind: escalation, urgent: true)`. Never leave an ask for a later run.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
