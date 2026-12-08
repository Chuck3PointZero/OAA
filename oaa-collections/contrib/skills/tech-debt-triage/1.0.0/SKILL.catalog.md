---
type: oaa/Skill
kind: skill
name: tech-debt-triage
description: "Maintains a ranked technical debt inventory with the business impact of each item."
requires:
  - ../../../tools/github-read/1.0.0
  - ../../../tools/issue-reader/1.0.0
  - ../../../tools/oaa-ontology/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - get-file-contents
    - list-commits
    - list-issues
    - write-entity
  escalates:
    - evidence-insufficient
---

# Skill: Tech Debt Triage

## Workflow

1. Collect candidate items from `repo-analysis`, open issues labelled `tech-debt` (`list_issues`), the "Hardening backlog" and "Risks and known gaps" in `ops/PLAN.md` (`get_file_contents`), and fix commits that follow a publish (`list_commits`).
2. For each item, write the business impact in one sentence: what it slows down, risks, or costs. An item whose impact cannot be stated is not added.
3. Estimate the effort in days and assign a severity.
4. Rank the items by impact against effort. Items that threaten an upcoming release go to the top.
5. Write each as `TechDebtItem` with `write_entity`, including `rank`.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
