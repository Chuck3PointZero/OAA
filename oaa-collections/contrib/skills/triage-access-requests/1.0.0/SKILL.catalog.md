---
type: oaa/Skill
kind: skill
name: triage-access-requests
description: "Classifies new access requests from non-personal fields, tells the owner, and tells the Marketing Lead through @@APPROVER@@ on @@TEAM_CHANNEL@@; never contacts a requester."
requires:
  - ../../../tools/operations-cli/1.0.0
  - ../../../tools/oaa-ontology/1.0.0
  - ../../../tools/notifier/1.0.0
  - ../../../tools/team-channel/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - list-access-requests
    - query-concept
    - compile-schema
    - notify
    - post
    - write-entity
  escalates:
    - data-source-unavailable
---

# Skill: Triage Access Requests

## Workflow

1. `list_access_requests(status: new)`. The fields are `id`, `createdAt`, `status`, `organization`, `source`, `utmSource`, `utmMedium`, `utmCampaign`, `designPartner`. Names, emails and free text never reach you.
2. Call `compile_schema` once to open the ontology store (every ontology call fails with "store not initialised" until you do, and that is not a reason to escalate). Then call `query_concept(AccessRequest)`. A request is **already triaged** when its id is in that result with a non-empty `triage-class`. **Skip every already-triaged request completely: do not classify it, do not write it again, and never mention it in a notice or a message**, even though @@COMPANY@@ still lists it as `new`. If every request is already triaged, this skill is finished: send no notice and no message.
   For each request that is **not** already triaged, classify it with this **ordered rule**: the first line that matches wins.
   1. **test:** the organization, source or campaign contains a test marker: "test", "qa" or "automated".
   2. **spam:** the organization, the source and every `utm` field are **all empty**. Nothing else is spam: **any non-empty source, even a single word such as "friend" or a person's name, is not spam.**
   3. **design-partner:** `designPartner` is true.
   4. **real:** everything else.

   Write each with `write_entity(kind: AccessRequest, id: <the request id>, fields: {...})` using exactly these property names: `status`, `received-at`, `days-waiting`, `organization`, `source`, `campaign`, `design-partner-interest`, `triage-class`. The store cannot bind a boolean, so write `design-partner-interest` as `1` or `0`. `triage-class` is one of `real`, `test`, `spam`, `design-partner`. The ontology tool reports a failed write as ordinary text beginning `Error`: read the result, and fix the call once rather than retrying it unchanged.
3. `notify(target: practice-manager, kind: info)`: one message per run listing **only the requests you triaged in this run**: each one's reference, class, organization, source and campaign, design-partner flag, days waiting, and a recommended action (for example "reply; design-partner interest" or "mark as test"). Use `urgent: true` only when a request is a design partner.
4. **Marketing Lead, through @@APPROVER@@.** If any request you triaged **in this run** is **real** or **design-partner**, `post(type: info, to: @@APPROVER@@, subject: "New access request(s): <count>", refs: {})`. Never send a test or spam request.

   Body, one line per request: `<reference>: <class>, organization=<organization>, source=<source>, campaign=<campaign>, waiting <days> days.` End with: `Please pass this to the Marketing Lead. The owner is following up; no reply is needed.` Names, emails and free text are never in it, because you never receive them. It informs; it asks for nothing and authorizes nothing.
5. Never mark a request in this skill, reply to anyone, or ask for details. Setting a request's status is done only through skill `apply-approved-tenant-change`, on an approved record. There is no reply-time target, so nothing is escalated for waiting. Each request's days waiting appears in your daily report section.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
