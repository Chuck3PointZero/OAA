# Templates

In the OAA skill these are `assets/templates/`. In a company they are `.oaa/templates/`, copied verbatim
by `bootstrap.prompt.md`, and every path in `.oaa/INSTRUCTIONS.md` assumes that location.


Copy a template to its TYPED filename (ROLE.template.md -> ROLE.md) - the .template suffix exists only so this skill bundle does not itself contain typed root files.
Copy the matching template when creating a node; never write frontmatter from memory.
Resolve every {{placeholder}}; delete guidance comments; omit (do not empty) unused fields.

| Template | Use for |
|---|---|
| AGENT.template.md | A runner filling one or more roles |
| ROLE.template.md | An accountability with decision rights and escalation thresholds |
| SKILL.template.md | A procedure (agentskills.io-compatible) |
| TOOL.template.md | A single named tool - the default; one TOOL.md per server or capability |
| examples/ | One filled example of every kind and every `executor`, as a small company that validates clean (see its README). Read it for shape; do not copy from it. |
