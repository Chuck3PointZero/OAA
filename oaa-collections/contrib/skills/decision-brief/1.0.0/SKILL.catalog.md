---
type: oaa/Skill
kind: skill
name: decision-brief
description: "Prepares a decision brief: options, costs, risks, a recommendation, and its assumptions and uncertainty."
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

# Skill: Decision Brief

## Workflow

1. State the decision in one sentence and who must make it (CTO, principal, or the client through the practice manager).
2. Gather the evidence from the ontology with `query_concept`: affected services, risks, spend, initiatives.
3. Write at least two options, and three where they exist. For each: cost (one-off and running), delivery time, risks, and reversibility.
4. Recommend one option. List the assumptions it depends on and say plainly what is uncertain. An option without evidence is labelled as such, never presented as fact.
5. Save the brief with `write_entity(kind: DecisionBrief)`.
6. `propose_record` with the brief in `details`, routed to whoever must decide.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
