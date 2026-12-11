---
name: rfi-ageing-report
area: projects
summary: Read your request for information or query log and report what is open, how long each has waited and what each one is holding up.
use_when: Use on projects where clients, contractors or other teams ask formal questions and some quietly go unanswered for weeks.
inputs:
  - The query log: a file, dataset or space
  - How many days counts as late
runs: weekly
writes: none
outputs: A weekly list of late items, oldest first, with who owes the answer, in your Feed.
---

# Weekly report on open questions and requests

## Flow description

```text
Build a flow called "Open query report".

Inputs:
- Query log location: LOG NAME (file, dataset or space)
- Days before an item counts as late (default: 10)

Steps:
1. Read the query log. For each open item, note the number, subject,
   who asked, who owes the answer, the date raised and any due date.
2. Work out how many days each open item has been open, and whether it
   is past its due date or past the late threshold.
3. For each late item, say what it is holding up if the log or linked
   documents say so.
4. Group the late items by who owes the answer, oldest first.

Checks:
- After step 2, check that the number of open items matches the count
  of open rows in the log. If it does not, run the step again once,
  then report the difference.

Rules:
- The flow only reads. It must not change the log, close items or send
  reminders to anyone.
- If nothing is late, the output is one line: "No late queries this
  week."

Before you build it, list every step, what it reads and whether it
changes anything, so I can check it.
```

## Before you run it

- Check the log has a status column the flow can read as open or closed. If it uses its own words, tell Quick which ones mean open.
- When you trust it, publish it and ask Quick to run it every Monday at 8. Keep the result going to your Feed.

## What you get

A Monday list of the questions everyone forgot, grouped by who owes the answer, ready for the progress meeting.

## Boundaries

It reports what the log says. An item answered by phone and never closed in the log still shows as open.
