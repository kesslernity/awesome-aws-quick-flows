---
name: new-joiner-plan
area: people
summary: Build a dated plan for someone's first two weeks from the team's own documents: who to meet, what to read and what to have done.
use_when: Use the week before someone starts, so their first days have a plan instead of a pile of links.
inputs:
  - The joiner's name, role and start date
  - The team space
  - A list of people they should meet
runs: on demand
writes: none
outputs: A day by day plan for ten working days, with reading, meetings and a done by end of week two list.
---

# Plan a new joiner's first two weeks

## Flow description

```text
Build a flow called "New joiner plan".

Inputs:
- Joiner's name
- Role
- Start date
- People to meet (list of names and why)

Steps:
1. Read the space SPACE NAME for onboarding notes, team procedures,
   key systems and recent project updates.
2. Pick the ten documents a person in this role should read first,
   with one line each on why.
3. Lay out the first ten working days from the start date. Spread the
   reading and the people to meet so no day has more than three
   meetings.
4. Write a short "by the end of week two you will be able to" list from
   what the documents say this role does.
5. List questions the space does not answer, for the manager to fill in.

Checks:
- After step 2, check that every document in the list exists in the
  space and give its title exactly. Remove any that do not.

Rules:
- The flow only reads. It must not book meetings, send invitations or
  create accounts.
- If the space holds no onboarding material, the output says so and
  gives only the questions in step 5.

Before you build it, list every step, what it reads and whether it
changes anything, so I can check it.
```

## Before you run it

- Make sure the space is the team's current one. An old space gives a plan built on old procedures.
- The plan suggests meetings. You or the joiner book them.

## What you get

A plan you can send the joiner before day one, and a list of gaps the manager should fill.

## Boundaries

It only knows what the space holds. It never books anything or sets up access.
