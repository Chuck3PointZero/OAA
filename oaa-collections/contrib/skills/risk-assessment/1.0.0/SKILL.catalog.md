---
type: oaa/Skill
kind: skill
name: risk-assessment
description: "Maintains the risk register: each risk with severity, evidence, mitigation, and owner."
requires:
  - ../../../tools/oaa-ontology/1.0.0
  - ../../../tools/approval-register/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - query-concept
    - propose-record
    - write-entity
  escalates:
    - evidence-insufficient
---

# Skill: Risk Assessment

## Workflow

1. Collect risk signals from the ontology: `UrgentVulnerability`, `MajorIncident`, `UndocumentedProductionService`, missing tests on production services, `CostAnomaly`, and expiring vendor contracts.
2. For each new risk: title, severity, evidence, suggested mitigation, owner. A risk without evidence is not registered.
3. Write or update `Risk` with `write_entity`. Close risks whose evidence no longer holds.
4. Call `query_concept(CriticalOpenRisk)`. Each new result raises your role escalation `high-or-critical-risk`.
5. When a risk can only be accepted, not mitigated, `propose_record(kind: risk-acceptance, route: cto)`. Accepting it is never your decision.
6. Every escalation or risk-acceptance record covers exactly one risk, so each can be decided on its own: two risks are two records, never one.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
