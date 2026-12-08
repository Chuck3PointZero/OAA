---
type: oaa/Tool
kind: tool
name: wake-queue
description: "Asks the site's heartbeat to run another agent before its next scheduled run, within the site's rerun limits."
connector: local
provenance:
  source: local
  vendored: server/proxy/proxy.py
metadata:
  version: 1.0.0
authority:
  never:
    - wake-self
    - wake-unknown-or-disabled-agent
    - exceed-wake-budget
    - write-runner-state-directly
---

# Tool: Wake Queue

## Connection

- **Server:** `server/proxy/proxy.py`, a standard-library Python MCP server.
- **Store:** the runner's own database, `runner/state.db` (git-ignored), through `runner/runstate.py`. The heartbeat is the only thing that launches agents: a wake is a request it honours on its next tick, one agent at a time, within `runner/run_policy.json`.
- **Caller identity:** `OAA_AGENT`, set by `runner/src/run.ts`.

## Declared Functions

| Function | Description | Side-effecting |
|---|---|---|
| `wake` | Queue one wake: `agent`, `reason` (plain text: letters, digits, spaces, and `. , : ; ( ) / # _ -` or an apostrophe), optional `ref` (a record ID or issue). Returns `queued`, `already-pending`, or the rule that refused it. | yes |
| `list_wakes` | Recent wakes, newest first, optionally by `status` (`PENDING`, `LAUNCHED`, `FAILED`, `EXPIRED`). A pending wake says why it is waiting (minimum gap, hourly limit, or daily budget). | no |

## What happens to a wake

1. The heartbeat's next tick (hourly) launches it once the rerun limits allow: at least `min_gap_minutes` since the agent's last start, fewer than `max_runs_per_hour` starts in the last hour, and fewer than `max_wakes_per_day` wake runs today.
2. Until then it stays `PENDING`. It is never dropped; after `wake_expiry_hours` it becomes `EXPIRED` and never runs.
3. The woken agent's run prompt says who woke it, why, and the `ref`.

## Enforcement

| never | Enforced by |
|---|---|
| wake-self | `agent` must differ from `OAA_AGENT`; without `OAA_AGENT` every call is refused |
| wake-unknown-or-disabled-agent | `agent` must be in `runner/CRON.json` and enabled |
| exceed-wake-budget | Refused once that agent has `max_wakes_per_day` wakes requested today (UTC); the heartbeat also counts wake runs against the same budget |
| write-runner-state-directly | No function takes SQL, a path, or a status. This server only inserts wake rows; the heartbeat is the only other writer. Only one pending wake per agent can exist (`ux_wake_pending` in `runner/migrations/001_state.sql`) |

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
