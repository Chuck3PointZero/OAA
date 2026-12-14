---
type: oaa/Tool
kind: tool
name: operations-cli-write
description: "Gated tenant administration on the live @@COMPANY@@ service: add a key, set or clear limits, set origins, change handles, set an access request's status. Each call needs an approved register record that names that exact action. Reached only by the operations manager."
connector: mcp
auth: api-key
env: OPS_AGENT_KEY_FILE
provenance:
  source: github.com/@@REPOSITORY@@ (operator CLI, remote mode)
  proxy: server/proxy/proxy.py
concept-map: operations-cli
metadata:
  version: 1.0.0
authority:
  never:
    - write-without-approved-record
    - reuse-an-approval
    - create-tenant
    - revoke-key
    - suspend-or-resume-tenant
    - retire-handle
    - delete-access-request
    - change-email-settings
    - show-a-new-api-key
    - operate-without-remote-mode
---

# Tool: @@COMPANY@@ Ops Write

The write half of the @@COMPANY@@ operator tools. `operations-cli` is the read half and stays read only.

## Connection

- **Server:** `server/proxy/proxy.py`, a standard-library Python MCP server. It runs the @@COMPANY@@ operator CLI from the local checkout (`OPS_CLI_DIR`) as `npx tsx src/cli.ts <command> --json --remote <OPS_ADMIN_URL> --key-file <key file>`. The proxy builds every command itself.
- **Remote mode:** every command is an Ed25519-signed request to `@@SERVICE_URL@@/v1/admin/*`, written to the service's `admin_audit` table under the signing key's id.
- **Auth:** `OPS_WRITE_KEY_FILE`. When it is not set the proxy uses `OPS_AGENT_KEY_FILE`, the agents' existing key, which the owner says is full access (grandfathered). @@COMPANY@@ also supports a separate `:write` key (`ops/ADMIN-SCOPES.md`); once one is issued, set `OPS_WRITE_KEY_FILE` to it and narrow the read tool's key to `:read`. No code change is needed.
- **Who:** only the `coo`. The proxy checks `OAA_AGENT`, which the runner sets, and the site's validation fails if any other role reaches this tool.

## How an approval works

1. The operations manager proposes a register record: `kind: other`, route `cto`, a plain explanation, and exactly one line `TENANT-ADMIN-ACTION: {"function": "...", "args": {...}}`. `args` is the call's arguments without `record_id`.
2. An approver decides it: the CTO (inside the bound below), or the owner, or the principal's delegate.
3. The operations manager calls the function with that `record_id` and the same arguments. The proxy reads the record itself. It refuses unless the record is approved, was proposed by the operations manager, was approved by someone else who is allowed to, and the action line matches the call exactly.
4. The proxy creates a one-use ledger file before it acts (`oaa/memory/tenant-admin-used/<record-id>.json`). A second use is refused. A call that fails after that point has still spent the approval: propose a new record.

**What the CTO may approve** is set in `server/bounds.json` (owner decision 2026-11-16): adding a key, clearing a limit, setting an access request's status, origins, and all three handle changes; and setting a limit only up to twice the service default (`agent_limit_caps`, one cap per limit name, taken from the defaults of a plain tenant; lowering is always inside the bound). A limit above its cap needs the owner or the PMO. A record that an agent approved outside the bound does nothing: the proxy refuses it.

## Declared Functions

| Function | Description | Side-effecting |
|---|---|---|
| `tenant_add_key` | `rotate-key` without `--revoke-old`. Older keys keep working. The new key is written to `oaa/memory/tenant-keys/<tenant>-<key id>.key` (git-ignored) and never returned; the answer has the key id and the file name | yes |
| `tenant_set_limit` | `set-limit`: limit name to number, from the twelve known names | yes |
| `tenant_clear_limit` | `clear-limit` for named limits. `--all` is not available | yes |
| `tenant_set_origins` | `set-origins`: up to 10 origins, each `https://host[:port]` or `http://localhost[:port]`, or `none` | yes |
| `tenant_rename_handle` | `rename-handle`, with optional grace and cool-down days (0 to 365) | yes |
| `tenant_reserve_handle` | `reserve-handle`, with an optional plain-text reason | yes |
| `tenant_release_handle` | `release-handle` | yes |
| `request_set_status` | `request-status`: `contacted`, `approved`, `rejected` or `spam`, with an optional plain-text note | yes |

## Enforcement

| never | Enforced by |
|---|---|
| write-without-approved-record | Every function needs `record_id`; the proxy reads the register record and checks status, kind, proposer, approver and action line before it runs anything |
| reuse-an-approval | An exclusive-create ledger file per record id; a second use is refused, and a failed call still spends the approval |
| create-tenant, revoke-key, suspend-or-resume-tenant, retire-handle, delete-access-request, change-email-settings | Not in the proxy's table, so no such function exists; the proxy accepts no command, flag or path from the agent |
| show-a-new-api-key | The key goes to a file; no function returns it, the ledger does not store it, and CLI error text never includes the CLI's output |
| operate-without-remote-mode | Every call carries `--remote` with an https address and an empty `DATABASE_URL`, so the CLI cannot fall back to local-database mode |

Arguments are validated values: tenant references, handles, origins, limit names and numbers, and plain text are each checked against a fixed pattern, and any argument not in a function's schema is refused.

## Tests

`python oaa/tools/operations-cli-write/server/proxy/test_write_gate.py` runs offline: the CLI is replaced by a recorder and the register, ledger and key folders are temporary, so no tenant or real record is touched.

## Not tested live

No write has been run against the live service. The first live use should be one change the owner approves and watches.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
