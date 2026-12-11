---
name: incident-timeline
area: it-ops
summary: Turn the messages and notes around an incident into a dated timeline with open questions and who owns each one.
use_when: Use after an outage or a service problem, before the review meeting, when the facts are scattered across mail and chat.
inputs:
  - The incident name or number
  - The messages, notes or files about it
  - The time window
runs: on demand
writes: none
outputs: A timeline in order, a list of open questions with owners, and the facts that sources disagree on.
---

# Build an incident timeline

## Flow description

```text
Build a flow called "Incident timeline".

Inputs:
- Incident name or number
- Start and end of the time window
- Files or notes about the incident (optional)

Steps:
1. Read my mail for the time window and any files I gave for messages
   about this incident.
2. List every event with its time, what happened and the source.
3. Put the events in time order. Where two sources give different
   times for the same event, show both.
4. List the open questions, and who is best placed to answer each one
   based on who was involved.
5. Write a five line summary: what broke, when it started, when it was
   fixed, who was affected, what is still unknown.

Checks:
- After step 2, check that every event has a time and a source. Mark
  any event without a time as "time unknown" rather than guessing.

Rules:
- The flow only reads. It must not create tickets, update the
  incident record or send messages.
- It describes what happened, never who is to blame.
- If no messages mention the incident, the output says so and stops.

Before you build it, list every step, what it reads and whether it
changes anything, so I can check it.
```

## Before you run it

- Give the incident number as people wrote it in their messages. If they used a nickname for the outage, add that too.
- Chat messages only count if your chat app is connected to Quick.

## What you get

A timeline the review meeting can start from, with every line traceable and the disagreements in plain view.

## Boundaries

It reads, it does not investigate. The cause is for the people in the review to decide.
