---
type: oaa/Skill
kind: skill
name: delivery-report
description: "Produces the prioritized delivery report: what shipped, what is late or blocked, and which work lacks acceptance criteria."
requires:
  - ../../../tools/issue-reader/1.0.0
  - ../../../tools/github-read/1.0.0
  - ../../../tools/approval-register/1.0.0
  - ../../../tools/oaa-ontology/1.0.0
  - ../../../tools/team-channel/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - get-commit
    - get-file-contents
    - list-commits
    - list-issues
    - list-pull-requests
    - query-concept
    - add-issue-comment
    - post
    - propose-record
    - write-entity
  escalates:
    - data-source-unavailable
    - evidence-insufficient
---

# Skill: Delivery Report

## Workflow

1. Read the planned work: `list_issues` (label `initiative` for initiatives, the rest for tasks), and the "Next steps, in order" list in `ops/PLAN.md` with `get_file_contents`, until that list moves into issues.
2. Write each as `WorkItem` and `Initiative` with `write_entity`, including `days-since-update`, `has-acceptance-criteria`, `blocked-days`, `planned-end`, and `forecast-end`.
3. Read what actually shipped: publish commits and the commits before them (`list_commits`), and merged pull requests (`list_pull_requests`).
4. Run `query_concept` for `StaleWorkItem`, `MissingAcceptanceCriteria`, `BlockedInitiative`, and `ImminentBlockingMilestone`.
5. For each `MissingAcceptanceCriteria` issue, `add_issue_comment` asking for acceptance criteria.
6. Compare planned and forecast end dates against the launch milestones. Status text in `ops/PLAN.md` ("done", "uncommitted", "not yet published") is a claim, not evidence: before calling anything a slip, check the repository's history for the files it concerns (`list_commits`, `get_commit`) and their current contents (`get_file_contents`). If the work is already committed, the plan's text is stale: say so in your report instead of escalating. A slip raises your role escalation `plan-slip-detected`; the same defect reopened or recurring across publishes raises `repeated-defect-pattern`. Escalate each with `propose_record(kind: other, route: cto)`, with the evidence in `details`.
7. Publish the report to your memory for the CTO, ordered: problems needing intervention first, then shipped work, then the full status.
8. Pass up what needs intervention. If one or more items need intervention, `post` one `info` to `chief-technology-officer` (subject: `Delivery <date>: <n> open issues, <n> need intervention`). In the body, for each of the top three items, one block of plain `keyword: value` lines: `item:` (issue or PR number and title), `problem:`, `open days:` and `fix in progress:` (`yes` or `no`). Post nothing when no item needs intervention. This is the only post this skill makes, at most one per run.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
