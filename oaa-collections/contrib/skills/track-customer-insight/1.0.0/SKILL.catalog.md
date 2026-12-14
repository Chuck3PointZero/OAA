---
type: oaa/Skill
kind: skill
name: track-customer-insight
description: "Tracks @@COMPANY@@ customer measures and acts on customer insight."
metadata:
  version: 1.0.0
  standards:
    onet:
      - id: "11-2021.00@31.0"
        match: proposed
      - id: "11-2021.00#963@31.0"
        match: acceptable
    pcf:
      - id: "10153@8.0"
        match: acceptable
      - id: "16613@8.0"
        match: acceptable
      - id: "10173@8.0"
        match: acceptable
      - id: "10174@8.0"
        match: acceptable
      - id: "10175@8.0"
        match: acceptable
      - id: "10176@8.0"
        match: acceptable
      - id: "10177@8.0"
        match: acceptable
      - id: "16627@8.0"
        match: acceptable
      - id: "16614@8.0"
        match: acceptable
      - id: "16615@8.0"
        match: acceptable
      - id: "16616@8.0"
        match: acceptable
      - id: "16617@8.0"
        match: acceptable
    headcount:
      id: "github.com/cbrock84/headcount/plugins/demand-generation/skills/marketing-analytics@7d3ddf1"
      match: guess
duty:
  produces:
    - customer-insight-report
---

# Skill: Track Customer Insight

## Workflow

1. Determine customer lifetime value.
2. Analyze customer revenue trend.
3. Analyze customer attrition and retention rates.
4. Analyze customer metrics.
5. Revise customer strategies, objectives, and plans based on metrics.
6. Monitor and respond to social media activity.
7. Analyze customer website activity.
8. Analyze customer purchase patterns.
9. Develop business rules to provide personalized offers.
10. Monitor effectiveness of personalized offers and adjust offers accordingly.

## Knowledge

description: Sets up, audits, and reports on marketing measurement — tracking plans, event schemas, attribution models, and the dashboards built on them. Use this to instrument a site or product, audit tracking nobody trusts, choose or interpret an attribution model, build reporting that answers a specific question, or reconcile numbers that disagree between tools.

### Marketing analytics

### The tracking plan comes first

Dashboards built on bad instrumentation are confident and wrong, which is worse than having none.

Define, in writing, before implementing: every event, when it fires, its properties and their types,
and the question each one exists to answer. An event with no question behind it is noise that will
be maintained forever.

Naming convention decided once and enforced: `object_action`, lowercase, past tense. Inconsistent
naming is unfixable later without breaking historical data.

### Auditing existing tracking

Numbers nobody trusts usually come from one of:

- **Double-firing** on route changes in single-page apps.
- **Events that stopped** when someone changed a selector or a component.
- **Definition drift** — two tools counting "signup" at different moments.
- **Bot and internal traffic** never filtered out.
- **Consent and blockers** removing a meaningful and non-random share of data.

Verify by doing the action yourself and watching the event arrive with the properties you expect.
Not by reading the dashboard.

### Attribution

Every model is wrong in a known direction. Pick deliberately and state the bias:

- **Last-touch** — over-credits closing channels: brand search, retargeting. Under-credits
  everything that created demand.
- **First-touch** — the mirror image; over-credits discovery.
- **Multi-touch** — better, and dependent on complete tracking you probably do not have.
- **Incrementality testing** — the only method that answers "would this have happened anyway." The
  most expensive and the most trustworthy.

Use one model consistently for decisions, and check it periodically against a holdout. Switching
models to make a channel look better is how organizations mislead themselves.

### Reporting

Every report answers one question for one audience. Reports built to display everything get read by
nobody.

Show the metric, its comparison period, and the decision it informs. A number with no comparison is
not information. Where a number moved, the report should say why or say that the cause is unknown —
"unknown" is a legitimate and useful finding.

### Tooling

Product and web analytics: Google Analytics 4, Amplitude, Mixpanel, PostHog, Plausible,
and similar.

Attribution: HubSpot or Salesforce campaign reporting, Dreamdata, Rockerbox, and similar.
All of them model rather than observe — treat the output as directional and say so when
you present it.

Warehouse-native reporting beats a vendor dashboard the moment you need to join spend to
revenue on your own definitions.

### Never

- Add tracking before the plan names the events and their properties. Retrofitting a schema onto live data is a migration, not an edit.
- Report an attribution number without saying which model produced it. The same period looks like different businesses under first and last touch.
- Change an event definition without versioning it. Every historical comparison silently becomes wrong.
- Build a dashboard nobody named a decision for.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
