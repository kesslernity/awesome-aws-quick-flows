---
name: one-to-one-prep
area: my-work
summary: Gather what you owe a colleague, what they asked you recently and what is still open between you, as a one page brief before you meet.
use_when: Use the hour before a one to one, so you walk in knowing what you promised and what they are waiting for.
inputs:
  - The colleague's name
  - Your connected mailbox and calendar
  - How far back to look
runs: on demand
writes: none
outputs: A one page brief: what you owe them, what they asked, open items and three suggested topics.
---

# Prepare for a one to one

## Flow description

```text
Build a flow called "One to one prep".

Inputs:
- Colleague's name
- How far back to look (default: 4 weeks)

Steps:
1. Read my mail and my meetings with this colleague over that period.
2. List what I said I would do for them, with the date I said it and
   whether I can see it was done.
3. List what they asked me or raised with me, and whether I answered.
4. List open items between us: decisions waiting, documents waiting
   for review, dates coming up.
5. Suggest three topics for the meeting, starting with anything I owe
   them that is late.

Checks:
- After steps 2 and 3, check that every item links to the message or
  meeting it came from. Remove any item that has no source.

Rules:
- The flow only reads. It must not send messages or create meetings.
- It describes what was said and done, never the person: no comments on
  their attitude, performance or mood.
- If there is nothing between us in that period, the output says so in
  one line.

Before you build it, list every step, what it reads and whether it
changes anything, so I can check it.
```

## Before you run it

- Check the name you type matches one person only. Two people with the same first name give you a mixed brief.
- Read the list of what you owe first. It is the part people remember.

## What you get

A brief you can read in two minutes, with a link to the message behind every line.

## Boundaries

It reads your mail and meetings only, so it misses anything said in a corridor or a chat app you have not connected. It never judges the person.
