---
type: oaa/Skill
kind: skill
name: delivery-metrics
description: "Defines and computes the delivery metrics (DORA) once, for every role that needs them."
requires:
  - ../../../tools/github-read/1.0.0
  - ../../../tools/issue-reader/1.0.0
  - ../../../tools/oaa-ontology/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - list-commits
    - list-issues
    - write-entity
  escalates:
    - data-source-unavailable
---

# Skill: Delivery Metrics

## Workflow

1. Definitions (the only place they are defined):
   - **Deployment:** a publish to production. Where the host publishes from the repository, that is the host's publish commit on `main`, not a CI run.
   - **Deployment frequency:** deployments per week.
   - **Lead time for changes:** hours from the first commit after the previous deployment to this deployment.
   - **Change failure rate:** deployments followed within 24 hours by an issue labelled `incident`, divided by all deployments.
   - **Time to restore:** minutes from an `incident` issue being opened to the next deployment that fixes it.
2. `list_commits` on `main` for the last 30 days. Write each publish commit as `Deployment` with `write_entity` (`deployed-at`, `lead-time-hours`).
3. `list_issues` labelled `incident` for the same period, to mark `failed` and `recovery-minutes`.
4. Compute the four metrics from the `Deployment` entities. Report each with its trend against the previous 30 days.
5. If there are no publish commits in the period, report zero deployments instead of estimating, and raise `data-source-unavailable` only if the repository itself cannot be read.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
