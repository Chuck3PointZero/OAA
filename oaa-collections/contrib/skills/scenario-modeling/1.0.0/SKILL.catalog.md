---
type: oaa/Skill
kind: skill
name: scenario-modeling
description: "Models the cost of alternative plans - vendors or priorities - for decision briefs."
requires:
  - ../../../tools/frappe-api/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - frappe-list-purchase-invoices
  escalates:
    - evidence-insufficient
---

# Skill: Scenario Modeling

## Workflow

1. Start from the current spend (`frappe_list_purchase_invoices` for the trailing twelve months, by supplier) and the options in the decision being prepared.
2. For each option, project one-off cost and monthly running cost over 12 months. Show the arithmetic and the inputs.
3. Mark every assumed number as an assumption, with its source.
4. Return the comparison to the skill that asked for it (usually `decision-brief`). This skill never decides between options.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
