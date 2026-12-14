---
type: oaa/Skill
kind: skill
name: baseline-assessment
description: "Builds and refreshes the technology baseline - repositories, services, and how they run in production."
requires:
  - ../../../tools/github-read/1.0.0
  - ../../../tools/operations-cli/1.0.0
  - ../../../tools/oaa-ontology/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - deploy-check
    - flag-probe
    - get-file-contents
    - list-commits
    - list-tenants
    - query-concept
    - compile-schema
    - write-entity
  escalates:
    - data-source-unavailable
    - evidence-insufficient
---

# Skill: Baseline Assessment

## Workflow

1. Call `compile_schema`.
2. Read the repository with `get_file_contents`: `README.md`, `package.json`, `ops/PLAN.md` ("Architecture as built", "Risks and known gaps"), `ops/FINDINGS.md`, and `src/`. Use `list_commits` for recent activity.
3. Identify services and components from the code and the plan: the gateway process, the database seam (Postgres or PGlite), the realtime engines (which are built, which have never run), the website, and the operator CLI and admin API. For each, record whether it runs in production and whether it is documented.
4. Confirm what is live with `deploy_check` (if it answers `running`, call it again in about 30 seconds) and `list_tenants`. Read the production feature flags with `flag_probe`: billing, collaboration and email are each `present`, `absent` or `unknown`, and billing carries a `sandbox` value. An `unknown` flag keeps its last recorded value.
   `list_tenants` shows the customers: record them as facts. A tenant appearing or disappearing is normal and is never a finding, an escalation or a work item. Do not ask anyone about a tenant.
   When you were woken with a reason beginning `flag change`, do steps 1, 4 and 7 only, and do step 7 for the flags before anything else.
5. Write `Repository` and `Service` entities with `write_entity`.
6. Call `query_concept(UndocumentedProductionService)`. Each result raises your role escalation `undocumented-system-found`.
7. Compare with the previous baseline in your memory. A changed architecture (new service, removed service, new datastore or engine) raises `architecture-change-detected`. Do the same for the flags: keep `flags: billing=<state>; collaboration=<state>; email=<state>; billing-sandbox=<true or false>` in your memory `notes`. The first time, record them and raise nothing. After that, any difference raises `architecture-change-detected`, and per ADR 0019 you propose the architecture-decision record (`adr-tracking`) in this same run, not a later one. A run that finds a difference and files nothing has breached that rule and says so in its status.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
