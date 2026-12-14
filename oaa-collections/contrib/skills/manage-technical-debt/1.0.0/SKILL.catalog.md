---
type: oaa/Skill
kind: skill
name: manage-technical-debt
description: "Debt taken deliberately is financing; debt taken accidentally is decay."
metadata:
  version: 1.0.0
  standards:
    headcount:
      id: "github.com/cbrock84/headcount/plugins/technology/skills/chief-technology-officer@7d3ddf1"
      match: guess
authority:
  decides:
    - rank-technical-debt
    - log-tool-fault-as-technical-debt
duty:
  produces:
    - technical-debt-register
---

# Skill: Manage Technical Debt

## Workflow

1. At the start of a run, read `technical-debt` in `memory/state.json`.
2. Add each new tool fault, instrument fault, unavailable data source, thin evidence or agent reliability concern found this run as one item. Never send these to a human.
3. Re-rank the open items by impact against effort. Mark `needs-grant: true` only when the fix needs a permission this role cannot give.
4. Escalate `agent-permission-change` for the grant only, in the same run the need arises, with a recommendation. It goes in that run's report, or at once if it cannot wait.
5. Close an item when its fix is verified. Never delete an item.

## Output

One item per entry in `technical-debt` in `memory/state.json`:

```json
{
  "id": "td-2026-11-16-001",
  "opened": "2026-11-16",
  "title": "One line.",
  "class": "tool-fault | instrument-fault | data-source | evidence | reliability | deliberate",
  "impact": "What it slows, risks or costs, in one sentence.",
  "rank": 1,
  "needs-grant": false,
  "status": "open | closed",
  "closed": null
}
```

## Knowledge

### Debt taken deliberately is financing; debt taken accidentally is decay

The distinction is not how bad the code is — it is whether anyone decided. A shortcut taken
knowingly, written down, with a rough sense of what it will cost to unwind, is a legitimate trade
for time. The same shortcut taken because nobody noticed is a liability that compounds silently.

Keep a short, real list of the deliberate ones. Not a backlog of every imperfection, which nobody
reads — the three or four places where the team knowingly chose speed and would choose differently
today. That list is what makes the argument for paying it down, because it names the interest.

The signal that debt has passed from financing into decay is that estimates stop being predictable
in a specific area. Long before anything fails, changes there start taking two and three times what
comparable changes take elsewhere, and nobody can say why in advance.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
