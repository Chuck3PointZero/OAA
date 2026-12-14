---
type: oaa/Skill
kind: skill
name: run-marketing-plans-and-campaigns
description: "Sets @@COMPANY@@ marketing goals and budgets and runs promotions, campaigns and go-to-market."
metadata:
  version: 1.0.0
  standards:
    onet:
      - id: "11-2021.00@31.0"
        match: proposed
      - id: "11-2021.00#958@31.0"
        match: acceptable
      - id: "11-2021.00#961@31.0"
        match: acceptable
    pcf:
      - id: "10148@8.0"
        match: acceptable
      - id: "10149@8.0"
        match: acceptable
      - id: "20010@8.0"
        match: acceptable
      - id: "21425@8.0"
        match: acceptable
      - id: "10155@8.0"
        match: acceptable
      - id: "10156@8.0"
        match: acceptable
      - id: "10157@8.0"
        match: acceptable
      - id: "17683@8.0"
        match: acceptable
      - id: "10167@8.0"
        match: acceptable
      - id: "10159@8.0"
        match: acceptable
      - id: "10160@8.0"
        match: acceptable
      - id: "10168@8.0"
        match: acceptable
      - id: "10169@8.0"
        match: acceptable
      - id: "10170@8.0"
        match: acceptable
      - id: "10171@8.0"
        match: acceptable
      - id: "10172@8.0"
        match: acceptable
    headcount:
      - id: "github.com/cbrock84/headcount/plugins/marketing/skills/marketing-planning@7d3ddf1"
        match: guess
      - id: "github.com/cbrock84/headcount/plugins/marketing/skills/marketing-campaign-planner@7d3ddf1"
        match: guess
      - id: "github.com/cbrock84/headcount/plugins/demand-generation/skills/paid-advertising@7d3ddf1"
        match: guess
duty:
  produces:
    - marketing-plan
---

# Skill: Run Marketing Plans And Campaigns

## Workflow

1. Establish goals, objectives, and measures for products/services by channel/segment.
2. Confirm marketing alignment to business strategy.
3. Determine costs of marketing.
4. Create marketing budget.
5. Determine projected ROI for marketing investment.
6. Define promotional concepts and objectives.
7. Develop marketing messages.
8. Define target audience.
9. Plan and test promotional activities.
10. Execute promotional activities.
11. Evaluate promotional performance metrics.
12. Refine promotional performance metrics.
13. Incorporate learning into future/planned consumer promotions.
14. Develop go-to-market strategy.

## Knowledge

description: Builds the marketing plan of record — objectives, channel mix, budget allocation, sequencing, and the measurement that says whether it worked. Use this for annual or quarterly planning, when budget must be allocated or defended, when marketing activity feels busy but undirected, or when a plan needs pressure-testing before commitment.

### Marketing planning

### Start from the constraint, not the calendar

Name the single thing limiting growth right now: not enough people know, not enough of the right
people know, they know but do not believe, they believe but do not act, or they act but do not stay.
Each implies a different plan. A plan that funds all five funds none properly.

### Structure

1. **Objective** — one primary number with a date. Supporting metrics are supporting.
2. **The constraint** and the evidence for it.
3. **Segments** — who, in priority order, and who is explicitly out of scope this period.
4. **Channel mix** — three tiers:
   - **Proven** — working now; fund to capacity, then stop. Most channels have a ceiling and
     spending past it buys worse customers.
   - **Scaling** — evidence but not yet at capacity; the growth budget.
   - **Experimental** — capped at a share you can lose entirely without missing the objective.
5. **Sequencing** — what has to be true before each thing starts. Content before paid, positioning
   before content.
6. **Budget** — by tier and channel, with the fixed-versus-variable split visible.
7. **Measurement** — the leading indicator per channel and when it should first move. A channel with
   no stated read-by date runs forever.
8. **Kill criteria** — what result stops each experiment. Decided in advance, when it is cheap.

### Pressure-test before committing

- What must be true for this to work, and which of those is least certain?
- What happens at half the budget? If the plan collapses, it has no core.
- Which line item would you cut first? If nothing, the plan is not prioritized.
- Where does this depend on another team delivering, and have they agreed?

### Never

- Plan channel activity before positioning is settled.
- Fund an experiment you cannot afford to have fail.
- Report a plan without stating what did not get funded and why.

description: Designs a coordinated multi-channel campaign or product launch around one story — objective, message, channel sequencing, timeline, assets, and the checklist that gets it out the door. Use this to plan a launch or campaign, sequence a go-to-market push, pressure-test a campaign before committing budget, or turn a product change into a coordinated set of activity. For ongoing channel programs rather than a bounded push, use `marketing-planning`.

### Marketing campaign planner

A campaign is a bounded push around one story. If it has no end date and no single story, it is a
program, not a campaign, and it should be planned as one.

### One story

Every campaign carries exactly one idea. Channels change the format; they never change the meaning.
Campaigns that say slightly different things on each channel produce no compounding — the audience
sees three impressions and remembers none.

Write the story as a sentence before anything else: **for whom, what changes, why now.** If it takes
a paragraph, it is not ready and the campaign will not hold.

The "why now" is the part most campaigns skip and the part that produces urgency. Without it you are
asking people to act on something that would be equally true next quarter.

### Objective

One primary number with a date, and the leading indicator that will move first. Campaigns with
several equal objectives cannot be sequenced, because every tradeoff has an argument on both sides.

State what you are *not* optimizing for. A launch optimizing for signups will make choices that cost
brand, and that is fine — as long as it was chosen.

### Channels: choose, do not spray

Pick channels by where the audience already is and which formats you can actually produce well. Two
channels executed properly beat five done adequately, and the fifth channel usually consumes the
attention that would have made the first two work.

Sequence them. Most campaigns run everything at once and learn nothing:

1. **Owned first** — your list and existing audience. Cheapest, fastest signal, and it tells you
   whether the message lands before you pay to amplify it.
2. **Earned next** — press, partners, communities. Needs lead time; brief them before launch.
3. **Paid last**, amplifying what already worked. Paying to distribute an untested message is how
   budget disappears.

### Timeline

Work backward from the launch date, and place the **asset freeze** at least several days before
anything ships. Campaigns slip because copy is still being edited while ads are being trafficked.

Front-load anything with a dependency you do not control — press, partners, legal review, app-store
approval. These are what actually move launch dates.

Plan the two weeks *after* launch as deliberately as the launch itself. Most campaigns are designed
as a spike and produce one.

### Assets

List every asset by channel with owner and due date. Derive them from the one story rather than
writing each independently — independently written assets drift, and the drift is invisible until
they are seen side by side.

### The offer

A campaign amplifies an offer; it cannot rescue a weak one. Before planning channels, check the
offer itself: is the value obvious, is the risk to the buyer low, and is there a reason to act now
that is not manufactured?

The levers, in rough order of effect: what is included, the risk reversal (guarantee, trial, pilot),
the payment structure, and only then the price. Discounting is the weakest of these and the most
reached for, and it trains the audience to wait for the next discount.

If the offer only works with urgency attached, the urgency is doing the work and it will not survive
contact with a considered buyer.

### Before committing

- If the primary channel underdelivers by half, does the campaign still work?
- What is the single point of failure, and what is the fallback?
- Who says go, and what would make them say no?
- What happens if it works far better than expected — can delivery, support, and inventory absorb
  it?

### Never

- Run a campaign carrying more than one story. A second message halves the first.
- Add a channel because it is available. Every channel added is one somebody has to run properly.
- Set a launch date before the assets that gate it have named owners.
- Commit to an objective you cannot measure with a number you already collect.

### Return contract

The story in one sentence, objective and leading indicator, channels with sequencing rationale,
timeline with the freeze date, asset list with owners, risks with fallbacks, and what is explicitly
out of scope.

description: Plans, runs, and optimizes paid acquisition across search, social, and display — account structure, targeting, creative, bidding, budget, and the analysis that says whether to scale or stop. Use this to set up or restructure campaigns, write and iterate ad creative, diagnose rising costs or falling performance, decide budget allocation, or judge whether a channel is working.

### Paid advertising

Paid is the fastest way to buy a result and the fastest way to buy nothing. The difference is
mostly discipline before launch.

### Before spending

- **Know the ceiling.** Maximum acceptable acquisition cost, derived from margin and payback period,
  not from what feels affordable.
- **Conversion tracking verified end to end**, with a test conversion confirmed in the platform.
  Optimizing against broken tracking teaches the algorithm the wrong thing, and that damage
  persists.
- **The destination is ready.** Paid traffic to a page that does not convert is a donation. Fix the
  page first — it is cheaper.

### Structure

Structure follows intent, since intent determines what a click is worth.

- **Search** — separate by intent tier: brand, high-intent problem terms, category terms, broad
  research. Never one budget across all four; the broad terms will consume it.
- **Social** — structure by audience, since creative fatigue and audience saturation are the two
  variables and you need to see them separately.
- Enough volume per campaign to exit the learning phase. Over-segmentation starves every campaign of
  the data it needs.

### Naming conventions

Decide the convention before the first campaign, because renaming later breaks historical reporting
on every platform.

A workable pattern encodes, in fixed order: channel, objective, audience or intent tier, geography,
and creative theme — separated consistently, with no spaces. It should be possible to filter a
report by any one of those segments without opening a campaign.

Apply it to every level: campaign, ad set, and ad. Inconsistent naming is why cross-channel
reporting takes a week to assemble and why nobody trusts it when it arrives.

### Creative

Creative is the biggest lever on paid social and the most neglected.

- Test genuinely different **angles**, not variations of one. Five headlines around one idea is one
  test.
- The first frame or line does the work. Assume the rest is not seen.
- Match the ad's promise to the landing page exactly. Mismatch shows up as a bounce you will
  misdiagnose as a targeting problem.
- Expect fatigue and plan refreshes on a schedule; rising cost with flat conversion rate is usually
  fatigue, not competition.

### Reading performance

Diagnose in sequence: impressions (is it serving), click-through (is the creative landing),
conversion rate (is the page delivering), cost per acquisition (is it economic), and downstream
quality (did those customers stay). Stopping at cost per acquisition is how channels get scaled that
are buying bad customers cheaply.

### Tooling

The platforms themselves: Google Ads, Meta Ads Manager, LinkedIn Campaign Manager, Microsoft
Advertising, TikTok Ads Manager, Reddit Ads, and similar. Each has its own definition of a
conversion, and reconciling them against one internal definition is most of the analytics work.

Management and automation layers — Skai, Optmyzr, Smartly, and similar — are worth it at spend
levels where a full-time person could not manually cover the account structure, and not before.

Creative volume is the constraint more often than bidding. Budget for producing variants at the
rate the platform consumes them.

### Never

- Scale a campaign on a few conversions. Wait for significance.
- Change several variables in one edit.
- Let a channel run without a stated read-by date and a kill threshold.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
