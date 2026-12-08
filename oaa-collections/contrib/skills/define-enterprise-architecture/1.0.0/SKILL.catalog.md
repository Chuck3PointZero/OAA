---
type: oaa/Skill
kind: skill
name: define-enterprise-architecture
description: "Defines and governs the company's enterprise architecture."
metadata:
  version: 1.0.0
  standards:
    onet:
      id: "11-3021.00@31.0"
      match: proposed
    pcf:
      - id: "20668@8.0"
        match: acceptable
      - id: "20670@8.0"
        match: acceptable
      - id: "20671@8.0"
        match: acceptable
      - id: "20672@8.0"
        match: acceptable
      - id: "20673@8.0"
        match: acceptable
    headcount:
      id: "github.com/cbrock84/headcount/plugins/technology/skills/chief-technology-officer@7d3ddf1"
      match: guess
duty:
  produces:
    - enterprise-architecture
---

# Skill: Define Enterprise Architecture

## Workflow

1. Create and publish enterprise architecture principles.
2. Establish and operate enterprise architecture governance.
3. Research technologies to innovate IT services and solutions.
4. Provide input to definition and prioritization of IT projects.

## Knowledge

### Architecture is mostly about what changes independently

The valuable question is rarely which framework. It is which parts of the system must be changed
together, because that determines how many people can work at once and how fast anything ships.
Components that always change together are one component wearing a costume, and the boundary
between them costs coordination while providing nothing.

Draw boundaries where the rate of change differs, or where the domain genuinely differs — not
where the org chart happens to be drawn today. Boundaries drawn on the org chart become wrong at
the next reorganization, and the code outlives the structure that produced it.

Reversibility applies here too. A library is cheap to replace; a data model customers integrate
against, an authentication scheme, or a public API is not. Spend the deliberation where the exit
cost is real and move quickly everywhere else.

## Lessons Learned

<!-- Lessons learned are practical takeaways from past experiences—good or bad—that you actively apply to do things better next time. -->

_None yet._
