---
type: oaa/Skill
kind: skill
name: operational-incident-response
description: "Confirms an outage the deploy sentinel found, writes it up with a likely cause and a recommended action, and follows it to recovery; never changes production."
requires:
  - ../../../tools/operations-cli/1.0.0
  - ../../../tools/github-read/1.0.0
  - ../../../tools/oaa-ontology/1.0.0
  - ../../../tools/approval-register/1.0.0
  - ../../../tools/notifier/1.0.0
  - ../../../tools/team-channel/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - deploy-check
    - health-probe
    - list-commits
    - query-concept
    - compile-schema
    - notify
    - post
    - propose-record
    - write-entity
  escalates:
    - data-source-unavailable
    - evidence-insufficient
---

# Skill: Operational Incident Response

Run this when woken for an outage or a recovery. The deploy sentinel has **already told the owner and @@TEAM_CHANNEL@@**; your part is the write-up.

## Workflow

1. Call `compile_schema` once to open the ontology store, if you have not already this run. Then run `deploy_check` and `health_probe`. If `deploy_check` answers `running`, call it again in about 30 seconds, up to three times. Every FAIL line is a signal.
2. Read recent publishes with `list_commits`: where the host deploys by publish commits, the commit before the failure is the first suspect.
3. Write the `Incident` with `write_entity`: `title`, `level`, `opened-at`, `resolved`, and `likely-cause` (the evidence, **labelled a hypothesis** until confirmed).
4. Call `query_concept(MajorIncident)`. Each result raises your role escalation `sev1-or-sev2-outage`, filed with `propose_record(kind: other, route: cto)`.
5. Follow up on the sentinel's notice: `notify(target: principal, kind: info)` and one `post(type: info, to: all)` on @@TEAM_CHANNEL@@, each giving the likely cause and the recommended action. The usual action is "republish the last good commit", which only the owner can do. You never change production.
6. When the sentinel reports recovery, close the `Incident`: `resolved`, `resolved-at`, `duration-minutes`, and a one-line review.
7. When server logs are needed, say so plainly. There is no log API, so the practice manager supplies them.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
