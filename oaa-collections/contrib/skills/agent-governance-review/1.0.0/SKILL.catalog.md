---
type: oaa/Skill
kind: skill
name: agent-governance-review
description: "Reviews a client's own AI agents - what each may do, which actions need approval, how they are evaluated - using the OAA authority model as the framework."
requires:
  - ../../../tools/github-read/1.0.0
  - ../../../tools/approval-register/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - get-file-contents
    - search-code
    - propose-record
  escalates:
    - data-source-unavailable
    - evidence-insufficient
---

# Skill: Agent Governance Review

## Workflow

1. Inventory the client's agents from the repositories and documents they have shared (`search_code`, `get_file_contents`): prompts, tool configurations, credentials in use, schedules.
2. For each agent, write down in OAA terms:
   - **owns:** what it is accountable for;
   - **decides:** what it does without a human;
   - **escalates:** what it hands to a human;
   - **never:** what must be impossible, and whether anything actually enforces it.
3. Flag every gap: actions with no owner, `never` rules nothing enforces, shared or over-broad credentials, no evaluation of output quality, no cost tracking.
4. Recommend changes in priority order: least privilege, approval gates, evaluations, monitoring.
5. Prepare the result with skill `decision-brief` and `propose_record(kind: agent-governance, route: practice-manager)`.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
