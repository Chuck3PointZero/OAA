---
type: oaa/Tool
kind: tool
name: issue-reader
description: "Reads GitHub Issues on the @@COMPANY@@ repository and adds comments; cannot create, change, close, or delete any issue."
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
    - create-or-change-work-items
    - delete-issues
    - close-issues
    - access-repository-outside-site-allowlist
---

# Tool: Issue Reader (GitHub Issues)

## Connection

- **Server:** GitHub's hosted MCP server (`https://api.githubcopilot.com/mcp/`) with only the `issues` toolset, bridged to stdio with `mcp-remote`.
- **Auth:** `GITHUB_ISSUES_TOKEN`, a fine-grained personal access token on `@@REPOSITORY@@` only. Comments need Issues write on the token.
- **Enforcement proxy:** `server/proxy/proxy.py` (standard-library Python). `server/mcp.json` launches the proxy, and the proxy launches the vendor server.
- **Conventions on the @@COMPANY@@ repository:**
  - an **initiative** is an issue labelled `initiative`;
  - a **task** is an issue that names its initiative (`Part of #N`);
  - incidents carry the label `incident`; tech debt carries the label `tech-debt`;
  - everything the agents open carries the label `agent`.
- **Only the program manager creates or changes issues**, through `issue-writer`.

## Declared Functions

| Function | Description | Side-effecting |
|---|---|---|
| `list_issues` | List issues by state and label (feeds `WorkItem`; label `initiative` feeds `Initiative`) | no |
| `issue_read` | Read one issue: `method` `get`, `get_comments`, `get_sub_issues`, or `get_labels` | no |
| `search_issues` | Search issues; the query must include `repo:@@REPOSITORY@@` | no |
| `list_issue_types` | List issue types | no |
| `add_issue_comment` | Add a new comment to an issue or pull request | yes |

## Enforcement

| never | Enforced by |
|---|---|
| create-or-change-work-items | `issue_write` and `sub_issue_write` are not on the proxy's `ALLOW`; `add_issue_comment` with `comment_id` or `reaction` is refused |
| delete-issues | No delete function in the proxy's `ALLOW` |
| close-issues | No function that changes an issue's state is on the `ALLOW` |
| access-repository-outside-site-allowlist | The proxy refuses any call naming another owner/repo, and any `search_issues` query without `repo:@@REPOSITORY@@`; the token covers only this repository too |

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
