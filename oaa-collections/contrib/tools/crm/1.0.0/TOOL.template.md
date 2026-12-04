---
type: oaa/Tool
kind: tool
name: crm
description: "Customer relationship records: contacts, leads, customers and opportunities."
connector: mcp
authority:
  never:
    - merge-contact-or-customer-records
    - expose-api-credentials-in-response
---

# Tool: crm

A generic tool: it says what can be done. An implementation says how. Looking someone up comes before creating them, so nothing is made twice.

An agent may call a function only when a node on its chain names it in `authority.decides` (`crm-get-contact`) and none names it in `never` or `escalates`.

## Declared Functions

| Function | Description | Side-effecting |
|---|---|---|
| `crm_get_contact` | The contact for an email address | no |
| `crm_get_customer` | The customer for an email address | no |
| `crm_create_contact` | A contact for an email address, or the one that already exists | yes |
| `crm_update_contact` | Changes a contact's names | yes |
| `crm_create_lead` | A lead linked to a contact; `source` must already exist in the system | yes |
| `crm_create_customer` | A customer made from a contact, or the one that already exists | yes |
| `crm_create_opportunity` | A sales opportunity for a customer; `source` must already exist | yes |

## Inputs

| Function | Required | Optional |
|---|---|---|
| `crm_get_contact` | email | - |
| `crm_get_customer` | email | - |
| `crm_create_contact` | email | first_name, last_name, source |
| `crm_update_contact` | contact_name | first_name, last_name |
| `crm_create_lead` | contact_name, source | status, lead_name |
| `crm_create_customer` | contact_name, customer_group, territory | - |
| `crm_create_opportunity` | customer_name, opportunity_type, source | - |
