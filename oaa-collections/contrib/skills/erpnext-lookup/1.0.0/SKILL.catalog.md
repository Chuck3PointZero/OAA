---
type: oaa/Skill
kind: skill
name: erpnext-lookup
description: "Looks things up in ERPNext (customers, invoices, ledger) when your work or a question needs it."
requires:
  - ../../../tools/frappe-api/1.0.0
  - ../../../tools/team-channel/1.0.0
metadata:
  version: 1.0.0
authority:
  decides:
    - frappe-get-contact
    - frappe-get-customer
    - frappe-list-customer-invoices
    - frappe-list-sales-invoices
    - frappe-list-purchase-invoices
    - frappe-list-gl-entries
    - post
---

# Skill: ERPNext Lookup

ERPNext is the company's record of customers and money, and everyone uses it. If the `frappe-api` tool is unavailable (the owner has not set its key), skip this skill without escalating.

## Workflow

1. When your work or a teammate's question turns on a customer or on money, look before you answer: `frappe_get_contact`, `frappe_get_customer`, `frappe_list_customer_invoices`, `frappe_list_sales_invoices`, `frappe_list_purchase_invoices` or `frappe_list_gl_entries` (`frappe-api`).
2. Something there is wrong or missing: `post` (`team-channel`) a request naming the record, to `customer-service-manager` for contacts, leads, customers and opportunities, or to `financial-planning-and-analysis-manager` for invoices, payments and journal entries. They change it; you do not.
3. Keep personal details (email addresses, names of private people) out of team posts and reports: refer to the record by its name.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
