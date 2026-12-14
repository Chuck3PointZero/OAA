---
type: oaa/Role
kind: role
name: site-reliability-engineer
description: "Watches deploys and service health and raises incidents when checks fail."
requires:
  - ../../../skills/watch-deploy-health/1.0.0
  - ../../../skills/delivery-metrics/1.0.0
metadata:
  version: 1.0.0
  standards:
    onet:
      id: "15-1244.00@31.0"
      match: guess
authority:
  owns:
    - deploy-health-watch
  decides:
    - announce-outage
    - announce-flag-change
    - wake-agent-with-pending-work
  never:
    - assess-or-accept-risk
---

# Role: Site Reliability Engineer

A deterministic role: its steps are defined precisely enough to run without judgement. It runs the live smoke test and a health probe, checks for new Dependabot alerts and new access requests, and **announces** an outage or degradation itself, on @@TEAM_CHANNEL@@ and to the principal, without waiting for any model. It wakes the operations manager for outages, recoveries and new requests, and the security lead for new Dependabot alerts. Writing it up and assessing it stay with them.

## Memory

State file: `memory/role-site-reliability-engineer.json`. Its schema is not written yet.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
