---
type: oaa/Skill
kind: skill
name: repo-analysis
description: "Analyses each repository's code health - dependencies, tests, and structure."
requires:
  - ../../../tools/github-read/1.0.0
  - ../../../tools/oaa-ontology/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - get-file-contents
    - list-dependabot-alerts
    - write-entity
  escalates:
    - data-source-unavailable
    - evidence-insufficient
---

# Skill: Repo Analysis

## Workflow

1. For each `Repository`: read dependency manifests with `get_file_contents` and count outdated dependencies against `list_dependabot_alerts` and release data.
2. Estimate test coverage from coverage reports in the repository or CI artifacts. If none exist, record coverage as unknown, never as zero.
3. Note structural problems visible in the code: very large files, circular dependencies, duplicated modules, missing build or test configuration.
4. Update the `Repository` entity (`test-coverage-pct`, `outdated-dependencies`, `last-commit`) with `write_entity`.
5. Pass structural problems to `tech-debt-triage`.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
