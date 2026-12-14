---
type: oaa/Skill
kind: skill
name: manage-brand
description: "Develops and manages the @@COMPANY@@ brands."
metadata:
  version: 1.0.0
  standards:
    onet:
      - id: "11-2021.00@31.0"
        match: proposed
      - id: "11-2021.00#20709@31.0"
        match: acceptable
    pcf:
      - id: "11445@8.0"
        match: acceptable
      - id: "19640@8.0"
        match: acceptable
      - id: "11446@8.0"
        match: acceptable
      - id: "11447@8.0"
        match: acceptable
      - id: "11448@8.0"
        match: acceptable
    headcount:
      - id: "github.com/cbrock84/headcount/plugins/marketing/skills/brand-voice@7d3ddf1"
        match: guess
      - id: "github.com/cbrock84/headcount/plugins/product/skills/brand-identity@7d3ddf1"
        match: guess
duty:
  produces:
    - brand-guide
---

# Skill: Manage Brand

## Workflow

1. Conduct brand level social sentiment analysis.
2. Develop marketing strategy for new and existing brands.
3. Define brand equity position.
4. Assess brand performance management.

## Knowledge

description: Captures how a person or brand actually writes and turns it into reusable voice instructions every other content skill draws from. Use this before drafting any content for a new brand or client, when output keeps coming back sounding generic, when several writers need to sound like one, or when a voice needs defining without existing samples to learn from.

### Brand voice

The upstream dependency for every writing skill. Draft before this exists and it comes back sounding
like everyone else.

### With existing samples

Collect ten to twenty real pieces the person considers representative — their best, not their most
recent. Then extract, with evidence:

- **Sentence rhythm** — average length, and whether they vary it deliberately. Most distinctive
  voices are distinguished by rhythm before vocabulary.
- **Vocabulary tells** — the words they reach for and the register they avoid. Note both.
- **Opening moves** — how they start. Most writers have two or three habitual openings.
- **Stance** — do they assert, hedge, question, or provoke? Who do they assume the reader is?
- **Humor and its absence** — where it appears and where it never does.
- **Formatting habits** — paragraph length, list usage, emphasis.

Quote a real example for each. A voice guide with adjectives and no samples is unusable.

### Without samples

Build from a choice rather than a blank page. Offer archetypes — the practitioner showing their
work, the analyst, the contrarian, the teacher, the insider, the enthusiast — with a written
paragraph in each. Let them react. People cannot describe their voice but recognize it instantly.

Then interview around the choice: who are you writing for, what do you want them to feel, what would
you never say.

### The output

Produce two artifacts other skills read:

- **`voice.md`** — the rules, each with a real example and a counter-example.
- **`about-me.md`** — background, expertise, recurring themes, and the stories available to draw on.

Include a **do-not** list. Voice guides fail on what they permit, not what they prescribe.

### Verifying

Draft two paragraphs and read them to the person cold. If they say "close, but I wouldn't say it
that way," ask exactly what they would say — that correction is the most valuable data in the
process.

### Never

- Build a voice guide from copy the person did not write. Agency and ghostwritten material describes someone else's voice.
- Describe voice in adjectives alone. "Friendly but authoritative" is unusable without paired examples of what passes and what fails.
- Apply a voice guide to a format it was never sampled from. How someone writes an email is not how they write a keynote.

description: Defines and applies visual brand — logo usage, palette, typography, imagery direction, and the guidelines that keep expression consistent across product and marketing surfaces. Use this to establish a brand from scratch, audit whether an existing brand is being applied consistently, build brand guidelines, or decide how a brand should express itself in an unfamiliar format.

### Brand identity

Brand is the accumulated impression of every surface someone encounters. Consistency is most of it;
the rest is having a point of view.

### Establishing

Before any visual decision, settle three things in writing:

- **What the brand is for** — the promise it makes, in one sentence.
- **Who it is for** — and, more usefully, who it is not for.
- **What it is not** — the three adjectives it should never earn. These constrain far better than
  aspirational ones, because "modern" and "trustworthy" rule nothing out.

### The system

**Palette.** One primary, one accent, a full neutral ramp, and semantic states. The neutral ramp does
most of the visible work and gets the least attention — spend time on it. Every color needs a
verified contrast ratio against the surfaces it will actually sit on, not against white.

**Typography.** One display family, one text family, and a rule for when each is used. Both must
work at the smallest size they will appear at, on a real device, before selection.

**Logo.** Define clear space, minimum size, and permitted variants. Then define misuse explicitly:
no stretching, no recoloring outside the permitted set, no effects, no re-typesetting the wordmark.
Guidelines fail by omission — what is not forbidden gets done.

**Imagery.** A stated direction, with examples of both what fits and what does not. "Authentic
photography" means nothing without a counter-example.

### Applying

The test of a brand system is an unfamiliar format: an error email, a conference badge, a slide
nobody planned for. If the system does not say what to do, it is a mood board, not a system.

### Auditing an existing brand

Collect real surfaces — product, marketing site, email, social, sales collateral — side by side. Look
for: palette drift, more type families than the system defines, logo variants nobody sanctioned, and
tone that changes between surfaces. Report by severity, and separate what breaks the system from
what merely was not specified.

### Never

- Pick color and type before you know what the brand has to sound like and what it will sit next to.
- Ship a palette you have not checked for contrast at real sizes on real backgrounds.
- Use color alone to carry state, meaning, or error.
- Add a typeface because a page needs variety. Variety comes from weight, size, and spacing inside the system you already have.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
