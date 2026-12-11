---
name: problem-report-to-ticket
area: it-ops
summary: Turn a messy problem report into a clear ticket, check for an existing one first, and create it only after you approve.
use_when: Use when someone reports a problem by message or screenshot and you would otherwise rewrite it into a ticket by hand.
inputs:
  - The problem report: pasted text, a message or a screenshot
  - The ticket queue to use
runs: on demand
writes: Creates one ticket in the queue you name, after you approve it.
outputs: A link to the new ticket, or a link to the existing ticket it matched.
---

# Turn a problem report into a ticket

## Flow description

```text
Build a flow called "Problem report to ticket".

Inputs:
- Problem report (text or file)
- Ticket queue: QUEUE NAME

Steps:
1. Read the report and pull out: what is wrong, where, since when, who
   is affected, steps to repeat it and any error message word for word.
2. List what the report does not say that a fixer would need.
3. Search open tickets in QUEUE NAME for the same problem. If one
   matches, show it to me and stop here.
4. Draft the ticket: a short title, the details from step 1, the gaps
   from step 2, and a suggested priority with one line on why.
5. Wait for my approval. Show me the ticket in full and let me approve,
   edit or reject it.
6. If I approved it, add the ticket to QUEUE NAME exactly as I approved
   it. Do not add anything if I rejected it or did not answer.

Checks:
- After step 1, check that every error message is copied word for word
  from the report. If one was reworded, run the step again once.

Rules:
- Step 6 is the only step that changes anything. Every step before it
  only reads and drafts.
- Never change, close or comment on an existing ticket.
- Never invent steps to repeat the problem. If the report has none,
  say so in the gaps.

Before you build it, list every step, what it reads and whether it
changes anything, so I can check it.
```

## Before you run it

- A test run takes real actions. Run it first against a test queue, or reject the ticket at step 5.
- Your admin may need to connect the ticketing app to Quick before steps 3 and 6 can run.
- If Smart Approvals is turned on for your account, Quick can approve some actions for you based on your past choices. Ask your admin before you rely on step 5.

## What you get

A ticket the fixer can act on without asking for more, and no duplicates in the queue.

## What it writes

- **What:** one new ticket.
- **Where:** in the queue you name in the inputs.
- **Who approves:** you, in step 5. The run pauses and shows Needs input until you answer.
- **What it never does:** change, close or comment on an existing ticket, or create one when a matching ticket is already open.

## Boundaries

It creates one new ticket and nothing else. It never touches tickets that already exist.
