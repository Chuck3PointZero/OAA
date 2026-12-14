---
type: oaa/Skill
kind: skill
name: manage-sales-partners
description: "Manages @@COMPANY@@ sales partners and alliances."
metadata:
  version: 1.0.0
  standards:
    onet:
      - id: "11-2022.00@31.0"
        match: proposed
      - id: "11-2022.00#8@31.0"
        match: acceptable
    pcf:
      - id: "10187@8.0"
        match: acceptable
      - id: "10211@8.0"
        match: acceptable
      - id: "18641@8.0"
        match: acceptable
      - id: "10214@8.0"
        match: acceptable
      - id: "14209@8.0"
        match: acceptable
    headcount:
      - id: "github.com/cbrock84/headcount/plugins/corporate-strategy/skills/strategic-alliances@7d3ddf1"
        match: guess
      - id: "github.com/cbrock84/headcount/plugins/marketing/skills/partnership-marketing@7d3ddf1"
        match: guess
duty:
  produces:
    - partner-register
---

# Skill: Manage Sales Partners

## Workflow

1. Provide sales and product/service training to sales partners/alliances.
2. Provide marketing materials to sales partners/alliances.
3. Evaluate partner/alliance results.
4. Manage sales partner/alliance master data.

## Knowledge

description: Structures partnerships that change what the business can do — technology integrations, channel and reseller arrangements, joint ventures, and OEM relationships. Use this to evaluate or structure a strategic partnership, decide between partnering and building, negotiate commercial terms of an alliance, or diagnose a partnership that is signed but not producing. For audience-borrowing partnerships, use `marketing:partnership-marketing`.

### Strategic alliances

Distinct from marketing partnerships. Those borrow an audience; these change what the business can
do or where it can sell.

### Partner, build, or buy

Partner when the capability is genuinely outside your core, the partner is materially better at it,
and the arrangement can be unwound. Build when it is core, or when depending on someone else creates
unacceptable exposure. Buy when you need control and speed and the thesis holds.

The question that decides it: **what happens if this partner becomes a competitor, is acquired by
one, or simply loses interest?** If the answer is existential, do not partner — that is a build or
buy decision wearing a cheaper price tag.

### Structure by what each side actually wants

Partnerships fail on asymmetry of motivation more than on terms. Before structuring, establish what
the partner gets, whether it is material to them, and who inside their organization is accountable
for it.

A partnership that is strategically important to you and a rounding error to them will not be
executed, whatever was signed. Being the small partner is workable — being the small *and
uninteresting* partner is not.

### Terms that determine whether it works

- **Exclusivity** — expensive, occasionally worth it, and always time-boxed. Perpetual exclusivity
  given away early is a recurring regret.
- **Economics** — who books revenue, on what split, and what happens to it if volume grows tenfold.
- **Roadmap commitments** — what each side will build and by when, with a remedy if they do not.
- **Data** — what flows where, under what basis, and what happens to it at termination.
- **Customer ownership** — who holds the relationship, and who may market to them afterward. Most
  disputed, most often left vague.
- **Termination and transition** — notice, and what continues for customers mid-contract. Negotiate
  the exit while everyone is friendly, because it will not be negotiable later.

### Making it produce

Signed is not launched. Partnerships need a named owner on each side, a joint plan with dates, and a
regular review that either side can bring problems to.

The characteristic failure: a signed agreement, a press release, and no operational plan. Six months
later both sides believe the other did not deliver, and neither is wrong.

Enable the partner properly. Their team needs to know what to say and when to bring you in, and they
will not learn it from the contract.

### Diagnosing a stalled partnership

Almost always one of: no accountable owner on one side, misaligned incentives at the level of the
people doing the work, a promised technical dependency that never shipped, or a partner whose
strategy moved.

Say it plainly and early. Partnerships die quietly for a year before anyone admits it, and that year
is the cost.

### Never

- Sign a partnership without naming what each side is measured on.
- Announce before the joint work has a named owner on both sides.
- Let a partnership run past its review date on goodwill.
- Grant exclusivity without a performance floor that ends it.

description: Builds reach through other people's audiences — co-marketing partnerships, creator and influencer programs, and community building. Use this to find and evaluate partners, structure a joint campaign or creator deal, plan a community strategy, or decide whether a partnership is worth the coordination cost.

### Partnership marketing

Borrowing an audience is the cheapest reach available and the easiest to do badly.

Affiliates sit next to this rather than inside it: they are a paid channel with commercial terms,
their own mechanics and their own fraud controls. `revenue:referral-programs` covers them.

### Evaluating a partner

Fit matters more than size. The test is overlap of audience with non-overlap of offering: they serve
the same people, and you do not compete for the same budget.

Check before committing:

- **Audience overlap** — same buyer, or merely same industry? Same industry is not enough.
- **Engagement over follower count.** A small responsive audience beats a large indifferent one, and
  follower counts are the easiest number to inflate.
- **Their audience's trust in them.** You are borrowing that, and you can spend it.
- **What they get.** A partnership that only serves you does not get executed, whatever was agreed.

### Structuring

Write down, before anything ships: what each side produces, what each promotes and when, how leads
or revenue are attributed, who owns the assets afterward, and what happens if one side does not
deliver. Most partnerships fail on the last two, discovered late.

For creator deals specifically: pay for the work, not for promises about performance; require
disclosure without exception; and give creative latitude — audiences detect a script and the whole
value is that they trust the person's own voice.

### Community

A community is a long commitment that pays late. Do not start one to hit a quarterly number.

It works when members get value from each other rather than only from you. That requires a reason to
return that is not your product, visible norms, and consistent presence — a community that is quiet
for a month does not recover easily. Seed it deliberately with people who will actually post; an
empty room stays empty.

### Measuring

Attribute honestly. Partnership traffic is often assisted rather than last-touch, so last-touch
attribution will under-count it and you will kill something that was working. Agree the measurement
method before launch, when neither side is defending a result.

### Never

- Partner with someone whose audience you have not actually looked at.
- Run a creator campaign without disclosure. The regulatory exposure is real and the reputational
  cost is worse.
- Judge a community on member count.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
