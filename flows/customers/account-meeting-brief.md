---
name: account-meeting-brief
area: customers
summary: Pull together what is happening with one customer from your mail, meetings and files into a one page brief before you meet them.
use_when: Use the day before a customer meeting, when the history is spread across colleagues' threads and old documents.
inputs:
  - The customer's name
  - The meeting's purpose
  - Your connected mailbox and the customer space, if you have one
runs: on demand
writes: none
outputs: A one page brief: where things stand, open issues, promises made, people involved and questions to ask.
---

# Brief before a customer meeting

## Flow description

```text
Build a flow called "Customer meeting brief".

Inputs:
- Customer name
- Meeting purpose
- How far back to look (default: 3 months)

Steps:
1. Read my mail, my meetings and the space SPACE NAME for this
   customer over that period.
2. Summarise where things stand in five lines: work in progress,
   recent orders or changes, and the mood of recent messages as the
   customer expressed it.
3. List open issues and complaints, each with its date and source.
4. List what we promised them and whether I can see it was delivered.
5. List the people on their side and ours who appear most, with their
   role if a source states it.
6. Suggest five questions for the meeting, tied to its purpose.

Checks:
- After steps 3 and 4, check that every item has a source. Remove any
  item without one.

Rules:
- The flow only reads. It must not send messages, change the CRM or
  create meetings.
- If nothing about the customer is found, the output says so and
  stops.

Before you build it, list every step, what it reads and whether it
changes anything, so I can check it.
```

## Before you run it

- Use the customer's name as it appears in mail. If they trade under two names, give both.
- Read the promises list first. A promise you forgot is what customers remember.

## What you get

A brief you can read on the way to the meeting, with the source behind every line.

## Boundaries

It only sees what you can see. A colleague's thread you were never on will not be in it.
