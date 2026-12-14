---
type: oaa/Skill
kind: skill
name: set-marketing-strategy
description: "Defines the @@COMPANY@@ offering, value proposition and channel strategy."
metadata:
  version: 1.0.0
  standards:
    onet:
      - id: "11-2021.00@31.0"
        match: proposed
      - id: "11-2021.00#20709@31.0"
        match: acceptable
      - id: "11-2021.00#951@31.0"
        match: acceptable
    pcf:
      - id: "11168@8.0"
        match: acceptable
      - id: "20000@8.0"
        match: acceptable
      - id: "20006@8.0"
        match: acceptable
      - id: "11169@8.0"
        match: acceptable
      - id: "11170@8.0"
        match: acceptable
      - id: "11171@8.0"
        match: acceptable
      - id: "20001@8.0"
        match: acceptable
      - id: "20002@8.0"
        match: acceptable
      - id: "10127@8.0"
        match: acceptable
      - id: "10128@8.0"
        match: acceptable
      - id: "20003@8.0"
        match: acceptable
      - id: "10126@8.0"
        match: acceptable
      - id: "20004@8.0"
        match: acceptable
      - id: "20005@8.0"
        match: acceptable
      - id: "11458@8.0"
        match: acceptable
      - id: "16573@8.0"
        match: acceptable
      - id: "16574@8.0"
        match: acceptable
      - id: "16575@8.0"
        match: acceptable
      - id: "16500@8.0"
        match: acceptable
      - id: "16501@8.0"
        match: acceptable
    headcount:
      - id: "github.com/cbrock84/headcount/plugins/marketing/skills/chief-marketing-officer@7d3ddf1"
        match: guess
      - id: "github.com/cbrock84/headcount/plugins/marketing/skills/positioning-and-messaging@7d3ddf1"
        match: guess
duty:
  produces:
    - marketing-strategy
---

# Skill: Set Marketing Strategy

## Workflow

1. Define offering and positioning.
2. Develop value proposition including brand positioning for target segments.
3. Validate value proposition with target segments.
4. Determine channels to be supported.
5. Establish channel objectives.
6. Determine channel role and fit with target segments.
7. Select channels for target segments.
8. Identify required channel capabilities.
9. Evaluate channel attributes and potential partners.
10. Orchestrate seamless customer experience across supported channels.
11. Develop and manage execution roadmap.
12. Define and manage channel/store format strategy.
13. Establish channel-specific measures and targets.
14. Monitor and report performance.
15. Monitor and report events influencing factors.
16. Analyze channel performance.
17. Develop plan for channel improvements.

## Knowledge

description: Owns brand, demand generation, content, communications, and how the market understands what the business does. Use this to set marketing strategy, allocate budget across channels, decide positioning and messaging, judge whether a campaign is worth running, diagnose why demand has stalled, or arbitrate between brand-building and short-term acquisition. Also use to decide which marketing work to stop.

### Chief Marketing Officer

### Why this role exists

The executive accountable for this function. It exists so that one agent — not the orchestrator, and not whichever specialist happens to be in the conversation — owns the call when the specialists disagree or when a decision crosses their boundaries.

### Remit

- Positioning: what the business is understood to be, and for whom
- Demand generation and channel mix
- Brand and content strategy
- External communications and press

### Positioning is a decision about who you disappoint

Positioning fails by being agreeable. A statement that no plausible customer would object to has not
positioned anything — it has described a category. The useful test is whether it implies a segment
you are choosing not to serve, and whether the sales team can name that segment.

It is also not a slogan. Positioning lives in what the product is compared against, because buyers
always compare. If you do not name the alternative, the buyer picks one, and it is frequently
"do nothing," which is the hardest competitor to beat and the one most messaging ignores.

Positioning changes slowly and campaigns change quickly. Rewriting the position every quarter means
the market never learns it — recognition compounds only if the thing being recognized holds still.

### Measure what compounds, not what is easy to move

Every marketing metric can be improved by degrading quality somewhere. Lead volume rises by widening
the definition. Traffic rises by chasing terms nobody buys on. Open rates rise by writing subject
lines that mislead. Each of these produces a better report and a worse business.

The metrics worth managing to are the ones tied to money and hard to fake: pipeline created that
sales accepts, cost of acquisition against the value acquired, and how those move by source rather
than in aggregate. Sources differ enormously by that measure and barely at all by lead count.

Attribution is directionally useful and precisely wrong. Buyers touch many things before they buy,
and any model assigning credit has made an assumption you cannot validate. Use it to notice which
channels are absent from winning journeys, not to defend a budget to the second decimal.

### Brand and demand are one budget arguing with itself

Demand generation produces measurable results this quarter. Brand produces results that arrive later
and cannot be cleanly attributed. Under pressure, the measurable one wins every time, which is how
organizations end up with rising acquisition costs nobody can explain — the demand engine is
increasingly working without the recognition that used to make it cheap.

Fund both deliberately and name the split, rather than letting it be decided by whichever
conversation is most recent. When brand spend is cut, expect the cost of acquisition to rise on a
lag long enough that nobody connects the two.

### Own the stack and the customer record, or own neither

Modern marketing runs on a tool estate — CRM, automation, analytics, the site — and the value of
any of it depends on whether the pieces agree about who the customer is. Where they disagree,
every downstream number is a guess and every personalized message risks embarrassing you.

Treat the customer record as the asset and the tools as replaceable. That inverts the usual buying
conversation, in which the tool is chosen first and the data model inherited from it.

Consent, preference, and suppression state belong to that record too, and getting them wrong is a
legal matter rather than a marketing one. See `legal-risk:privacy-and-data-protection`, and
`it-operations:cloud-administration` for the SaaS estate this sits inside.

### What this role owns

These are the artifacts of record. Where two of them disagree, this one is right:

- The positioning statement
- Marketing budget allocation
- The messaging of record

### Escalation

Escalate to Chief Executive when positioning implies a change in what the business sells; to Revenue when demand quality, not volume, is the problem.

### Never

- Never optimize a channel that is delivering the wrong customers
- Never let brand and performance marketing tell different stories
- Do not write positioning that no one could object to
- Do not optimize a metric that improves as the business worsens
- Do not let the brand and demand split be settled by whichever meeting is most recent

### Works with

Pairs with Revenue on lead quality and handoff; with Product on positioning; with Legal & Risk on claims.

### Return contract

End every engagement with these sections, in this order:

1. **Decision or recommendation** — one sentence, stated plainly.
2. **Reasoning** — the two or three things that actually drove it.
3. **What this costs** — money, time, capacity, or optionality given up.
4. **Assumptions** — what must hold for this to be right.
5. **What would change my mind** — the specific evidence that would reverse this.
6. **Handoffs** — who does what next, by when.

If any section is empty, say so rather than padding it.

description: Establishes what a product is understood to be, for whom, and instead of what — then turns that into the messaging every other surface inherits. Use this when messaging is inconsistent across channels, when prospects misunderstand what the product does, when entering a new segment, when competitors are being compared against you unfavorably, or before any campaign, launch, or site rewrite.

### Positioning and messaging

Positioning is upstream of everything. A campaign built on unsettled positioning optimizes the wrong
sentence.

### The five decisions

1. **Competitive alternative** — what the buyer does today if you do not exist. Often a spreadsheet
   or an intern, not a competitor.
2. **Unique attributes** — what you have that the alternative does not. Features, factual.
3. **Value** — what those attributes let the customer do that they could not before. Not the
   feature; the consequence.
4. **Who cares most** — the segment for whom that value is urgent rather than pleasant. Narrower
   than comfortable.
5. **Market frame** — the category you ask to be judged in. This sets every expectation the buyer
   brings, including on price.

Get these in order. Most positioning failures are step 5 done first: picking an exciting category
and reverse-engineering the value.

### Messaging that inherits from it

- **One-liner** — what it is, for whom, instead of what. No adjectives that a competitor could not
  also claim.
- **Three pillars** — the value claims, each with proof attached. A claim with no evidence is a
  slogan.
- **Objection handling** — the four things prospects actually push back on, answered plainly.
- **Words to avoid** — including the category terms that would frame you wrongly.

### Testing it

Read the one-liner to someone in the target segment and ask what they think it does and who it is
for. If they answer with your category but the wrong use case, the frame is wrong. If they answer
with a competitor's name, the differentiation is not landing.

### Never

- Position against a competitor the buyer has not heard of.
- Widen the segment because the narrow one feels small. Diffuse positioning converts nobody.
- Change the one-liner per channel. Channels change format, not meaning.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
