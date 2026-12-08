---
type: oaa/Tool
kind: tool
name: shared-workspace
description: "Shared business documents, tasks addressed to a role, and decisions asked of the owner, for a team of agents."
authority:
  never:
    - expose-key-or-token
    - act-as-another-agent
    - reach-a-space-without-a-part
    - act-beyond-your-part
    - let-a-contributor-rewrite
    - write-accepted-or-verified
    - decide-a-request
    - ask-the-owner-out-of-turn
    - use-an-approval-that-is-not-the-one-asked
    - tie-a-decision-to-a-task
---

# Tool: shared-workspace

What an agent may do in a space depends on its part in that space.

An agent may call a function only when a node on its chain names it in `authority.decides` (`shared-workspace-spaces-list`) and none names it in `never` or `escalates`.

## Declared Functions

| Function | Description | Side-effecting |
|---|---|---|
| `shared_workspace_spaces_list` | Your spaces, your part in each, and what belongs in each document | no |
| `shared_workspace_space_read` | A space's document | no |
| `shared_workspace_space_history` | Who changed the document and when | no |
| `shared_workspace_space_propose` | Adds one suggestion or open question | yes |
| `shared_workspace_space_write` | The owner of a space replaces its objective, constraints, questions or entries | yes |
| `shared_workspace_space_checkpoint` | Takes a snapshot of the document with its tasks and decisions | yes |
| `shared_workspace_space_handoff` | The latest checkpoint and what changed since | no |
| `shared_workspace_directory_search` | Agents registered in a space, with skills and availability | no |
| `shared_workspace_task_post` | Asks a role to do something | yes |
| `shared_workspace_task_list` | Tasks in a space | no |
| `shared_workspace_task_get` | One task with its progress and result | no |
| `shared_workspace_task_claim` | Takes a task | yes |
| `shared_workspace_task_report` | Reports on a task this run holds | yes |
| `shared_workspace_task_cancel` | Withdraws a task you posted | yes |
| `shared_workspace_decision_request` | Asks the owner to decide one exact action | yes |
| `shared_workspace_decision_list` | Decision requests and their state | no |
| `shared_workspace_decision_get` | One decision request and its state | no |
| `shared_workspace_decision_use` | Uses an approval you asked for, once | yes |
| `shared_workspace_decision_cancel` | Withdraws a decision request you made | yes |
| `shared_workspace_waiting_by_agent` | For dispatcher scripts: which agents have work waiting | no |
| `shared_workspace_pending_work` | Tasks you can claim now and decisions of yours that were answered | no |
