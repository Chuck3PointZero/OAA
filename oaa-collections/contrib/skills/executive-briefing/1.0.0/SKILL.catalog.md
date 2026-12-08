---
type: oaa/Skill
kind: skill
name: executive-briefing
description: "Drafts the Monday technology briefing for the client executive and sends it to the practice manager for release."
requires:
  - ../../../tools/oaa-ontology/1.0.0
  - ../../../tools/approval-register/1.0.0
  - ../../../tools/notifier/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - list-records
    - query-concept
    - compile-schema
    - notify
  escalates:
    - data-source-unavailable
    - evidence-insufficient
---

# Skill: Executive Briefing

## Workflow

1. Run only on the Monday run. Call `compile_schema`.
2. Collect from the ontology (`query_concept`) and the approval register (`list_records(status: pending, route: practice-manager)`):
   - **Business alignment:** which initiatives support current objectives; which have lost justification; which decisions are blocking progress (`PendingApproval` routed to practice-manager).
   - **Engineering delivery:** what shipped last week; what is behind (`BlockedInitiative`, `StaleWorkItem`); dependencies that threaten releases.
   - **Risk:** new vulnerabilities (`UrgentVulnerability`), reliability concerns (`MajorIncident`), decisions needing executive approval (`CriticalOpenRisk`).
   - **Financial performance:** cost changes and unexplained increases (`CostAnomaly`).
   - **Launch:** milestones and their status (`BlockingMilestone`, `ImminentBlockingMilestone`); the access-request funnel by source and campaign, and design-partner interest (`NewAccessRequest`, `DesignPartnerLead`).
   - **Recommended actions:** three priorities for the week; decisions required from the client; actions the agents can take within current permissions; risks requiring human review.
3. Write plainly for a non-technical executive. Label every uncertain statement.
4. `notify(target: practice-manager, kind: briefing-for-release)` with the briefing. The practice manager decides whether and how it reaches the client. You never send it to the client yourself.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
