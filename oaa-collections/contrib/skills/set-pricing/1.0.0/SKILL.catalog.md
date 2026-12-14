---
type: oaa/Skill
kind: skill
name: set-pricing
description: "Sets the @@COMPANY@@ pricing strategy and manages prices."
metadata:
  version: 1.0.0
  standards:
    onet:
      - id: "11-2021.00@31.0"
        match: proposed
      - id: "11-2021.00#950@31.0"
        match: acceptable
    pcf:
      - id: "10123@8.0"
        match: acceptable
      - id: "20593@8.0"
        match: acceptable
      - id: "13169@8.0"
        match: acceptable
      - id: "10124@8.0"
        match: acceptable
      - id: "19999@8.0"
        match: acceptable
      - id: "10125@8.0"
        match: acceptable
      - id: "20009@8.0"
        match: acceptable
      - id: "18948@8.0"
        match: acceptable
      - id: "10163@8.0"
        match: acceptable
      - id: "10164@8.0"
        match: acceptable
      - id: "10165@8.0"
        match: acceptable
      - id: "10166@8.0"
        match: acceptable
      - id: "11495@8.0"
        match: acceptable
      - id: "11496@8.0"
        match: acceptable
      - id: "11497@8.0"
        match: acceptable
      - id: "17684@8.0"
        match: acceptable
      - id: "19645@8.0"
        match: acceptable
      - id: "11494@8.0"
        match: acceptable
    headcount:
      id: "github.com/cbrock84/headcount/plugins/revenue/skills/pricing-and-packaging@7d3ddf1"
      match: guess
duty:
  produces:
    - price-book
---

# Skill: Set Pricing

## Workflow

1. Conduct pricing analysis.
2. Establish guidelines for applying pricing and discounting of products/services.
3. Establish pricing targets.
4. Approve pricing strategies/policies and targets.
5. Understand resource requirements for each product/service and delivery channel/method.
6. Determine corporate incentives.
7. Determine pricing based on volume/unit forecast.
8. Execute pricing plan.
9. Evaluate pricing performance.
10. Refine pricing as needed.
11. Implement promotional pricing programs.
12. Implement other retail pricing programs.
13. Communicate and implement price changes.
14. Achieve regulatory approval for pricing.
15. Conduct competitive pricing review (online, offline etc.).
16. Determine customer segment specific pricing.

## Knowledge

description: Sets price, structures packages and tiers, and designs the monetization surfaces that carry them — upgrade paths, paywalls, and offer construction. Use this to set or change pricing, design or restructure tiers, choose a pricing metric, build an offer, design upgrade prompts and paywalls, or evaluate whether a pricing change is safe to make.

### Pricing and packaging

The highest-leverage number in the business and the least examined. Most companies are underpriced
and have never tested it.

### The pricing metric

Choose what you charge *per* before choosing how much. It should scale with the value the customer
receives, be predictable enough to budget, and be something they cannot easily game.

Get this wrong and no amount of tuning the number fixes it — a metric that scales with your cost
rather than their value creates a permanent argument at every renewal.

### Setting the level

Anchor on value delivered, not cost incurred. Cost sets a floor and nothing else.

Evidence to gather: what the alternative costs them today including labor, what similar categories
charge, and what current customers say about price — with the caveat that nobody says a price is too
low. Willingness-to-pay research is directional, not decisive; people misreport.

If nobody ever objects to your price, it is too low. Some loss on price is correct.

### Packaging

Tiers should map to distinguishable segments with different needs, not to arbitrary feature counts.
Three is usually right; more creates paralysis and support load.

Each tier needs one obvious reason to upgrade, tied to something that grows with the customer's
success. Gating on a feature they will never need does not drive upgrades; gating on a limit they
will hit does.

Name tiers for who they are for, not by metal. "Team" and "Business" tell a buyer where they belong.

### Monetization surfaces

Upgrade prompts and paywalls should appear at the moment of blocked value — when someone is trying
to do the thing the tier does not allow, not on a schedule.

Explain what is behind the gate and why the limit exists. An unexplained wall reads as extraction.
Show the value already received before asking for payment, and make declining easy — dark patterns
buy one conversion and lose the account.

### Changing price

- Grandfather existing customers, or expect churn well beyond the price-sensitive segment.
- Announce with real notice and a clear reason.
- Change one thing at a time — price and packaging together makes the result unreadable.
- Model the downside first: at what churn rate does this increase lose money?

### Never

- Change price without telling existing customers before it takes effect and honoring what they already signed.
- Pick a pricing metric the customer cannot predict. If they cannot forecast the bill, they will not sign.
- Add a tier to close a single deal. Tiers are a permanent tax on every conversation after it.
- Discount without taking something back in exchange — term, scope, payment timing, a reference. A free discount resets the price for everyone.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
