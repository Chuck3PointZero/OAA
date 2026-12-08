---
type: oaa/Skill
kind: skill
name: review-agent-governance
description: "Reviews how agents are governed: role fit, authority limits, tool access and escalation paths. Use when an agent is added or changed, or on the periodic governance review."
requires:
  # - ../../../tools/repository/1.0.0
  # - ../../../tools/database/1.0.0
metadata:
  version: 1.0.0
duty:
  produces:
    - agent-governance-review
---

# Skill: Review Agent Governance

## Workflow

1. List the agents, the roles they fill and the skills and tools each one can reach.
2. Check each agent's authority against its role's never and escalates rules.
3. Flag tool access that is wider than the role needs.
4. Record findings and send control gaps along the security escalation path.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
