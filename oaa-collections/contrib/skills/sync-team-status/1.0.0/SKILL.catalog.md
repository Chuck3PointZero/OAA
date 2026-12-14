---
type: oaa/Skill
kind: skill
name: sync-team-status
description: "Builds the team's status from the trail its agents leave as they work, with no reports sent in. Use each run to see which agents are running, where the team keeps getting stuck, and which lessons are waiting on a reviewer."
requires:
  # - ../../../tools/team-memory/1.0.0
  - ../../../tools/approval-register/1.0.0
metadata:
  version: 1.0.0
duty:
  produces:
    - team-status
---

# Skill: Sync Team Status

## Workflow

1. Read each team node's `last-run` from its state file. Flag any agent whose last run is older than its schedule allows.
2. Count the default escalations logged through `approval-register` (the decision log) since the last run. Each one is a missing line in a role definition; list where they cluster.
3. List the Lessons Learned entries marked **[needs review]** and how long each has waited.
4. Write `team-status`: who is running, who is stalled, where the gaps are, and what is waiting on review.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
