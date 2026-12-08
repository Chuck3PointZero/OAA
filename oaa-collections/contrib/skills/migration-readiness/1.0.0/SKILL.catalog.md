---
type: oaa/Skill
kind: skill
name: migration-readiness
description: "Assesses whether a proposed migration (platform, datastore, framework) is ready, and what it would cost and risk."
requires:
  - ../../../tools/github-read/1.0.0
  - ../../../tools/oaa-ontology/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - get-file-contents
    - query-concept
    - write-entity
  escalates:
    - data-source-unavailable
    - evidence-insufficient
---

# Skill: Migration Readiness

## Workflow

1. State the migration: from what, to what, and why.
2. Map everything affected from the baseline (`query_concept` for `Service` and `Repository`): services, repositories, integrations, and data stores. Read the code that will move with `get_file_contents`.
3. Identify blockers: unsupported dependencies, missing tests around the code being moved, undocumented behaviour.
4. Estimate effort, running-cost change, and the risk of each phase. Define a rollback point for each phase.
5. Record the assessment against the proposed decision with `write_entity(kind: ArchitectureDecision)`.
6. Give a readiness verdict (ready, ready with conditions, or not ready) with the evidence.
7. Hand the result to skill `decision-brief`, routed as your role's escalations require.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
