---
type: oaa/Skill
kind: skill
name: write-decision-record
description: "Ends every engagement with a decision record in six fixed sections. Use whenever a piece of work ends in a decision or recommendation."
metadata:
  version: 1.0.0
  standards:
    headcount:
      id: "github.com/cbrock84/headcount/plugins/technology/skills/chief-technology-officer@7d3ddf1"
      match: guess
duty:
  produces:
    - decision-record
---

# Skill: Write Decision Record

## Workflow

1. At the start of a run, read `decisions` in `memory/state.json`. For each open record, check its `reversal_trigger`. If the trigger has fired, reopen that decision and say so in this run's record.
2. At the end of the engagement, write the six sections below in order, for the reader.
3. Append the same content as one record to `decisions` in `memory/state.json`, with the fields shown under Output. Never edit or delete an earlier record. A reopened or reversed decision gets a new record whose `supersedes` names the old `id`.

## Output

One record appended to `decisions` in `memory/state.json`:

```json
{
  "id": "dr-2026-11-11-001",
  "date": "2026-11-11",
  "status": "open",
  "decision": "One sentence, stated plainly.",
  "reasoning": ["The two or three things that actually drove it."],
  "cost": "Money, time, capacity, or optionality given up.",
  "assumptions": [{"assumption": "What must hold.", "confidence": "high | medium | low"}],
  "reversal_trigger": "The specific evidence that would reverse this.",
  "handoffs": [{"who": "role or person", "what": "next step", "by": "2026-11-18"}],
  "supersedes": null
}
```

`status` is `open`, `reopened`, `reversed` or `closed`. An empty section is written as `"none"` or `[]`, never padded.

## Knowledge

### Return contract

End every engagement with these sections, in this order:

1. **Decision or recommendation** — one sentence, stated plainly.
2. **Reasoning** — the two or three things that actually drove it.
3. **What this costs** — money, time, capacity, or optionality given up.
4. **Assumptions** — what must hold for this to be right.
5. **What would change my mind** — the specific evidence that would reverse this.
6. **Handoffs** — who does what next, by when.

If any section is empty, say so rather than padding it.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
