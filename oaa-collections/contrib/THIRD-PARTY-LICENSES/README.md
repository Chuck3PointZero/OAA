# Third-party licences

All licensing and attribution for this catalog lives in this folder. Node files (roles, skills, tools) carry none.

## Converted from external sites

The 11 roles, 36 skills and 17 tools in this section are converted from the `oaa/` graphs of external sites. No version or commit is recorded in that copy.

Tool sources, as each tool's `provenance` states them:

| Node | Source |
|---|---|
| `tools/access-requests/1.0.0` | local |
| `tools/approval-register/1.0.0` | local |
| `tools/live-test/1.0.0` | local |
| `tools/operations-cli/1.0.0` | @@REPOSITORY@@ (operator CLI, remote mode) |
| `tools/operations-cli-write/1.0.0` | github.com/@@REPOSITORY@@ (operator CLI, remote mode) |
| `tools/frappe-api/1.0.0` | github.com/@@REPOSITORY@@ (company/tools/frappe-api, commit 8b9a0a7) |
| `tools/github-pr/1.0.0` | api.githubcopilot.com/mcp (GitHub's hosted MCP server) |
| `tools/github-read/1.0.0` | api.githubcopilot.com/mcp (GitHub's hosted MCP server) |
| `tools/issue-reader/1.0.0` | api.githubcopilot.com/mcp (GitHub's hosted MCP server, issues toolset) |
| `tools/issue-writer/1.0.0` | api.githubcopilot.com/mcp (GitHub's hosted MCP server, issues toolset) |
| `tools/notifier/1.0.0` | local |
| `tools/oaa-ontology/1.0.0` | github.com/@@REPOSITORY@@ (ontology server) |
| `tools/resend-admin-alert/1.0.0` | local |
| `tools/role-mail/1.0.0` | local |
| `tools/support-desk/1.0.0` | local |
| `tools/team-channel/1.0.0` | local |
| `tools/wake-queue/1.0.0` | local |

`tools/resend-admin-alert/1.0.0` origin note:

> Ported from the `company/tools/resend-admin-alert` tool (92 lines), a restricted tool for "agent digests and escalations only". The other Resend tool can email arbitrary recipients and send batches, and is deliberately **not** used here.

## Starter kit

`roles/product-manager`, `roles/chief-marketing-officer`, `roles/marketing-manager`, `roles/sales-manager`, `roles/chief-executive-officer`, `roles/chief-financial-officer`, `roles/chief-legal-officer`, `roles/chief-operating-officer`, `roles/chief-information-security-officer`, the descriptions of the other kit-matched roles, and the 17 marketing, sales and product skills come from the OAA starter kit (`oaa-collections/contrib`).

## Canonical CTO catalog

These 14 skills are copied from the canonical CTO catalog.

Skills: `skills/control-it-performance`, `skills/define-business-information-architecture`, `skills/define-enterprise-architecture`, `skills/manage-it-portfolio`, `skills/manage-technical-debt`, `skills/process-team-inbox`, `skills/review-agent-governance`, `skills/review-proposals`, `skills/set-technology-strategy`, `skills/sync-team-status`, `skills/write-council-report`, `skills/write-decision-record`, `skills/write-due-diligence-report`, `skills/write-morning-report`.

## headcount

Licence: MIT. Copyright (c) 2026 Chris Brock. The full licence text is in `headcount-MIT.txt`.

Source: https://github.com/cbrock84/headcount, commit `7d3ddf1` (the kit copied from `main`; every path below exists at `7d3ddf1`).

These skills copy headcount text verbatim into `## Knowledge` (headings demoted to nest). The fit of each passage to the skill is editorial judgment.

| Node | Passage copied | Upstream path |
|---|---|---|
| `skills/define-product-requirements/1.0.0` | `product/product-requirements` | `plugins/product/skills/product-requirements/SKILL.md` |
| `skills/discover-product-ideas/1.0.0` | `product/product-discovery` | `plugins/product/skills/product-discovery/SKILL.md` |
| `skills/manage-brand/1.0.0` | `marketing/brand-voice` | `plugins/marketing/skills/brand-voice/SKILL.md` |
| `skills/manage-brand/1.0.0` | `product/brand-identity` | `plugins/product/skills/brand-identity/SKILL.md` |
| `skills/manage-customer-accounts/1.0.0` | `customer-experience/customer-success-management` | `plugins/customer-experience/skills/customer-success-management/SKILL.md` |
| `skills/manage-customer-accounts/1.0.0` | `revenue/retention` | `plugins/revenue/skills/retention/SKILL.md` |
| `skills/manage-leads-and-opportunities/1.0.0` | `revenue/outbound-prospecting` | `plugins/revenue/skills/outbound-prospecting/SKILL.md` |
| `skills/manage-leads-and-opportunities/1.0.0` | `revenue/revenue-operations` | `plugins/revenue/skills/revenue-operations/SKILL.md` |
| `skills/manage-marketing-communications/1.0.0` | `marketing/content-strategy` | `plugins/marketing/skills/content-strategy/SKILL.md` |
| `skills/manage-marketing-communications/1.0.0` | `marketing/public-relations` | `plugins/marketing/skills/public-relations/SKILL.md` |
| `skills/manage-product-lifecycle/1.0.0` | `product/chief-product-officer` | `plugins/product/skills/chief-product-officer/SKILL.md` |
| `skills/manage-product-lifecycle/1.0.0` | `marketing/product-launch` | `plugins/marketing/skills/product-launch/SKILL.md` |
| `skills/manage-product-portfolio/1.0.0` | `product/chief-product-officer` | `plugins/product/skills/chief-product-officer/SKILL.md` |
| `skills/manage-product-portfolio/1.0.0` | `corporate-strategy/portfolio-strategy` | `plugins/corporate-strategy/skills/portfolio-strategy/SKILL.md` |
| `skills/manage-proposals-and-orders/1.0.0` | `revenue/deal-negotiation` | `plugins/revenue/skills/deal-negotiation/SKILL.md` |
| `skills/manage-sales-partners/1.0.0` | `corporate-strategy/strategic-alliances` | `plugins/corporate-strategy/skills/strategic-alliances/SKILL.md` |
| `skills/manage-sales-partners/1.0.0` | `marketing/partnership-marketing` | `plugins/marketing/skills/partnership-marketing/SKILL.md` |
| `skills/run-marketing-plans-and-campaigns/1.0.0` | `marketing/marketing-planning` | `plugins/marketing/skills/marketing-planning/SKILL.md` |
| `skills/run-marketing-plans-and-campaigns/1.0.0` | `marketing/marketing-campaign-planner` | `plugins/marketing/skills/marketing-campaign-planner/SKILL.md` |
| `skills/run-marketing-plans-and-campaigns/1.0.0` | `demand-generation/paid-advertising` | `plugins/demand-generation/skills/paid-advertising/SKILL.md` |
| `skills/set-customer-experience-strategy/1.0.0` | `customer-experience/chief-customer-officer` | `plugins/customer-experience/skills/chief-customer-officer/SKILL.md` |
| `skills/set-marketing-strategy/1.0.0` | `marketing/chief-marketing-officer` | `plugins/marketing/skills/chief-marketing-officer/SKILL.md` |
| `skills/set-marketing-strategy/1.0.0` | `marketing/positioning-and-messaging` | `plugins/marketing/skills/positioning-and-messaging/SKILL.md` |
| `skills/set-pricing/1.0.0` | `revenue/pricing-and-packaging` | `plugins/revenue/skills/pricing-and-packaging/SKILL.md` |
| `skills/set-sales-strategy/1.0.0` | `revenue/chief-revenue-officer` | `plugins/revenue/skills/chief-revenue-officer/SKILL.md` |
| `skills/set-sales-strategy/1.0.0` | `revenue/sales-compensation-and-territory` | `plugins/revenue/skills/sales-compensation-and-territory/SKILL.md` |
| `skills/track-customer-insight/1.0.0` | `demand-generation/marketing-analytics` | `plugins/demand-generation/skills/marketing-analytics/SKILL.md` |
| `skills/understand-markets-and-customers/1.0.0` | `marketing/customer-research` | `plugins/marketing/skills/customer-research/SKILL.md` |
| `skills/set-technology-strategy/1.0.0` | “Build, buy, and the middle option that is usually worst” | `plugins/technology/skills/chief-technology-officer/SKILL.md` |
| `skills/define-enterprise-architecture/1.0.0` | “Architecture is mostly about what changes independently” | `plugins/technology/skills/chief-technology-officer/SKILL.md` |
| `skills/manage-technical-debt/1.0.0` | “Debt taken deliberately is financing; debt taken accidentally is decay” | `plugins/technology/skills/chief-technology-officer/SKILL.md` |
| `skills/write-decision-record/1.0.0` | “Return contract” | `plugins/technology/skills/chief-technology-officer/SKILL.md` |

Upstream URL pattern: `https://github.com/cbrock84/headcount/blob/7d3ddf1/<upstream path>`.

## APQC Process Classification Framework (PCF) Cross-Industry 8.0

The catalog entries' `metadata.standards` quote PCF process names, hierarchy ids and 5-digit ids. This notice applies to those entries and to this folder:

> ©2026 APQC. ALL RIGHTS RESERVED. This Process Classification Framework® (“PCF”) is the copyrighted intellectual property of APQC. APQC encourages the wide distribution, discussion, and use of the PCF for classifying and defining organizational processes. Accordingly, APQC hereby grants you a perpetual, worldwide, royalty-free license to use, copy, publish, modify, and create derivative works of the PCF, provided that all copies of the PCF and any derivative works contain a copy of this notice.

## O\*NET 31.0

The catalog entries' `metadata.standards` cite O\*NET-SOC codes and task ids, not modified. Licence: https://creativecommons.org/licenses/by/4.0/.

> This page includes information from the O*NET 31.0 Database by the U.S. Department of Labor, Employment and Training Administration (USDOL/ETA). Used under the CC BY 4.0 license. O*NET® is a trademark of USDOL/ETA.
