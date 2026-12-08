---
type: oaa/Skill
kind: skill
name: spend-analysis
description: "Analyses technology spend for the current period from ERPNext."
requires:
  - ../../../tools/frappe-api/1.0.0
  - ../../../tools/approval-register/1.0.0
  - ../../../tools/oaa-ontology/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - frappe-list-purchase-invoices
    - write-entity
  escalates:
    - data-source-unavailable
    - evidence-insufficient
---

# Skill: Spend Analysis

## Workflow

1. `frappe_list_purchase_invoices` for the current and previous period, and for the trailing twelve months.
2. Write `CostLine` entities (each expense category, with its prior amount and change) and `Vendor` entities (each supplier, with its trailing-twelve-month cost) with `write_entity`.
3. List the largest cost lines, the fastest-growing categories, and the largest suppliers over the trailing twelve months.
4. Publish the spend report to your memory for the CTO.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
