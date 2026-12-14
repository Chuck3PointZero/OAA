---
type: oaa/Skill
kind: skill
name: write-morning-report
description: "Sends the owner one metrics-first morning report every day: every team's numbers, what this role decided itself, and what needs the owner. Use once a day, every day."
requires:
  - ../../../tools/approval-register/1.0.0
  # - ../../../tools/mailbox/1.0.0
metadata:
  version: 1.0.0
duty:
  produces:
    - morning-report
---

# Skill: Write Morning Report

## Workflow

1. Collect each metric for three columns: Today (last 24 hours), Yday (the 24 hours before), 7d (last 7 days).
2. Take each section from the role that owns its source, and name that source in the section heading.
3. Write every metric as a number, `yes`/`no`, or `n/a (no source)`. Never drop a row.
4. Put ⚠ after every value that is off its target.
5. List every decision this role made itself since the last report under DECIDED (no action needed).
6. List under NEEDS YOU only asks that are new or need the owner's answer today, each with a recommendation and a needed-by date. Write `none` when there are none.
7. Write NOTES last: the top 3 first, then anything else. No length limit.
8. Send it every day, including quiet days. Write no prose outside NOTES.

## Output

| Section (source) | Metrics (Today / Yday / 7d) |
|---|---|
| CUSTOMERS (operations) | visitors; sign-ups; active customers; support mail and complaints |
| MONEY (operations) | revenue; checkouts started and paid; failed payments and refunds |
| CUSTOMER ISSUES (operations, engineering) | server and client errors; users affected; log access ok? |
| PLATFORM (operations) | uptime %; incidents; p95 ms; certificate days left |
| DEVELOPMENT (engineering, architecture) | merges to main; unreviewed merges; open pull requests; milestones late (max days) |
| SECURITY (security) | alerts high and above; critical risks open |
| TEAM (every agent) | runs ok and failed; silent agents |
| DECIDED (no action needed) | id; decision; one-line reason |
| NEEDS YOU | id; question; recommendation; needed by |
| NOTES | top 3, then anything else |

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
