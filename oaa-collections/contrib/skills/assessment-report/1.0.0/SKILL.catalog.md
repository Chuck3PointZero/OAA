---
type: oaa/Skill
kind: skill
name: assessment-report
description: "Assembles the Technology Assessment (the health check): the technology baseline, risks, and spend combined into one prioritized report."
requires:
  - ../../../tools/operations-cli/1.0.0
  - ../../../tools/oaa-ontology/1.0.0
  - ../../../tools/approval-register/1.0.0
  - ../../../tools/notifier/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - deploy-check
    - list-tenants
    - query-concept
    - notify
    - propose-record
  escalates:
    - data-source-unavailable
    - evidence-insufficient
---

# Skill: Assessment Report

## Workflow

1. Confirm the CTO's `baseline-assessment`, the security lead's `risk-assessment`, and the FinOps lead's `spend-analysis` have run for this engagement. If any has not, raise `data-source-unavailable` naming it.
2. From the ontology, with `query_concept`, assemble:
   - **Architecture:** services, documentation gaps (`UndocumentedProductionService`), top tech debt by rank.
   - **Delivery:** deployment frequency, failure rate, recovery time (from `delivery-metrics`).
   - **Risk:** `CriticalOpenRisk`, `UrgentVulnerability`, open incidents.
   - **Spend:** `CostAnomaly`, largest vendors.
   - **Live service:** a fresh `deploy_check`, and the tenants and limits in force (`list_tenants`).
   - **Launch readiness:** every `BlockingMilestone`, with what must be true before it, and whether it is.
3. Rank the findings by business impact into a remediation plan with three horizons: now, this quarter, later.
4. State what the assessment could not see (systems without access, undocumented constraints). This is a required section.
5. `notify(target: practice-manager, kind: briefing-for-release)` with the report, and `propose_record(kind: other, route: practice-manager)` asking the client to agree on priorities.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
