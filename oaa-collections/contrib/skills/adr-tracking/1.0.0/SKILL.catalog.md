---
type: oaa/Skill
kind: skill
name: adr-tracking
description: "Tracks architecture decisions as records, proposes new ones to the CTO, and proposes the work to build each approved one."
requires:
  - ../../../tools/github-read/1.0.0
  - ../../../tools/approval-register/1.0.0
  - ../../../tools/oaa-ontology/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - get-file-contents
    - list-records
    - read-decision-log
    - propose-record
    - write-entity
  escalates:
    - evidence-insufficient
---

# Skill: ADR Tracking

## Workflow

1. Read the site's decision log with `read_decision_log` (INDEX.md, and individual ADRs by number). Write each architecture decision as `ArchitectureDecision` with `write_entity`, with its status.
2. When the baseline or a delivery need calls for a new decision, prepare it with skill `decision-brief`: options, cost impact, reversibility, whether production is affected, and stated uncertainty. Check the repository (`get_file_contents`) for evidence; never change it.
3. Write it as `ArchitectureDecision(status: proposed, proposed-by: you)`, then `propose_record(kind: architecture-decision, route: cto)` with the brief in `details`.
4. When the decision is approved (by the CTO inside its bounds, or by the owner), the register writes its ADR file and updates INDEX.md itself. Never write or edit the decision log, and never mark your own proposal approved.
5. Approving an architecture decision sets direction; it does not authorize the work to build it. For each approved `architecture-decision` record, `list_records` to see whether a `work` record citing it already exists (pending, approved, or rejected). If none does, `propose_record(kind: work, route: cto)`:
   - **subject:** `Work: <decision title> (implements <architecture-decision record ID>)`;
   - **details:** the tasks needed to build the decision, each with acceptance criteria a reviewer can check against the repository or CI; their order and dependencies; what is out of scope; and the evidence and uncertainty behind the estimate.
   
   Propose each decision's work once. Never propose work for a decision that is not approved, and never start the work yourself: the program manager creates tasks only after this `work` record is approved.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
