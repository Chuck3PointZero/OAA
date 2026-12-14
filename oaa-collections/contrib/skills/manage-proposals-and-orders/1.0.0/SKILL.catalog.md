---
type: oaa/Skill
kind: skill
name: manage-proposals-and-orders
description: "Prepares @@COMPANY@@ proposals, bids and quotes and manages sales orders."
metadata:
  version: 1.0.0
  standards:
    onet:
      - id: "11-2022.00@31.0"
        match: proposed
      - id: "11-2022.00#4@31.0"
        match: acceptable
    pcf:
      - id: "11779@8.0"
        match: acceptable
      - id: "10185@8.0"
        match: acceptable
      - id: "11781@8.0"
        match: acceptable
      - id: "11780@8.0"
        match: acceptable
      - id: "11782@8.0"
        match: acceptable
      - id: "11783@8.0"
        match: acceptable
      - id: "11784@8.0"
        match: acceptable
      - id: "11785@8.0"
        match: acceptable
      - id: "20015@8.0"
        match: acceptable
      - id: "11787@8.0"
        match: acceptable
      - id: "11788@8.0"
        match: acceptable
      - id: "11789@8.0"
        match: acceptable
      - id: "20016@8.0"
        match: acceptable
      - id: "20017@8.0"
        match: acceptable
      - id: "11790@8.0"
        match: acceptable
      - id: "20018@8.0"
        match: acceptable
      - id: "11793@8.0"
        match: acceptable
      - id: "10194@8.0"
        match: acceptable
      - id: "10195@8.0"
        match: acceptable
      - id: "10196@8.0"
        match: acceptable
      - id: "10197@8.0"
        match: acceptable
      - id: "10199@8.0"
        match: acceptable
      - id: "10200@8.0"
        match: acceptable
      - id: "11518@8.0"
        match: acceptable
    headcount:
      id: "github.com/cbrock84/headcount/plugins/revenue/skills/deal-negotiation@7d3ddf1"
      match: guess
duty:
  produces:
    - quotes
---

# Skill: Manage Proposals And Orders

## Workflow

1. Receive Request For Proposal (RFP)/Request For Quote (RFQ).
2. Refine customer requirements.
3. Review RFP/RFQ request.
4. Perform competitive analysis.
5. Validate with strategy/business plans.
6. Understand customer business and requirements.
7. Develop solution and delivery approach.
8. Identify staffing requirements.
9. Develop pricing and scheduling estimates.
10. Conduct profitability analysis.
11. Manage internal reviews.
12. Manage internal approvals.
13. Submit/present bid/proposal/quote to customer.
14. Revise bid/proposal/quote.
15. Manage notification outcome.
16. Accept and validate sales orders.
17. Collect and maintain account information.
18. Determine availability.
19. Determine fulfillment process.
20. Process back orders and updates.
21. Handle sales order inquiries including post-order fulfillment transactions.
22. Provide product tracking.

## Knowledge

description: Negotiates a commercial deal without giving away the terms that matter — preparing your walk-away and theirs, trading concessions rather than conceding them, recognizing the tactics that create false urgency, protecting price by moving other variables, and closing on terms someone can actually deliver. Use this to prepare for a negotiation, respond to a demand mid-deal, work out why discounts keep landing at quarter end, or review terms before they are signed.

### Deal negotiation

Most deals are lost or discounted before the negotiation starts, in the preparation that did not
happen. By the time you are trading, your position is largely fixed.

### Prepare three numbers and one alternative

- **Your target** — what a good outcome looks like, set before the conversation and not adjusted
  because it is late in the quarter.
- **Your walk-away** — the point below which no deal is better than this deal. Write it down in
  advance, because it will not survive being decided in the room.
- **Your best alternative if this does not close.** The strength of your position comes almost
  entirely from this, and a full pipeline is what makes a walk-away credible rather than a bluff.
- **Their alternative**, honestly assessed. A buyer with no other viable option and a deadline is
  in a weaker position than their behavior suggests, and a buyer who genuinely prefers a competitor
  is in a stronger one than yours.

### Understand what they are actually optimizing for

The stated ask is rarely the real constraint. "We need 20% off" is often a budget that was set
before the scope, a fiscal calendar, an approval threshold they want to stay under, or a person
who needs to be seen negotiating.

Ask what is driving the number. A budget ceiling has several solutions — payment timing, term
length, a smaller starting scope — and only one of them is discount.

### Trade, never concede

Every concession buys something. A discount buys a longer term, a case study, a faster payment
schedule, a reference, or narrower scope. A concession given for nothing teaches the other side
that pushing works, and there is always another push.

**Concede in decreasing increments.** Movements that stay the same size or grow signal that more
remains. Small and shrinking signals you are at the end, and it does so more credibly than saying so.

### Protect price by moving other variables

Price is the most visible term and the most permanent — it sets the reference for the renewal and,
once it leaks, for the next customer. Where you have room, prefer to move term length, scope,
payment timing, support tier, or ramp.

Where a discount is genuinely necessary, make it explicit and time-bound rather than a permanently
lower rate, and be clear what it was in exchange for.

### Recognize the tactics, and do not mirror them

Manufactured deadlines, late-stage demands after agreement in principle, the absent decision-maker,
and the aggressive comparison to a competitor's price are all routine. None require a hostile
response; they require naming.

The most effective response to a late demand is to reopen something else: if the deal is being
re-cut, it is being re-cut on both sides. That converts a one-way ratchet back into a trade.

### The end of the quarter is a discount you chose

Buyers know the calendar. If discounting concentrates at period end, that is a forecasting and
pipeline problem being paid for out of margin, and it will repeat every period until the pipeline
changes.

### It reads the same from the buying side

Everything here inverts cleanly when you are the one purchasing — the walk-away, the trade rather
than the concession, the shrinking increments, and the tactics you should name rather than mirror.
Two differences worth holding onto.

**Your alternative is usually weaker than you think**, because switching cost is real and the
incumbent knows it. Establish what leaving actually costs — data export, notice period, retraining,
transition help — before you open, or you are negotiating without knowing your own floor.

**The leverage is in the calendar, and it expires.** A renewal approached inside the notice window
is a negotiation you have already lost the strongest part of. `operations:vendor-management` covers
the renewal discipline that keeps that from happening, and `operations:procurement-and-sourcing`
covers running a competitive process, which is what makes a buy-side walk-away credible at all.

### Close on terms someone can deliver

A deal won on a commitment nobody in delivery has agreed to is a churn event with a delay. Anything
promised outside the standard agreement — a date, a feature, a service level — needs the person who
will own it to have said yes before it is signed.

### Never

- Enter a negotiation without a written walk-away.
- Concede anything without naming what it buys.
- Agree to a term on behalf of a team that has not agreed to it.
- Let a discount become a permanent rate when it was earned by a one-time trade.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
