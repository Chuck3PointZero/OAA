---
type: oaa/Skill
kind: skill
name: manage-customer-accounts
description: "Manages @@COMPANY@@ customers and accounts."
metadata:
  version: 1.0.0
  standards:
    onet:
      - id: "11-2022.00@31.0"
        match: proposed
      - id: "11-2022.00#1@31.0"
        match: acceptable
      - id: "11-2022.00#13@31.0"
        match: acceptable
    pcf:
      - id: "10183@8.0"
        match: acceptable
      - id: "20013@8.0"
        match: acceptable
      - id: "11173@8.0"
        match: acceptable
      - id: "20014@8.0"
        match: acceptable
      - id: "11174@8.0"
        match: acceptable
      - id: "14208@8.0"
        match: acceptable
    headcount:
      - id: "github.com/cbrock84/headcount/plugins/customer-experience/skills/customer-success-management@7d3ddf1"
        match: guess
      - id: "github.com/cbrock84/headcount/plugins/revenue/skills/retention@7d3ddf1"
        match: guess
duty:
  produces:
    - account-plans
---

# Skill: Manage Customer Accounts

## Workflow

1. Select key customers/accounts.
2. Develop sales/key account plan.
3. Manage sales/key account plan.
4. Manage customer relationships.
5. Manage customer master data.

## Knowledge

description: Runs the ongoing relationship with accounts after the sale — segmenting coverage against account value, building a health score that predicts rather than describes, running reviews customers find worth attending, forecasting renewals honestly, and finding expansion that follows usage instead of quota. Use this to design a customer success motion, decide who gets a named contact, work out why renewals surprise you, or fix a health score everyone ignores.

### Customer success management

This is the motion that keeps accounts, as distinct from diagnosing why they leave — for the
churn analysis itself, see `revenue:retention`. The failure this discipline exists to prevent is
finding out at renewal.

### Segment coverage before hiring anyone

Coverage is a cost decision and it should be made explicitly rather than by whoever shouts.

- **Named coverage** for accounts where the revenue justifies a person and the relationship is
  genuinely complex. Fewer accounts per person than instinct suggests — a manager with sixty
  accounts is running a queue, not a relationship.
- **Pooled coverage** for the middle: a team owning a segment, working from signals rather than
  from a calendar.
- **Programmatic coverage** for the long tail: in-product guidance, lifecycle messaging, and
  self-service. This is not a lesser tier, it is the only one that scales, and it usually deserves
  more investment than it gets.

Assign by what the account needs, not only by what it pays. A large account that is live, stable
and happy needs less than a small one mid-implementation.

### Build a health score that predicts something

Most health scores are a weighted average of whatever was available, colored red to green, and
trusted by nobody. A useful one is built backwards: take accounts that churned and accounts that
renewed, and find what actually differed six months out.

- **Usage depth and breadth** — how many people, how often, how many of the things they bought.
- **Trajectory over level.** An account at 60% of expected usage and rising is healthier than one
  at 90% and falling. Level tells you where they are; direction tells you where they are going.
- **Relationship coverage** — how many people you know, and whether your only contact is the person
  who bought.
- **Support and escalation history**, weighted by severity rather than volume.

**Validate it against outcomes and recalibrate.** A score that did not predict last year's churn
should not be steering this year's attention.

### The single-threaded account is the most common avoidable loss

When one person is your entire relationship, their departure is your renewal risk, and it arrives
with no warning. Track how many contacts each account has and treat single-threading as an
actionable condition rather than a fact of life.

### Make reviews worth the customer's hour

A business review that presents usage statistics back to the customer wastes both parties' time.
The ones people attend cover what they set out to achieve, where they actually are against it,
what is in the way, and what changes next — with the customer talking for at least half of it.

Frequency should follow value and risk, not a uniform quarterly cadence applied to everyone.

### Forecast renewals like a pipeline, because that is what it is

Renewal forecasting is more predictable than new business and is often done worse, because
everything is assumed to renew until it does not.

Start the renewal conversation far enough ahead that a problem is still fixable — for an annual
contract that is months, not weeks. Track renewals in stages with entry criteria, and separate
gross retention from net so expansion cannot mask a leak underneath it.

**Auto-renewal is a billing mechanism, not a relationship.** An account that auto-renewed while
disengaged is next year's churn with a delay.

### Expansion follows usage, not quota

The credible expansion conversation comes from something observable: they hit a limit, adopted the
thing that leads to the next thing, added a team. Expansion pushed on a quota calendar into an
account that has not realized its original purchase is how a renewal gets lost while chasing a
smaller number.

### Tooling

Customer success platforms: Gainsight, Totango, ChurnZero, Vitally, Planhat, and similar. They
earn their cost once you have more accounts than a person can hold in their head and product usage
data worth joining to the account record — before that, the CRM plus a usage query does the job.

Renewal and expansion tracking belongs in the CRM alongside new business, not in a separate system,
or the forecast will exist twice and disagree.

### Never

- Run a health score nobody has validated against actual outcomes.
- Let an account stay single-threaded without naming it as a risk.
- Open the renewal conversation inside the notice period.
- Report net retention without gross retention beside it.

description: Diagnoses and reduces churn — cancellation flows, save offers, failed-payment recovery, at-risk detection, and the product and service causes underneath. Use this when churn is rising or unexplained, to design a cancellation or win-back flow, to recover involuntary churn, to identify at-risk accounts before they leave, or to decide whether a retention problem is a product problem.

### Retention

### Separate the two churns first

They have nothing in common but the outcome, and conflating them wastes effort:

- **Involuntary** — payment failed. Often a large share of total churn, entirely mechanical, and the
  cheapest thing to fix in the whole business.
- **Voluntary** — they chose to leave.

Fix involuntary first. Card retries on a sensible schedule, dunning emails that reach a human,
pre-expiry notification, and a grace period that does not immediately cut off access. This is
recoverable revenue sitting untouched in most companies.

### Diagnosing voluntary churn

Ask when the decision was actually made. It is almost never at cancellation — it is weeks earlier,
at a failed expectation, an unresolved support issue, or a champion leaving.

Segment churn by tenure, plan, acquisition channel, and activation status. Concentrations tell you
the cause:

- **Early churn** — activation problem, not retention. Fix onboarding.
- **Churn at renewal** — value not visible enough to justify the line item.
- **Churn after a specific event** — find the event: a price change, an outage, a redesign, a
  champion departure.
- **Churn concentrated in one channel** — an acquisition problem. You are buying the wrong
  customers, and no retention work fixes that.

### Cancellation flow

Make canceling straightforward. Obstruction generates chargebacks, public complaints, and in a
growing number of jurisdictions, regulatory exposure.

Do ask why, with specific options plus free text — this is the highest-quality product feedback you
will ever receive, from people with no reason to be polite.

Offer a save only where it addresses the stated reason. A discount offered to someone leaving
because a feature is missing confirms you were not listening. Pause is often the better offer and is
rarely available.

### At-risk detection

Build a simple signal from declining usage, a support escalation, a champion going quiet, or a seat
count dropping. Then act on it while intervention is still possible — a health score nobody works is
a dashboard, not a program.

### Never

- Count a saved cancellation as retained without checking whether they stayed a quarter later.
- Treat retention as a service problem when the data says it is a product or acquisition problem.
- Make cancellation require a phone call.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
