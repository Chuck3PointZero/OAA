# OAA node rules: complete list (CTO, 4 Dec 2026)

## A. The model
1. There's one primitive with four kinds: `agent`, `role`, `skill` and `tool`.
2. Every node has `type`, `kind`, `name` and `description`. `type` matches `kind`. `name` is lowercase and hyphenated and matches its folder. `description` is the node's summary, at most one paragraph.
3. `requires` is the single mechanism for linking nodes. It points down only: agent to role, role to skill, skill to tool.
4. The filename (`AGENT.md`, `ROLE.md`, `SKILL.md` or `TOOL.md`) is the node's identity. A node is either a directory or a flat `<name>.<kind>.md` file, never anything else. A catalog entry adds `.catalog` before `.md` (`AGENT.catalog.md`, `ROLE.catalog.md`, `SKILL.catalog.md` or `TOOL.catalog.md`) so it is clearly OAA's catalog and is never read as a live node.
5. A node declares only the fields in this hierarchy:
    - **Every node:** `type`, `kind`, `name` and `description` (required); `requires`, `authority` and `duty` (optional). `duty` holds `produces`, `watches` and `advises`.
    - **Agent:** `executor`, `models`, `metadata.schedule` and `metadata.remote`.
    - **Tool:** `connector` (required), `env` and `concept-map`; `models` and `layer` when `connector` is `local`; `auth` when `connector` is `api`; `provenance` (required) when `connector` is `api` or `mcp`.
    - **Live file:** `metadata.collection`.
    - **Catalog entry:** `metadata.version` and `metadata.standards`.
6. Leave out any field that has no content. Never leave one empty.
7. Build from the bottom up: tools first, then skills, roles and agents. Every `requires` path has to point to a node that already exists.
8. `AGENTS.md`, `COMPANY.md` and the other generated files are never edited by hand.

## B. Authority
9. Any node kind may declare `owns`, `decides`, `escalates` and `never`. Identifiers are lowercase and hyphenated, and they're reused with the exact same spelling everywhere. A tool may own things like its operating environment, but never company data.
10. All four combine down the chain: every node's entries count, and no node can remove another node's entry.
11. When entries conflict, `never` beats `escalates`, which beats `decides`. Anything nobody names goes to a human, and each of those is logged through the `approval-register` tool, whose data is in the site's `oaa/memory/decisions/`.
12. A node can only narrow authority, never widen it.
13. Each constraint lives on exactly one node and is never repeated on a second one "for safety".
14. A tool's `never` can only name something the tool can see in the call itself. Anything like "without approval" belongs on the role.
15. A role states only the authority it needs itself, never its skills' authority combined.

## C. Body
16. Add a section only because this node needs it. A node with just frontmatter is valid.
17. The body never repeats frontmatter, including `description`, so there's no mission line or summary. Prose goes in the body only when the node needs more than the one-paragraph `description`.
18. No org chart, reporting lines, role groups, governance or "Used by" lines.
19. A node that has `owns` has memory; a node without `owns` has none. Each such node keeps its own state file in the agent's `memory/` folder, named `<kind>-<name>.json`, for example `memory/role-chief-technology-officer.json` or `memory/tool-mailbox.json`. The state file holds the state of what the node owns. The node's `## Memory` section gives its schema. The roll-up of all state schemas goes in the `.rel`.
20. Skills have `## Workflow`, plus `## Knowledge` when they carry copied text.
21. A tool's body covers only what would surprise a maintainer.
22. Every node ends with `## Lessons Learned`, and it's always the last section. Coding agents can add lessons learned to any node as needed, newest first. A lesson that suggests changing the frontmatter still gets written, but is marked **[needs review]** so a reviewer can make the change.

## D. Format
23. The catalog entry and the live file are two files in one format. Their wording is the same and is never changed. Deploying fills in the `@@KEY@@` placeholders, and only the preambles may differ: the catalog entry carries the full PCF and reference metadata, and the live file carries a reference back to its catalog entry.
24. Identifiers have no company prefix. `@@COMPANY@@` appears only where prose needs the real company name.
25. `requires` paths include the version folder, like `../../../skills/<name>/<version>`.
26. A live file's `metadata` holds the `collection` string, pointing back to its catalog entry, plus `schedule` and `remote` on an agent. A catalog entry has no `collection` and holds `version` and `standards` instead. The full mapping lives in the collection's map file.
27. Live files and node bodies contain no standards codes, so no PCF, O*NET or headcount paths.
28. Node files contain no licensing, credits, source links, commits or "Copied from" lines. All of that lives in the licensing file, `THIRD-PARTY-LICENSES/`.
29. `duty.produces` is what a node makes and `duty.advises` is what it's consulted on. These four fields are the RACI map: `owns` is A plus R in `authority` (the node is accountable and also responsible), `duty.produces` is R (makes the item), `duty.advises` is C, and `duty.watches` is I. `duty.produces` grants no authority. Many nodes can produce an item; only one owns it. A node that owns an item may also produce it.
30. Escalation names stay the same as in the source, with no added `-to-cfo` style endings.
