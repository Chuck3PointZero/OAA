---
type: oaa/Tool
kind: tool
name: ontology
description: "The organization's shared memory: entities that skills write, and concepts derived from them that skills read."
authority:
  never:
    - use-store-outside-site
    - rewrite-ontology-artifacts
---

# Tool: ontology

A store is opened with ontology_compile_schema once in each session, before anything is written or read.

An agent may call a function only when a node on its chain names it in `authority.decides` (`ontology-compile-schema`) and none names it in `never` or `escalates`.

## Declared Functions

| Function | Description | Side-effecting |
|---|---|---|
| `ontology_compile_schema` | Opens the store and applies the schema | yes |
| `ontology_write_entity` | Writes an entity's current field values | yes |
| `ontology_query_concept` | Reads an entity or a derived concept | no |
| `ontology_get_concepts` | Lists the entities, derived concepts and their properties | no |
