---
name: competitor-watch
area: updates
summary: Check a short list of competitors on the web each week and report only what materially changed, staying quiet when nothing did.
use_when: Use when you keep meaning to check what competitors announced, and only want to hear about it when it matters.
inputs:
  - Up to ten competitor names
  - What counts as a material change for you
runs: weekly
writes: none
outputs: A short list of material changes with dated sources, in your Feed, or one line saying nothing changed.
---

# Weekly watch on competitors

## Flow description

```text
Build a flow called "Competitor watch".

Inputs:
- Competitors (list of up to ten names)
- What counts as material (default: new products, price changes,
  leadership changes, funding, acquisitions, large contract wins)

Steps:
1. For each competitor, search the web for news and announcements
   from the last 7 days.
2. Keep only items that match what counts as material. Drop opinion
   pieces and repeats of older news.
3. For each item, write one line on what changed and one line on why
   it might matter to us, with the source and its date.
4. Order the items by how much they might matter, most first.

Checks:
- After step 3, check that every item has a source dated within the
  last 7 days. Remove any item that does not.

Rules:
- The flow only reads. It must not send messages or contact anyone.
- If nothing material happened, the output is one line: "No material
  change this week."

Before you build it, list every step, what it reads and whether it
changes anything, so I can check it.
```

## Before you run it

- Run it once by hand and check it found something you already know about.
- When you trust it, publish it and ask Quick to run it every Monday morning. Keep the result going to your Feed.

## What you get

A short Monday note you can read in a minute, and most weeks a single line telling you nothing changed.

## Boundaries

It reads public web pages only. It cannot see paywalled news or anything the competitor has not published.
