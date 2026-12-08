---
type: oaa/Tool
kind: tool
name: spend
description: "What the technology costs: cost lines, budget against actual, and vendors."
authority:
  never:
    - write-ledger
---

# Tool: spend

Read only: whoever keeps the books of cost writes them outside this tool.

An agent may call a function only when a node on its chain names it in `authority.decides` (`spend-list-cost-lines`) and none names it in `never` or `escalates`.

## Declared Functions

| Function | Description | Side-effecting |
|---|---|---|
| `spend_list_cost_lines` | Cost lines for a period, with the prior amount and change | no |
| `spend_budget_summary` | Planned against actual per category, with the variance | no |
| `spend_list_vendors` | Vendors with their recent cost and contract end | no |
