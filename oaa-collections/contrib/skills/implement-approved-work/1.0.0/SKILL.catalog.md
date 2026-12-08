---
type: oaa/Skill
kind: skill
name: implement-approved-work
description: "Turns one approved work record and its agent issues into a branch and a pull request for human review, and never merges."
requires:
  - ../../../tools/approval-register/1.0.0
  - ../../../tools/issue-reader/1.0.0
  - ../../../tools/github-read/1.0.0
  - ../../../tools/github-pr/1.0.0
  - ../../../tools/team-channel/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - get-record
    - list-issues
    - create-branch
    - create-or-update-file
    - create-pull-request
    - push-files
---

# Skill: Implement Approved Work

Woken with a work record ID as its reason. Before anything else, the record must be an approved `kind: work` record in the register. Any other record, or a missing one, stops the run.

## Workflow

1. **Check the record.** `get_record` with the ID from the wake reason. If the record is not `status: approved` with `kind: work`, stop and post an `info` message on @@TEAM_CHANNEL@@ saying so. Create no branch.
2. **Read the issues.** `list_issues` with label `agent` and the record's ID in the body or title. Read each issue's body and comments. Use only the files and changes those issues name.
3. **Scope check.** If the issues ask for more than the record approves, or name no concrete change, stop and escalate `scope-exceeds-approved-record` or `work-unclear` to `chief-technology-officer`. Do not guess.
4. **Create the branch.** `create_branch` named `agent/<record-id>-<slug>`, from the default branch. Never write to `main` or any other protected branch.
5. **Commit the change.** `push_files` or `create_or_update_file`, on that branch only, one logical change per run. If a required secret or configuration value is missing, stop and escalate `needs-secret-or-configuration`.
6. **Open the pull request.** `create_pull_request` with `head` set to the `agent/` branch. The body cites the record ID, the issue numbers, and what was not run or tested. Never merge.
7. **Hand off.** Post a `handoff` on @@TEAM_CHANNEL@@ to `engineering-program-manager`, with the pull request number as `refs.issue` and the record ID as `refs.record`.

## Notes

Nothing here is persisted except the branch, the commits and the pull request, so a rerun for the same record must first check whether its branch already exists, and continue from it rather than start a second one.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
