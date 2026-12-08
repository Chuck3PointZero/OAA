---
type: oaa/Tool
kind: tool
name: github-pr
description: "Opens branches and pull requests on the client's GitHub repositories for review by humans; can never merge."
connector: mcp
auth: bearer
env: GITHUB_PR_TOKEN
provenance:
  source: api.githubcopilot.com/mcp (GitHub's hosted MCP server)
  status: third-party
  proxy: server/proxy/proxy.py
concept-map: github
metadata:
  version: 1.0.0
authority:
  never:
    - merge-pull-request
    - push-to-default-branch
    - change-repo-settings
    - access-repository-outside-site-allowlist
    - write-outside-agent-branch
---

# Tool: GitHub (pull requests)

## Connection

- **Server:** GitHub's hosted MCP server (`https://api.githubcopilot.com/mcp/`), bridged to stdio with `mcp-remote`, with the `repos` and `pull_requests` toolsets. No Docker.
- **Auth:** `GITHUB_PR_TOKEN`, a fine-grained personal access token with Contents and Pull requests write on `@@REPOSITORY@@` only. It has no Administration permission.
- **Enforcement proxy:** `server/proxy/proxy.py` (standard-library Python). `server/mcp.json` launches the proxy, and the proxy launches the vendor server.

## Declared Functions

| Function | Description | Side-effecting |
|---|---|---|
| `create_branch` | Create a working branch named `agent/<record-id>-<slug>` | yes |
| `push_files` | Commit files to a working branch; never to a protected branch | yes |
| `create_or_update_file` | Commit one file to a working branch; never to a protected branch | yes |
| `create_pull_request` | Open a pull request for human review; cite the approval record ID | yes |

## Enforcement

| never | Enforced by |
|---|---|
| write-outside-agent-branch | The proxy refuses `create_branch`, `push_files`, and `create_or_update_file` on any branch not named `agent/...`, and `create_pull_request` whose `head` is not a `agent/...` branch |
| merge-pull-request | Not in the proxy's `ALLOW`; a human merges every pull request |
| push-to-default-branch | The proxy refuses `push_files` and `create_or_update_file` when `branch` is `main`, `master`, `develop`, or `production` |
| access-repository-outside-site-allowlist | The proxy refuses any call naming another owner/repo; the token covers only this repository too |
| change-repo-settings | No settings function in the proxy's `ALLOW`; no Administration permission on the token |

## Notes

The proxy is the enforcement for both `merge-pull-request` and `push-to-default-branch`. If GitHub-side enforcement is wanted later, give the agents a separate GitHub account and protect `main` against that account.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
