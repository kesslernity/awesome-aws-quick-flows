---
name: week-ahead-check
area: my-work
summary: Look at next week's calendar for double bookings, meetings with no agenda and lost focus time, and suggest changes for you to make.
use_when: Use when your week fills up before you notice, and you want a short list of what to fix on Monday morning.
inputs:
  - Your connected calendar
  - The hours you want to keep free for focused work
runs: weekly
writes: none
outputs: A short list of clashes and suggested changes, in your Feed. If nothing needs fixing, one line saying so.
---

# Check your week ahead for clashes

## Flow description

```text
Build a flow called "Week ahead check".

Inputs:
- Week start date (default: next Monday)
- Focus hours I want to keep free (default: FOCUS HOURS, for example
  two blocks of two hours a day)

Steps:
1. Read my calendar for the five working days from the week start date.
2. List every double booking: two meetings at the same time where I am
   expected at both.
3. List meetings with no agenda in the invitation and no stated
   decision to make.
4. Work out how many free blocks of at least two hours I have each day,
   and which days fall short of my focus hours.
5. For each problem, suggest one change I could make myself: decline,
   shorten, move, or ask the organiser for an agenda. Say why in one line.

Checks:
- After step 5, check that every suggestion names the meeting, its day
  and its time exactly as the calendar shows them. If one does not, run
  the step again once.

Rules:
- The flow only reads. It must not accept, decline, move or delete any
  meeting, and it must not send any message to anyone.
- If there are no clashes, no meetings without an agenda and enough
  focus time, the output is one line: "Nothing to fix next week."

Before you build it, list every step, what it reads and whether it
changes anything, so I can check it.
```

## Before you run it

- Run it once by hand on the current week and read what comes back before you put it on a timetable.
- When you trust it, publish it and ask Quick to run it every Friday afternoon. Keep the result going to your Feed.

## What you get

A Friday list of what to fix in next week's calendar, or one line telling you the week is fine. You make the changes yourself.

## Boundaries

It reads only your calendar. It sees what you can see, and it never changes a meeting or writes to anyone.
