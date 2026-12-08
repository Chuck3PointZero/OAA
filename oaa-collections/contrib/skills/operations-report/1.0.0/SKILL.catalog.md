---
type: oaa/Skill
kind: skill
name: operations-report
description: "Writes the daily operations report and posts it to the CTO on @@TEAM_CHANNEL@@: uptime, incidents, sign-ups by state, days waiting. The CTO includes it in the daily report."
requires:
  - ../../../tools/support-desk/1.0.0
  - ../../../tools/oaa-ontology/1.0.0
  - ../../../tools/team-channel/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - list-requests
    - query-concept
    - compile-schema
    - post
  escalates:
    - evidence-insufficient
---

# Skill: Operations Report

## Workflow

1. Call `compile_schema` once to open the ontology store, if you have not already this run. Then read the day's facts from the ontology:
   - **uptime:** `query_concept(ProbeResult)`, the rows from the last 24 hours: the share that are healthy, the slowest latency, and the days left on the certificate;
   - **incidents:** `query_concept(Incident)`, open and closed in the last 24 hours;
   - **support:** `list_requests(which: open)` (`support-desk`): requests open, the oldest in days, how many are stale (name each one's category and handler), held as suspect, and screened as spam in the last day;
   - **sign-ups:** `query_concept(AccessRequest)`: counts by `status` and `triage-class`, each request's organization and days waiting, and the oldest unanswered one.
2. Write the report: a one-line status first, then at most five bullets, then the detail below a `Details` line. Plain text. There is no reply-time target, so report days waiting without judging it.
3. `post(type: info, to: cto, subject: "Operations report <date>: <status line>")` on @@TEAM_CHANNEL@@, with the report as the body. The CTO includes it in its daily report to the owner. Keep a copy in your `memory/state.json`.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
