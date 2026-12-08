# Changelog

One line for each new entry version, with the reason.

## 2026-12-08 (catalog)

- Added the catalog: 20 roles, 67 skills and 17 tools, each `<KIND>.catalog.md`, converted from external sites, the starter kit and the canonical CTO catalog.
- `tools/support-desk@1.0.0`: rewritten from the generic entry and the site entry; one `TOOL.catalog.md`.
- Removed the placeholder tools with no implementation behind them: `accounting`, `crm`, `database`, `email`, `ledger`, `mailbox`, `notification`, `ontology`, `repository`, `shared-workspace`, `spend` and `team-memory`. Skills that required one keep the line, commented out.
- Removed `runtime/authority_gate.py` and `runtime/mapping_proxy.py`: the catalog holds no code.

## 2026-12-08

- `tools/notification@1.0.0`: reach the contacts an organization lets its agents reach.
- `tools/ontology@1.0.0`: the organization's shared memory of entities and derived concepts.
- `tools/shared-workspace@1.0.0`: shared documents, role-addressed tasks and owner decisions for a team of agents.
- `tools/support-desk@1.0.0`: screen, route and track emailed requests, without replying to the sender.

## 2026-12-04

- `tools/spend@1.0.0`, `tools/email@1.0.0` (the alert function only).
- `runtime/mapping_proxy.py`: serves a generic tool from a server kept as it is.
- `tools/crm@1.0.0`, `tools/accounting@1.0.0`: first generic tools, to prove the generic and implementation split.
- `runtime/authority_gate.py`: the shared function-level authority check.
