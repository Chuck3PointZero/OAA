---
type: oaa/Tool
kind: tool
name: issue-writer
description: "Creates and updates GitHub Issues on the @@COMPANY@@ repository for approved work; never closes or deletes. Reached only by the program manager."
connector: mcp
auth: bearer
env: GITHUB_ISSUES_TOKEN
provenance:
  source: api.githubcopilot.com/mcp (GitHub's hosted MCP server, issues toolset)
  status: third-party
  proxy: server/proxy/proxy.py
concept-map: github-issues
metadata:
  version: 1.0.0
authority:
  never:
    - close-issues
    - delete-issues
    - create-unlabelled-work-item
    - access-repository-outside-site-allowlist
---

# Tool: Issue Writer (GitHub Issues)

## Connection

- **Server:** GitHub's hosted MCP server (`https://api.githubcopilot.com/mcp/`) with only the `issues` toolset, bridged to stdio with `mcp-remote`.
- **Auth:** `GITHUB_ISSUES_TOKEN`, a fine-grained personal access token with Issues read and write on `@@REPOSITORY@@` only.
- **Enforcement proxy:** `server/proxy/proxy.py` (standard-library Python).
- **Who reaches it:** only skills of the `engineering-program-manager` role. The site's validation fails if any other role's skill allows this tool.

## Declared Functions

| Function | Description | Side-effecting |
|---|---|---|
| `issue_write` | `method: create`: create a task from an approved record, with `labels` including `agent` and a body citing the record ID. `method: update`: change the title, body, labels, or assignees of an issue; never its state | yes |

## Enforcement

| never | Enforced by |
|---|---|
| close-issues | The proxy refuses `state: closed`, `state_reason`, and `duplicate_of`; humans close issues |
| delete-issues | No delete function exists on the server's issues toolset, and only `issue_write` is on the proxy's `ALLOW` |
| create-unlabelled-work-item | The proxy refuses `method: create` without the `agent` label |
| access-repository-outside-site-allowlist | The proxy refuses any call naming another owner/repo; the token covers only this repository too |

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
