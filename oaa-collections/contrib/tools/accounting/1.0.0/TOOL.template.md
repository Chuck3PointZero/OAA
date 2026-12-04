---
type: oaa/Tool
kind: tool
name: accounting
description: "The accounts: sales and purchase invoices, payments, journal entries and the ledger."
connector: mcp
authority:
  never:
    - delete-any-posted-accounting-entry
    - write-gl-entry-directly
    - expose-api-credentials-in-response
---

# Tool: accounting

A generic tool: it says what can be done. An implementation says how. Documents are created as drafts and posted with `accounting_submit_document`. Posting is final: this tool offers no edit, cancel or delete of a posted entry.

An agent may call a function only when a node on its chain names it in `authority.decides` (`accounting-list-customer-invoices`) and none names it in `never` or `escalates`.

## Declared Functions

| Function | Description | Side-effecting |
|---|---|---|
| `accounting_list_customer_invoices` | A customer's sales invoices in a date range | no |
| `accounting_list_sales_invoices` | Sales invoices in a date range | no |
| `accounting_list_purchase_invoices` | Purchase invoices in a date range | no |
| `accounting_list_gl_entries` | Ledger entries of one account in a date range | no |
| `accounting_create_sales_invoice` | A draft sales invoice | yes |
| `accounting_create_payment_entry` | A draft payment, received or paid | yes |
| `accounting_create_purchase_invoice` | A draft purchase invoice | yes |
| `accounting_create_journal_entry` | A draft journal entry | yes |
| `accounting_submit_document` | Posts a draft to the ledger | yes |

## Inputs

| Function | Required | Optional |
|---|---|---|
| `accounting_list_customer_invoices` | customer_name, from_date, to_date | - |
| `accounting_list_sales_invoices` | from_date, to_date | customer, status |
| `accounting_list_purchase_invoices` | from_date, to_date | supplier |
| `accounting_list_gl_entries` | account, from_date, to_date | - |
| `accounting_create_sales_invoice` | customer_name, items, posting_date | - |
| `accounting_create_payment_entry` | payment_type, party_type, party_name, amount, mode_of_payment, posting_date | invoice_name, reference_no, reference_date, company |
| `accounting_create_purchase_invoice` | supplier, items, posting_date, expense_account | - |
| `accounting_create_journal_entry` | accounts, posting_date, voucher_type, remarks | - |
| `accounting_submit_document` | doctype, name | - |
