---
type: oaa/Skill
kind: skill
name: cost-anomaly-detection
description: "Finds spend changes the ledger does not explain."
requires:
  - ../../../tools/frappe-api/1.0.0
  - ../../../tools/approval-register/1.0.0
  - ../../../tools/oaa-ontology/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - frappe-list-gl-entries
    - query-concept
    - propose-record
  escalates:
    - data-source-unavailable
---

# Skill: Cost Anomaly Detection

## Workflow

1. After `spend-analysis` has written the current `CostLine` entities, call `query_concept(CostAnomaly)`.
2. For each anomaly, read its ledger entries with `frappe_list_gl_entries` for that account and period, then look for an explanation in the ontology: a new service in the baseline, a deployment spike, or an initiative that started this period.
3. If an explanation is found, record it in the report as a likely cause, labelled as such. Only the practice manager decides that a cost is explained.
4. Each anomaly still unexplained raises your role escalation `cost-anomaly`: `propose_record(kind: budget, route: cto)` with the ledger line and the change in `details`.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
