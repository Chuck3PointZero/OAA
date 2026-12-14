---
type: oaa/Skill
kind: skill
name: roadmap-planning
description: "Keeps the technology roadmap aligned with the client's stated business objectives and flags initiatives that have lost their justification."
requires:
  - ../../../tools/issue-reader/1.0.0
  - ../../../tools/github-read/1.0.0
  - ../../../tools/oaa-ontology/1.0.0
  - ../../../tools/approval-register/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - get-file-contents
    - list-issues
    - query-concept
    - propose-record
    - write-entity
  escalates:
    - data-source-unavailable
    - evidence-insufficient
---

# Skill: Roadmap Planning

## Workflow

1. Read current initiatives: `list_issues` labelled `initiative`, plus "Next steps, in order", "Phases", and the "Decision log" in `ops/PLAN.md` (`get_file_contents`).
2. Write each initiative with `write_entity(kind: Initiative)`, including `business-objective` as recorded on the project.
3. Call `query_concept(BlockedInitiative)` and `query_concept(StaleWorkItem)`.
4. Rank initiatives by contribution to the client's objectives. Mark any initiative with no stated business objective as "lost justification".
5. Reorder priorities inside the approved roadmap yourself. For anything that would add, drop, or re-scope an initiative, prepare a decision brief (skill `decision-brief`) and `propose_record(kind: budget or other, route: practice-manager)`.
6. Keep the ranked roadmap in your memory for the daily report and the weekly briefing.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
