---
type: oaa/Skill
kind: skill
name: verification-check
description: "Verifies that completed tasks meet their acceptance criteria, using the client's CI and review state."
requires:
  - ../../../tools/github-read/1.0.0
  - ../../../tools/issue-reader/1.0.0
  - ../../../tools/oaa-ontology/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - list-issues
    - list-pull-requests
    - pull-request-read
    - add-issue-comment
    - write-entity
  escalates:
    - data-source-unavailable
    - evidence-insufficient
---

# Skill: Verification Check

## Workflow

1. `list_issues` for tasks created from approved records that are now in review or done.
2. For each, find the linked pull request (`list_pull_requests`) and read its CI status and reviews with `pull_request_read` (`method: get_status`, then `method: get_reviews`).
3. Check each acceptance criterion against the evidence: CI checks passed, the required review is present, and the described behaviour is covered by tests or a reviewer's confirmation.
4. Update each task with `write_entity(kind: WorkItem)`. If every criterion is met, comment on the issue (`add_issue_comment`) with the evidence. If not, comment with exactly which criterion failed.
5. Include what you verified (issue numbers and pass or fail) in this run's team-sync `status` post.
6. When every task for an approved record is verified, the release is ready: raise your role escalation `release-candidate-ready`. Each task in `StaleWorkItem` whose status is `blocked` raises `work-blocked`.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
