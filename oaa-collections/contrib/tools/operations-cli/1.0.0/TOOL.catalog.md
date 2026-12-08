---
type: oaa/Tool
kind: tool
name: operations-cli
description: "Read-only operations on a live service through its operator CLI in remote mode (signed admin API), plus a deploy smoke test and a post-publish release check."
connector: mcp
auth: api-key
env: OPS_AGENT_KEY_FILE
provenance:
  source: "@@REPOSITORY@@ (operator CLI, remote mode)"
  proxy: server/proxy/proxy.py
concept-map: operations-cli
metadata:
  version: 1.0.0
authority:
  never:
    - probe-anything-but-the-site
    - run-anything-but-check-release
    - create-or-modify-tenant
    - rotate-or-revoke-key
    - change-limits-or-handles
    - delete-access-request
    - read-requester-contact-details
    - operate-without-remote-mode
---

# Tool: Operations CLI

## Connection

- **Server:** `server/proxy/proxy.py`, a standard-library Python MCP server. It runs the service's operator CLI from a local checkout (`@@LOCAL_CHECKOUT@@`, set with `OPS_CLI_DIR`) as `npx tsx src/cli.ts <read command> --json --remote <OPS_ADMIN_URL> --key-file <OPS_AGENT_KEY_FILE>`.
- **Remote mode:** every command is an Ed25519-signed request to `@@SERVICE_URL@@/v1/admin/*`. It is refused if it is more than a minute old or replayed, and written to the service's `admin_audit` table.
- **Auth:** `OPS_AGENT_KEY_FILE`, the agents' **own** operator private key, kept in the site's git-ignored `oaa/memory/`. The service attributes every agent action to that key in its audit log, separately from the owner's.
- **Smoke test:** `deploy_check` runs `scripts/check-deployment.sh` in the background (state in the site's git-ignored `oaa/memory/deploy-check.*`), so no call exceeds the 60-second tool-call limit. The test makes unauthenticated GETs against the live address and mints one short-lived try-it token. It needs no key.
- **Release check:** after a publish, the owner saves a file `oaa/memory/expected-release.json` holding `receipt` (the contents of the local `site/dist/release.txt`), optionally `stripe_mode` (`live` or `sandbox`; leave it out when billing is off), and optionally `dark` (default `["oauth", "worksheets"]`). Without the file, `release_check` reports identity as `NOT RUN`.

## Declared Functions

| Function | Description | Side-effecting |
|---|---|---|
| `list_tenants` | Tenants: id, handle, name, key count, allowed origins (feeds `Tenant`) | no |
| `tenant_limits` | A tenant's effective limits and their source | no |
| `list_handles` | Handles in use and holds in force | no |
| `list_access_requests` | Website access requests, reduced to non-personal fields (feeds `AccessRequest`) | no |
| `deploy_check` | The live-site smoke test: PASS/FAIL counts and lines. The test takes about a minute, so it runs in the background: a call returns `completed` or `cached` (a result under 10 minutes old), or `running` with the last completed result. When it says `running`, call again in about 30 seconds | no |
| `flag_probe` | The three production feature flags (billing, collaboration, email), seen from outside. A flag that is off makes its feature not exist, so its address answers 404 like any unknown address. Returns `present`, `absent` or `unknown` for each (an unreachable site or a 5xx is `unknown`, never `absent`), `checked_at`, and for billing the answer's `sandbox` value. It cannot tell `test` from `on`, except through billing's `sandbox`. Takes no argument. | no |
| `release_probe` | The live build's receipt (`GET /release.txt`): `fingerprint` (the first 12 characters of the source and site hashes), `features`, `revision`, and `error`. A changed fingerprint means a publish. | no |
| `release_check` | Post-publish check, read only. `identity`: the live build against the expected receipt in `oaa/memory/expected-release.json` (runs the repo's `scripts/check-release.mjs`); `oauth_dark`: five OAuth addresses must answer 404; `worksheets_dark`: the live receipt's worksheets mode must be absent or `off`. Each check is `PASS`, `FAIL`, `BLOCKED` or `NOT RUN`, and the overall result is `PASS`, `FAIL` or `BLOCKED`. | no |
| `health_probe` | One probe of the live site: `GET /health` (expects `{"ok":true}`), response time in milliseconds, and days left on the TLS certificate. Returns `ok`, `status`, `latency_ms`, `cert_days_left`, `checked_at`, and `error` when it failed. Takes no argument. | no |

## Enforcement

| never | Enforced by |
|---|---|
| probe-anything-but-the-site | `health_probe` takes no argument. The address is `OPS_ADMIN_URL`, which must be https. It follows no redirect, sends no credential, reads at most 512 bytes, and times out after 20 seconds. |
| create-or-modify-tenant | The proxy can only run `list`, `limits`, `handles`, and `requests`; it builds every command itself and accepts no command, flag, or path from the agent |
| rotate-or-revoke-key | Same: no key command is reachable |
| change-limits-or-handles | Same: no `set-*`, `clear-*`, or handle command is reachable |
| delete-access-request | Same: no `request-delete` or `request-status` is reachable |
| read-requester-contact-details | Access requests are reduced to `id`, `createdAt`, `status`, `organization`, `source`, the `utm*` tags, and `designPartner` before they leave the proxy; name, email, use case, and notes never do |
| (flag_probe) | `flag_probe` makes three GETs of fixed addresses (`/v1/billing/config`, `/workspace/`, `/v1/inbound/resend`) on `OPS_ADMIN_URL`, https only, no redirect followed, no credential sent, 512 bytes read, 20 second timeout; it needs no key and takes no argument |
| (release_probe, release_check) | Both take no argument and make GETs of fixed addresses only: `/release.txt` and five OAuth addresses (`/.well-known/oauth-authorization-server`, `/.well-known/openid-configuration`, `/.well-known/oauth-protected-resource/mcp`, `/oauth/jwks`, `/oauth/authorize`) on `OPS_ADMIN_URL`, https only, no redirect followed, no credential sent, 8 KiB read, 20 second timeout. Neither sends, posts or changes anything on the site. |
| run-anything-but-check-release | The one program `release_check` runs is `node <checkout>/scripts/check-release.mjs <site origin> <receipt file> [live or sandbox]`. The origin is fixed, the receipt comes only from `oaa/memory/expected-release.json` (owner-supplied, at most 16 KiB, with a receipt of at most 4096 bytes) and is written to a temporary file that is deleted afterward, and the script gets 120 seconds. |
| operate-without-remote-mode | Every call carries `--remote` with an https address and an empty `DATABASE_URL`, so the CLI can never fall back to local-database mode |

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
