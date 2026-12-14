---
type: oaa/Tool
kind: tool
name: live-test
description: "Runs the site's fixed live tests against the production @@COMPANY@@ service, on the test tenant only: the public surface, publishing, and collaboration inside one test project. Reached only by the deploy sentinel."
connector: mcp
auth: api-key
env: LIVE_TEST_TENANT_KEY_FILE
provenance:
  source: local
  proxy: server/proxy/proxy.py
concept-map: operations-cli
metadata:
  version: 1.0.0
authority:
  never:
    - test-outside-the-test-tenant
    - run-anything-but-the-fixed-suites
    - reveal-the-tenant-key
---

# Tool: @@COMPANY@@ Live Test

## Connection

- **Server:** `server/proxy/proxy.py`, a standard-library Python MCP server with one function, `live_test`.
- **Configuration:** in the site's `runner/.env`, `LIVE_TEST_TENANT` (the test tenant id) and `LIVE_TEST_PROJECT` (a collaboration project the human owner created in that tenant; leave it out and collaboration is reported as skipped). The tenant key is a file, named in `runner/.env` as `LIVE_TEST_TENANT_KEY_FILE`; its name must start with the tenant id (`<tenant>-<key id>.key`), as `operations-cli-write` writes it.
- **Background runs:** the suites take about two minutes, longer than a tool call may last. A call starts a detached run, waits up to 45 seconds, and answers `completed`, `running` or `not-run`. The result is kept in the site's git-ignored `oaa/memory/live-test.json` and reused for the same `run_key`.

## Declared Functions

| Function | Description | Side-effecting |
|---|---|---|
| `live_test` | Runs the three suites for a `run_key` and returns, for each, `PASS`, `FAIL`, `ERROR` or `SKIPPED`, the passed and total counts, the first three failures, and any skipped checks. `overall` is `FAIL` when any suite fails or errors. | yes: writes on the test tenant only |

## What the suites do

| Suite | Writes | Covers |
|---|---|---|
| `probe` | No (uses only the public try-it token) | Assets served against `/release.txt`, billing config, the demo token (no-store, 300 seconds, demo channel only), the billing and workspace pages, OAuth staying off |
| `publish` | About 12 messages in `release-test-pub` and `release-test-case` on the test tenant | Publish and read back, long poll, scope and permission refusals, size and input limits, presence, token expiry, bad credentials, and the same over MCP |
| `collaboration` | In the configured project: two agent cards, two tasks, two notebook revisions (restored), a checkpoint, two decision requests (canceled) | Agent directory, task claim, lease, completion and cancel, notebook revisions, checkpoint and handoff, decision create and cancel, refusals, and the same over MCP |

**Never covered, by design or for lack of fixtures:** approving a decision (human only), sign-in, real email and payments.

**Running out of room:** a project allows 50 checkpoints and about 180 edits of one record. Each run uses one checkpoint and two notebook edits, so after roughly 45 runs the checkpoint checks, and after roughly 85 the notebook checks, are reported as `SKIP` rather than run. Agent cards (200) and tasks (500) allow about 100 runs; after that the collaboration suite fails with a limit error and needs a new test project.

## Enforcement

| never | Enforced by |
|---|---|
| test-outside-the-test-tenant | Before a run, an agent token is minted with the key and its `tenant` claim must equal `LIVE_TEST_TENANT`; the key file's name must start with that tenant id. Otherwise nothing runs. The suites act only through tokens that key mints, so the service itself confines them to that tenant. |
| run-anything-but-the-fixed-suites | The one function takes only `run_key` (letters, digits, dot, underscore, hyphen, up to 80). The scripts and their arguments are fixed in the proxy. |
| reveal-the-tenant-key | The key is read from the file, passed to the suites as a file path, and replaced with `[key]` in anything captured. It is never returned or logged; the suites print no token and no key. |

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
