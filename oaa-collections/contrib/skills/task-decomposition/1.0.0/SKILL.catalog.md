---
type: oaa/Skill
kind: skill
name: task-decomposition
description: "Turns an approved decision into tracked tasks with acceptance criteria, within the engagement's execution limit."
requires:
  - ../../../tools/approval-register/1.0.0
  - ../../../tools/issue-reader/1.0.0
  - ../../../tools/issue-writer/1.0.0
  - ../../../tools/oaa-ontology/1.0.0
  - ../../../tools/team-channel/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - list-issues
    - list-records
    - query-concept
    - issue-write
    - post
    - write-entity
  escalates:
    - data-source-unavailable
    - evidence-insufficient
---

# Skill: Task Decomposition

## Workflow

1. `list_records(status: approved)`. Select approved records of kind `work` or `architecture-decision` that have no tasks yet: `list_issues` labelled `agent` shows the tasks already created, each citing its record ID.
2. Call `query_concept(WithinTierLimit)`. If the client's Engagement is not in it, raise your role escalation `execution-limit-reached` and stop.
3. Break the decision into tasks. Each task gets a title, a description that cites the approval record ID, and acceptance criteria that can be checked.
4. `issue_write` with `method: create` for each task on `@@REPOSITORY@@`, with `labels` including `agent` and the body citing the approval record ID. Assign to the human developer named in the decision, or leave unassigned for the client's team lead.
5. Track dependencies between tasks in the issue descriptions.
6. Update the Engagement's `executions-this-month` with `write_entity`.
7. Post one `handoff` on `@@TEAM_CHANNEL@@` (`post`) per record you broke down: the issue numbers created, with `refs.record` set to the record ID.
8. Work that has no approved record is never created. A request for it raises `unapproved-work-requested`.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
