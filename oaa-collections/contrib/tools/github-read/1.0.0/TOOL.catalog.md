---
type: oaa/Tool
kind: tool
name: github-read
description: "Read-only access to the client's GitHub repositories, pull requests, workflow runs, and security alerts."
connector: mcp
auth: bearer
env: GITHUB_READ_TOKEN
provenance:
  source: api.githubcopilot.com/mcp (GitHub's hosted MCP server)
  status: third-party
  proxy: server/proxy/proxy.py
concept-map: github
metadata:
  version: 1.0.0
authority:
  never:
    - read-secrets
    - access-repository-outside-site-allowlist
---

# Tool: GitHub (read)

## Connection

- **Server:** GitHub's hosted MCP server (`https://api.githubcopilot.com/mcp/`), bridged to stdio with `mcp-remote`, in read-only mode (`X-MCP-Readonly: true`), toolsets `repos`, `pull_requests`, `actions`, `code_security`, `dependabot`. Issues belong to `issue-reader` and `issue-writer`. No Docker.
- **Auth:** `GITHUB_READ_TOKEN`, a fine-grained personal access token with **read-only** repository permissions on `@@REPOSITORY@@` only. It has no Secrets permission.
- **Enforcement proxy:** `server/proxy/proxy.py` (standard-library Python). `server/mcp.json` launches the proxy, and the proxy launches the vendor server.

## Declared Functions

| Function | Description | Side-effecting |
|---|---|---|
| `get_file_contents` | Read a file or directory (code, READMEs, ADRs, manifests) | no |
| `list_branches` | List branches | no |
| `list_commits` | List commits on a branch | no |
| `get_commit` | Read one commit | no |
| `list_tags` | List tags | no |
| `list_releases` | List releases | no |
| `search_code` | Search code; the query must include `repo:@@REPOSITORY@@` | no |
| `list_pull_requests` | List pull requests | no |
| `pull_request_read` | Read a pull request: `method` `get`, `get_files`, `get_status` (the client's CI status), `get_reviews`, `get_review_comments`, `get_comments`, `get_commits`, `get_check_runs`, or `get_diff` | no |
| `actions_list` | List CI workflows, runs, or jobs (`method` `list_workflows`, `list_workflow_runs`, `list_workflow_jobs`, or `list_workflow_run_artifacts`), if any. a host that deploys by publish commits is read with `list_commits` instead | no |
| `actions_get` | Read one workflow, run, or job (`method` `get_workflow`, `get_workflow_run`, `get_workflow_job`, or `get_workflow_run_usage`; logs and artifacts are refused) | no |
| `list_dependabot_alerts` | List dependency alerts (feeds `Vulnerability`) | no |
| `get_dependabot_alert` | Read one dependency alert | no |
| `list_code_scanning_alerts` | List code-scanning alerts | no |
| `get_code_scanning_alert` | Read one code-scanning alert | no |

## Enforcement

| never | Enforced by |
|---|---|
| access-repository-outside-site-allowlist | The proxy refuses any call naming another owner/repo, and any `search_code` query without `repo:@@REPOSITORY@@`; the token covers only this repository too |
| read-secrets | Secret-scanning functions are not in the proxy's `ALLOW`, because their results include the secret value; `get_job_logs` is not allowed and `actions_get` refuses `get_workflow_run_logs_url` and `download_workflow_run_artifact`, because CI logs and artifacts can print secrets; the token has no Secrets permission |

## Notes

This tool is read-only by construction: the proxy's `ALLOW` holds read functions only, the server runs in read-only mode, and the token is read-only. That is a property of the capability, not a `never` rule, because `never` rules compose across every tool an agent reaches; a "never write" here would also forbid the writes `github-pr` exists for.


The allowlist names the functions of the GitHub MCP server as published. On first connect, compare the vendor's tool list with `ALLOW` in `server/proxy/proxy.py`; a renamed upstream function stays hidden until `ALLOW` is updated.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
