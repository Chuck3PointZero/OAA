---
type: oaa/Tool
kind: tool
name: frappe-api
description: "ERPNext on the local server: CRM (contacts, leads, customers, opportunities) and accounting (invoices, payments, journal entries, ledger). An agent can call only the functions that the authority on its chain lets it decide."
connector: mcp
auth: api-key
env: FRAPPE_API_KEY
provenance:
  source: github.com/@@REPOSITORY@@ (company/tools/frappe-api, commit 8b9a0a7)
  vendored: server/vendor/index.py
  proxy: server/proxy/proxy.py
metadata:
  version: 1.0.0
authority:
  never:
    - delete-any-posted-accounting-entry
    - write-gl-entry-directly
    - merge-contact-or-customer-records
    - expose-api-credentials-in-response
---

# Tool: Frappe API (ERPNext)

## Connection

- **Server:** `server/proxy/proxy.py`, this site's rules in front of the vendored tool in `server/vendor/` (see `VENDOR_NOTES.md`). Needs the packages in `server/requirements.txt` (`frappe-client`, `mcp`).
- **Settings** in `runner/.env`: `FRAPPE_BASE_URL`, `FRAPPE_API_KEY`, `FRAPPE_API_SECRET`. This site has its own ERPNext user. Until `FRAPPE_API_KEY` is set the runner leaves the tool out.

## Declared Functions

| Function | Description | Side-effecting |
|---|---|---|
| `frappe_get_contact` | A Contact by email | no |
| `frappe_get_customer` | A Customer by email | no |
| `frappe_list_customer_invoices` | A customer's sales invoices | no |
| `frappe_list_sales_invoices` | Sales invoices by date, customer, status | no |
| `frappe_list_purchase_invoices` | Purchase invoices by date and supplier | no |
| `frappe_list_gl_entries` | Ledger entries of an account | no |
| `frappe_create_contact` | A Contact, or the one that exists | yes |
| `frappe_update_contact` | A Contact's names | yes |
| `frappe_create_lead` | A Lead linked to a Contact; `source` is an existing UTM Source | yes |
| `frappe_create_customer` | A Customer linked to a Contact | yes |
| `frappe_create_opportunity` | An Opportunity | yes |
| `frappe_create_sales_invoice` | A draft sales invoice | yes |
| `frappe_create_payment_entry` | A draft payment, against an invoice when `invoice_name` is given | yes |
| `frappe_create_purchase_invoice` | A draft purchase invoice | yes |
| `frappe_create_journal_entry` | A draft journal entry | yes |
| `frappe_submit_document` | Posts a draft to the ledger | yes |

## Who may call what

Access is authority. A function's identifier is its name with hyphens (`frappe_create_lead` is `frappe-create-lead`). An agent may call a function when a node on its chain (agent, role, skill, this tool) names it in `authority.decides` and no node names it in `never` or `escalates`. A function named nowhere is refused: the agent asks.

| Skill | Role | `decides` |
|---|---|---|
| `erpnext-lookup` | CTO, architect, engineering director, program manager, security lead roles | the six reads |
| `erpnext-crm` | `support-reviewer` | contact and customer reads; contact, lead, customer and opportunity changes |
| `erpnext-accounting` | `finops-manager` | the accounting reads and the customer lookup; invoices, payments, journals, submitting |

To keep one agent off a function its skills grant, add it to `never` on that `AGENT.md`.

No approval is asked (owner, 2026-11-30). A submitted entry cannot be edited or deleted by this tool. Every call and its arguments are in the runner's trace log. All agents use the site's one ERPNext user.

## Enforcement

| never | Enforced by |
|---|---|
| delete-any-posted-accounting-entry, merge-contact-or-customer-records | No such function exists |
| write-gl-entry-directly | The vendored guard; the ledger is read only |
| expose-api-credentials-in-response | The vendored tool scrubs answers |

The proxy reads the graph from the agent named in `OAA_AGENT` (set by the runner) through its roles, their skills and this file, and offers and accepts only the functions that authority allows.

## Tests

`python oaa/tools/frappe-api/server/proxy/test_erp_gate.py` runs offline: the vendored tool is replaced by a recorder.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
