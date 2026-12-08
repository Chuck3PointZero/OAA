---
type: oaa/Skill
kind: skill
name: due-diligence-report
description: "Assembles a technical due diligence report for an investor or acquirer from the architecture, security, delivery, and spend findings."
requires:
  - ../../../tools/oaa-ontology/1.0.0
  - ../../../tools/notifier/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - query-concept
    - notify
  escalates:
    - data-source-unavailable
    - evidence-insufficient
---

# Skill: Due Diligence Report

## Workflow

1. Confirm `baseline-assessment`, `repo-analysis`, `risk-assessment`, `vulnerability-review`, and `spend-analysis` have run. Raise `data-source-unavailable` for any that has not.
2. Read the findings with `query_concept`. Structure the report: architecture and scalability; code quality and maintainability; security posture; delivery capability; technology spend and vendor dependence; key-person risk visible in commit history.
3. For each area give a rating, the evidence behind it, and the material risks. Separate verified findings from statements the client made but that could not be verified.
4. List red flags first.
5. `notify(target: practice-manager, kind: briefing-for-release)`. The practice manager decides what is shared with the investor.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
