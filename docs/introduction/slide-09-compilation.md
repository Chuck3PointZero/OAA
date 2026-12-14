# Slide 9 — Compilation: compile_agent and validate_graph

**Title:** Compilation: From Source Nodes to Running Agent
**Tagline:** `compile_agent` builds the prompt. `validate_graph` checks the whole org. It also says whether each agent's `AGENTS.md` is current.

---

## Key Message

Compilation is what turns a directory of Markdown files into a running agent. `compile_agent` walks the chain for one agent and emits its runtime system prompt. `validate_graph` audits the entire graph for structural violations. It also reports any agent whose `AGENTS.md` no longer matches its chain.

---

## `compile_agent`

Triggered by calling the `@oaa/harness` MCP tool `compile_agent(agentPath)`.

**What it does:**
1. Walks AGENT → ROLE(s) → SKILL(s) → TOOL(s) following every `requires`/`fills` edge
2. Composes authority at each layer (never unions, decides unions, escalates unions)
3. Writes `AGENTS.md` — the agent's complete runtime system prompt
4. Writes `mcp-config.json` — the tool server configuration for this agent's run
6. If `models: [tiny]` is set: writes `AGENTS.orig.md` backup and returns `compactNeeded: true`

**Inputs:** the path to the agent's `AGENT.md`
**Outputs:** `AGENTS.md`, `mcp-config.json`

---

## `validate_graph`

Triggered by calling `validate_graph()` (no argument — walks the whole graph).

**What it checks:**
- Ownership conflicts: two nodes claiming `owns` over the same resource
- Upward edges: a skill or tool requiring a role or agent (forbidden)
- Out-of-date prompt: a node changed but the agent's `AGENTS.md` was not recompiled
- Missing nodes: a `requires` path that does not resolve to an existing file

**Use before shipping:** run `validate_graph` in CI to catch structural violations before they reach production.

---

## Is the agent current?

`validate_graph` compiles each agent's chain in memory and compares it with the `AGENTS.md` on disk, ignoring the `Generated:` line. A difference means a node changed after the last compile: run `compile_agent` again. Commit `AGENTS.md` with the node change, so `git log` shows the prompt and its source together.

---

## The `@oaa/harness` MCP Server

The harness exposes all compile and run operations as MCP tools:

| Tool | Purpose |
|---|---|
| `compile_agent` | Walk chain, write AGENTS.md + mcp-config.json |
| `validate_graph` | Full structural audit of the whole OAA graph |
| `get_status` | Current agent status and last compile metadata |
| `get_ontology` | Read ONTOLOGY.md for the current agent |
| `run_agent` | Execute a compiled agent (reads AGENTS.md as system prompt) |
| `get_compact_prompt_template` | Pass 2 compact rewriting template for `models: [tiny]` agents |

---

## Speaker Notes

- Emphasize the sequence: write source nodes, then `compile_agent`, then `validate_graph`, then commit.
- If a developer edits a ROLE.md and forgets to recompile, `validate_graph` catches the stale hash and fails. CI should gate on `validate_graph` passing.
- `run_agent` reads `AGENTS.md` and passes it as the system prompt — so you can test a compiled agent immediately without leaving the MCP interface.
- The compact rewrite flow (Pass 2) is separate from compilation: `compile_agent` writes `AGENTS.orig.md` and returns `compactNeeded: true`; the caller then calls `get_compact_prompt_template` and re-runs the rewriting step to produce the final slim `AGENTS.md`.
