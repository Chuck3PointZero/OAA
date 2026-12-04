# OAA collections: contrib

Shared generic tools, roles and skills. Each entry has its own version: `tools/<id>/<version>/TOOL.template.md`. A version is a folder, versions sit side by side, and a published version does not change.

A generic tool says what can be done: its functions, their inputs and the limits (`authority.never`) that hold for every caller. It names no product, company or server. An implementation, kept elsewhere, says how; deploying merges the two into an ordinary tool folder in a company.

Access is authority on the skill or role (`authority.decides`), not more tools. `runtime/authority_gate.py` is the check an implementation's proxy runs.
