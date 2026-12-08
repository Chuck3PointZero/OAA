---
type: oaa/Skill
kind: skill
name: watch-deploy-health
description: "Runs the live smoke test and health probe, checks Dependabot and access requests, announces an outage or degradation on @@TEAM_CHANNEL@@ and to the principal, and wakes the role that does that work."
requires:
  - ../../../tools/operations-cli/1.0.0
  - ../../../tools/live-test/1.0.0
  - ../../../tools/github-read/1.0.0
  - ../../../tools/oaa-ontology/1.0.0
  - ../../../tools/team-channel/1.0.0
  - ../../../tools/notifier/1.0.0
  - ../../../tools/wake-queue/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - deploy-check
    - flag-probe
    - health-probe
    - list-access-requests
    - list-dependabot-alerts
    - live-test
    - release-check
    - release-probe
    - compile-schema
    - notify
    - post
    - wake
    - write-entity
  escalates:
    - data-source-unavailable
---

# Skill: Watch Deploy Health

Deterministic: compiled to `predicate-<agent>.py`, with no model at runtime. Its state is `memory/predicate-state.json` (`last_tick`, `last_status`, `seen_alerts`, `seen_requests`, `seen_flags`). The heartbeat runs it every 4 hours.

Status values: `healthy`, `degraded` (the smoke test fails but the site answers `/health`), `outage` (`/health` fails twice).

## Workflow

1. **Smoke test and probe.** `deploy_check`, calling it again every 30 seconds while its `status` is `running`, at most 6 times. Then `health_probe`. Write the probe as a `ProbeResult` with `write_entity` (call `compile_schema` first): `checked-at`, `healthy` (written as 1 or 0: the store cannot bind a boolean), `status`, `latency-ms`, `cert-days-left`. The ontology tool reports a failed write as ordinary text beginning `Error`, so check the result. A failed write is reported in the tick summary and does not stop the run.
2. **Decide the status.**
   - `/health` failed: wait 2 minutes and `health_probe` again (a fresh probe, because `deploy_check` reuses results under 10 minutes old). A second failure is `outage`; a pass means the first was a blip.
   - `/health` is fine but the smoke test has FAIL lines: `degraded`.
   - Otherwise `healthy`.
3. **Announce a change for the worse.** When the status becomes `outage`, or `degraded`, or goes from `degraded` to `outage`:
   - `post(type: status, to: all, refs: {item: deploy-health-watch})` on @@TEAM_CHANNEL@@, fixed format: subject `OUTAGE: <site> failing since <time>` or `DEGRADED: <site> smoke test failing`, and a body of the probe result and up to 5 FAIL lines;
   - `notify(target: principal, kind: escalation, urgent: true)` for an outage, `urgent: false` for degraded, with the same words;
   - `wake(role: operations-manager, reason: "<OUTAGE or DEGRADED>: <first failing check>", ref: "deploy_check")`.

   The @@TEAM_CHANNEL@@ post is a `status`, which the dispatcher ignores, so nobody is woken twice. A status that has not changed announces nothing again.
4. **Recovery.** When the status becomes `healthy` after `degraded` or `outage`: `post` a `RECOVERED` `status` (with `refs: {item: deploy-health-watch}`) to @@TEAM_CHANNEL@@, `notify(target: principal, kind: info)`, and `wake(role: operations-manager, reason: "RECOVERED: site passes again", ref: "deploy_check")`.
5. **Dependabot.** `list_dependabot_alerts(state: open)`. Each alert number not in `seen_alerts`: `wake(role: security-operations-manager, reason: "new Dependabot alerts: #<numbers>", ref: "dependabot")`, then add it to `seen_alerts`.
6. **Access requests.** `list_access_requests(status: new)`. Each request id not in `seen_requests`: add it, and if any were added, `wake(role: operations-manager, reason: "new access request(s): <count>", ref: "access-requests")`. The sentinel never messages anyone about a request itself: the operations manager classifies it first.
7. **Feature flags.** `flag_probe`. Compare each flag whose `state` is `present` or `absent`, and billing's `sandbox` value, with `seen_flags` in the state file. A flag that is `unknown` is skipped and its old value kept. When anything differs, call `flag_probe` again after 30 seconds: it counts as a flip only if the second answer agrees. On the first run, with no `seen_flags`, save them and announce nothing. For each flip: `post(type: status, to: all)` with subject `FLAG: <flag> is now <present or absent> in production` (for billing's sandbox value: `FLAG: billing sandbox is now <true or false>`) and a body giving the old and new values and "The architect is asked to record it in an ADR"; `notify(target: principal, kind: info)` with the same words; and `wake(role: enterprise-architect, reason: "flag change: <flag> now <value>", ref: "feature-flag")`. Then update `seen_flags`.
8. **A new build was published.** `release_probe` reads the live site's build receipt (`GET /release.txt`) and returns a `fingerprint`. Compare it with `seen_build` in the state file. On the first run, with no `seen_build`, save it and announce nothing. If the fingerprint is the same, announce nothing. If it changed, a publish happened: call `release_check`, which compares the live build with the expected receipt the owner left in `oaa/memory/expected-release.json` and checks that OAuth and worksheets are still dark. Then run the live tests: `live_test(run_key: <fingerprint>)` (`live-test`, test tenant only), calling it again every 20 seconds while its `status` is `running`, at most 15 times; on a forced run of an unchanged build add the tick's digits to the run key. A live suite that fails or errors makes the result `FAIL`. If the tests cannot run, say so; that alone does not fail. Then `post(type: status, to: all)` with subject `PUBLISHED: <site> build <first 12 characters of the fingerprint> <PASS, FAIL or BLOCKED> (<live tests passed, LIVE TESTS FAILED, or no live features tested>)` and a body that STARTS with `Result: <result>.`, then the `LIVE TESTS:` line with each suite's passed and total counts, the first live failure and anything skipped, then the old and new fingerprint, the status of each check (identity, OAuth dark, worksheets dark), this tick's smoke test result, and the first problem if there is one. What was not tested always comes first, never last; `notify(target: principal)` with kind `escalation` and `urgent: true` only for FAIL, otherwise kind `info`; for FAIL also `wake(role: operations-manager, reason: "PUBLISHED build <first 12 characters> failed: <first problem>", ref: "release_check")`. Save the new fingerprint as `seen_build` whatever the result, so one publish is announced once. A check with no expected receipt reports identity as NOT RUN and does not fail.
9. Save `last_tick`, `last_status`, `seen_alerts`, `seen_requests`, `seen_flags` and `seen_build`. A failed step is reported in the tick summary, and the other steps still run.

## Notes

- Every message is built only from the probe's and the smoke test's own fields, never from anything a visitor wrote.
- `DRILL`: when the environment variable `SENTINEL_DRILL` is set, steps 1 to 3 are replaced by one labelled `DRILL` announcement (@@TEAM_CHANNEL@@ `status` and an urgent notice, both marked DRILL) with no probe, no wake and no state change. It exists to test delivery.
- `SENTINEL_RELEASE_CHECK`: when the environment variable is set, step 8 runs `release_check` and announces `CHECKED: ...` this tick even if the build has not changed. Use it after leaving a new expected receipt, or to run the live tests on demand: `python heartbeat.py --force site-reliability-engineer`.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
