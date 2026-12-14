---
type: oaa/Skill
kind: skill
name: outcome-verification
description: "Measures a Model C engagement's outcome against its agreed baseline and target."
requires:
  - ../../../tools/oaa-ontology/1.0.0
  - ../../../tools/frappe-api/1.0.0
  - ../../../tools/github-read/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - actions-list
    - frappe-list-gl-entries
    - query-concept
    - write-entity
  escalates:
    - data-source-unavailable
    - evidence-insufficient
---

# Skill: Outcome Verification

## Workflow

1. Read the Engagement's `package`, `baseline`, and `target` with `query_concept(Engagement)`.
2. Measure the same quantity the baseline measured, in the same way:
   - cloud-spend reduction -> monthly cost from `frappe_list_gl_entries` for the same expense accounts;
   - delivery improvement -> the `delivery-metrics` definition used for the baseline, from `actions_list` (`method: list_workflow_runs`).
3. Report the measured value, the change from baseline, and progress toward target.
4. List other changes in the period that could explain the result (new services, business changes, seasonality). The report never attributes the whole change to the engagement without evidence.
5. Record the measured value with `write_entity(kind: Engagement)` and publish the result to your memory for the CTO.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
