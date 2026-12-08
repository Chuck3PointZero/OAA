---
type: oaa/Skill
kind: skill
name: manage-leads-and-opportunities
description: "Manages the @@COMPANY@@ pipeline of leads and opportunities."
metadata:
  version: 1.0.0
  standards:
    onet:
      - id: "11-2022.00@31.0"
        match: proposed
      - id: "11-2022.00#2@31.0"
        match: acceptable
    pcf:
      - id: "10182@8.0"
        match: acceptable
      - id: "10188@8.0"
        match: acceptable
      - id: "10189@8.0"
        match: acceptable
      - id: "18115@8.0"
        match: acceptable
      - id: "11773@8.0"
        match: acceptable
      - id: "18116@8.0"
        match: acceptable
      - id: "20011@8.0"
        match: acceptable
      - id: "10209@8.0"
        match: acceptable
      - id: "10184@8.0"
        match: acceptable
    headcount:
      - id: "github.com/cbrock84/headcount/plugins/revenue/skills/outbound-prospecting@7d3ddf1"
        match: guess
      - id: "github.com/cbrock84/headcount/plugins/revenue/skills/revenue-operations@7d3ddf1"
        match: guess
duty:
  produces:
    - pipeline
---

# Skill: Manage Leads And Opportunities

## Workflow

1. Identify potential customers.
2. Identify/receive leads/opportunities.
3. Validate and qualify leads/opportunities.
4. Match opportunities to business strategy.
5. Develop opportunity win plans.
6. Manage opportunity pipeline.
7. Determine sales resource allocation.
8. Manage customer sales calls.

## Knowledge

description: Finds, qualifies, and reaches prospects through cold outreach — list building, qualification criteria, cold email and multi-channel sequences, and the follow-up that actually gets replies. Use this to build a prospect list, write cold outreach, fix a sequence that is not getting responses, define qualification criteria, or decide whether a segment is worth pursuing.

### Outbound prospecting

Reply rates are set by list quality far more than by copy. Most outbound problems are targeting
problems being solved as writing problems.

### Build the list before writing anything

Define the qualifying signal — the observable fact that means this account probably has the problem
you solve, right now. Hiring for a role, using a specific tool, a recent funding or expansion
announcement, a public complaint about the thing you fix.

Without a signal you are sending to a demographic, and a demographic has no reason to reply.

Then qualify each account against: do they have the problem, can they afford it, can this person
act, and is there a reason for now. Missing the last one is why good-fit prospects go quiet.

### Writing

- **Under a hundred words.** Longer gets skimmed and deleted.
- **Open with the signal, specifically.** Show you looked. Generic personalization tokens are worse
  than none — they signal automation while pretending otherwise.
- **One problem, in their language**, not your feature.
- **Ask for something small.** A specific question or a fifteen-minute call. "Interested in
  learning more" asks the recipient to do the work of defining the next step.
- **No attachments, minimal links** in a first message. Both hurt deliverability and trust.

### Sequencing

Three to five touches over two to three weeks. Each one adds something new — a different angle, a
relevant case, a useful resource. Never "just bumping this to the top of your inbox," which
communicates that the first message was not worth reading either.

Multi-channel works when the channels are coordinated and the sender is a person. It reads as
harassment when the same message arrives everywhere at once.

Stop after the sequence ends. Persistence past that converts nothing and costs reputation.

### Deliverability

Domain warmed, authentication configured, volume per mailbox kept low, list validated. A technically
broken send makes perfect copy irrelevant, and the damage to a sending domain takes months to
repair.

Use a subdomain for outbound so a reputation problem cannot take down your transactional mail.

### Reading results

- **No opens** — deliverability or subject line. Check deliverability first.
- **Opens, no replies** — the message is not landing. Usually the ask, or an unclear problem
  statement.
- **Replies, no meetings** — a qualification problem: you are reaching people who cannot act.
- **Meetings, no pipeline** — the segment is wrong.

### Tooling

Sequencing: Outreach, Salesloft, Apollo, Lemlist, Instantly, and similar.

Contact data: ZoomInfo, Apollo, Clay, LinkedIn Sales Navigator, and similar. Every
provider's data decays; verify before you send, whichever you buy.

Deliverability: a separate sending domain, plus warmup and monitoring — Instantly,
Smartlead, Google Postmaster Tools, and similar.

### Never

- Send before the list is qualified. A good message to the wrong person is still a bad message.
- Send outbound from the domain that carries your customer and billing mail. Prospecting burns sender reputation; keep it on a separate domain.
- Keep sequencing someone who replied. Pull them out the moment a human is in the thread.
- Judge a sequence on open rates. Opens are unreliable and unactionable; judge on replies and meetings held.

description: Runs the mechanics of the revenue engine — lead lifecycle definitions, routing, CRM hygiene, forecasting process, pipeline reporting, and the marketing-to-sales handoff. Use this to fix a broken handoff, define lifecycle stages, improve forecast accuracy, clean up CRM data, design territory or routing rules, or diagnose why pipeline numbers are not trusted.

### Revenue operations

### Definitions before dashboards

Most revenue reporting arguments are definitional. Write down and get agreement on, in one place:

- What each **lifecycle stage** means and the observable event that moves a record into it.
- What makes a lead **qualified** — and by whose judgment.
- When an opportunity is **created**, and what evidence is required.
- What each **pipeline stage** requires to be entered, stated as a buyer action rather than a seller
  feeling. "Prospect has confirmed budget" is observable; "showing strong interest" is not.
- What **closed-lost** means versus stalled, and when a stalled deal exits the pipeline
  automatically.

Without these, every number is negotiable and forecasting is a genre of fiction.

### The handoff

Where most revenue leaks. Specify: the exact criteria for passing a lead, the SLA for first contact,
what context transfers with it, and the route back when it is rejected — including the reason,
recorded.

A rejection loop with no recorded reason means marketing keeps sending the same unqualified leads,
and both sides believe the other is the problem.

### Lead scoring

Scoring exists to route attention, not to produce a number. If sellers do not change what they work
on because of the score, it is decoration.

Score on two independent dimensions and keep them separate:

- **Fit** — do they look like a customer? Company size, industry, geography, role and seniority,
  technology in use. Static, knowable before any engagement.
- **Intent** — are they acting like a buyer now? Pricing page visits, repeat sessions, demo request,
  content depth, response to outreach. Dynamic, and it decays.

Collapsing the two into one score is the standard mistake: a perfect-fit account with no activity
and a poor-fit account browsing aggressively land on the same number and get treated identically,
which is wrong in both directions.

Build the model from closed-won and closed-lost history, not intuition. Look at what actually
separated the two, and be prepared for the finding that a favored attribute has no predictive value.

Decay intent scores over time and recalibrate on a schedule. A scoring model built once and never
revisited drifts as the market and the product change, and nobody notices because it keeps producing
numbers.

### Forecasting

Forecast accuracy comes from process, not optimism.

- Stage-based probabilities derived from your own historical conversion, recalculated periodically —
  not from defaults.
- Commit, best case, and pipeline reported separately.
- Every forecasted deal has a date and a next step. A deal with neither is not in the forecast.
- Track forecast accuracy itself, by rep. It is the only way to know whose numbers to trust and it
  improves quickly once measured.

### CRM hygiene

Data quality decays continuously. Required fields at stage gates, validation at entry, scheduled
duplicate merges, and automatic aging of stale records. Rely on discipline alone and the data will
be unusable within two quarters.

Never require a field whose value is not used in a decision. Every unnecessary field trains sellers
to enter garbage in all of them.

### Tooling

CRM: Salesforce, HubSpot, Pipedrive, Zoho CRM, and similar. The CRM is the record for
pipeline. Anything that disagrees with it is a report, not a number.

Enrichment and routing: Clay, ZoomInfo, Apollo, Chili Piper, and similar.

Forecasting and conversation data: Clari, Gong, and similar — useful once you have enough
deals for a pattern to mean anything.

### Never

- Change a definition without restating history on the new one. A metric that moved because you redefined it is not a result.
- Report a forecast number you cannot trace back to named deals.
- Let two systems each keep their own version of the same field. Pick the source of truth and make the other read from it.
- Score leads with a model you cannot explain to the reps who have to work them.

### Return contract

State the definitional gaps found, the process change proposed, what it costs sellers in time, and
the metric that will show it worked.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
