---
name: leadership-update-draft
area: updates
summary: Draft your weekly or monthly update in a fixed structure from the period's mail, documents and numbers, with facts and opinions kept apart.
use_when: Use when you write the same update every week or month and spend an hour finding what happened.
inputs:
  - The period
  - Your connected mailbox
  - The team space and dashboard to read
  - Your usual update structure
runs: on demand
writes: none
outputs: A draft update in your structure, with a source for every fact and a list of what it could not confirm.
---

# Draft a leadership update

## Flow description

```text
Build a flow called "Leadership update draft".

Inputs:
- Period start and end
- Structure (default: headline, progress, numbers, risks, decisions
  needed, next period)

Steps:
1. Read my mail and the space SPACE NAME for the period: decisions,
   milestones, problems, and anything leadership was asked.
2. Read the dashboard DASHBOARD NAME and take the main measures for the
   period against the period before.
3. Fill each part of the structure. Write facts with their source, and
   write anything that is my reading of the facts as "My view:".
4. List what the update cannot confirm from the sources, for me to
   check before I use it.

Checks:
- After step 3, check that every number in the draft appears in the
  dashboard or a source. If one does not, remove it and run the step
  again once.

Rules:
- The flow only reads. It must not send the update or store it
  anywhere.
- If a part of the structure has nothing to report, write "Nothing to
  report" rather than filling it.

Before you build it, list every step, what it reads and whether it
changes anything, so I can check it.
```

## Before you run it

- Give it your real structure the first time. Leadership notices when the shape of an update changes.
- Read the "cannot confirm" list before you use the draft.

## What you get

A draft that is 80 percent there, with every number traceable and your opinions clearly marked as yours.

## Boundaries

It drafts, you send. Nothing leaves Quick unless you copy it out yourself.
