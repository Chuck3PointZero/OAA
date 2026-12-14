---
type: oaa/Tool
kind: tool
name: oaa-ontology
description: "The site's shared memory - the OAA ontology compiler and SQLite entity store that skills write to and query derived concepts from."
connector: mcp
provenance:
  source: github.com/@@REPOSITORY@@ (ontology server)
  proxy: server/proxy/proxy.py
metadata:
  version: 1.0.0
authority:
  never:
    - use-store-outside-site
    - rewrite-ontology-artifacts
---

# Tool: OAA Ontology

## Connection

- **Server:** the OAA ontology MCP server (`OAA_ONTOLOGY_SERVER`, default `@@OAA_ONTOLOGY_PATH@@`), behind the enforcement proxy `server/proxy/proxy.py`, which always roots it at this site's `oaa/` folder.
- **Store:** `oaa/memory/ontology.db` (git-ignored; client data).

## Declared Functions

| Function | Description | Side-effecting |
|---|---|---|
| `compile_schema` | Open the ontology store and apply the schema | yes |
| `write_entity` | Persist an entity's current field values | yes |
| `query_concept` | Read a base entity or derived concept, with the SQL applied | no |
| `get_concepts` | List the ontology's entities, derived concepts, and properties | no |

## Enforcement

| never | Enforced by |
|---|---|
| use-store-outside-site | The proxy starts the server rooted at this site's `oaa/` folder and removes `rootDir` and `outputPath` from every call, so `oaa/memory/ontology.db` is the only store an agent can reach |
| rewrite-ontology-artifacts | `compile_ontology` and `validate_ontology` are not offered; `ONTOLOGY.md` and `schema.sql` are rebuilt by a maintainer from the `.rel` sources |

## Notes

The server rejects entity kinds and fields not declared in the compiled ontology. That is upstream behaviour the agents rely on, not a site rule.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
