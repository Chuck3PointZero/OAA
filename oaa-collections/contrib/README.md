# OAA collections: contrib

Shared generic tools, roles and skills. Each entry has its own version: `<kind>/<id>/<version>/<KIND>.catalog.md` (for example `tools/support-desk/1.0.0/TOOL.catalog.md`). A version is a folder, versions sit side by side, and a published version does not change.

A generic tool says what can be done: its functions, their inputs and the limits (`authority.never`) that hold for every caller. It names no product, company or server, and has no `connector`. An implementation, kept elsewhere, says how, including its `connector` (`mcp`, `api` or `local`); deploying merges the two into an ordinary tool folder in a company, which carries that `connector`.

Access is authority on the skill or role (`authority.decides`), not more tools. The catalog holds no code: each implementation enforces the authority itself.
