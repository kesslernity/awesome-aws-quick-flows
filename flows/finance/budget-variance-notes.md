---
name: budget-variance-notes
area: finance
summary: Draft the commentary behind a budget variance from the figures you give and the discussion in your mail and documents, without producing any new number.
use_when: Use before a budget review, when you know a line is over or under and need to say why, with evidence.
inputs:
  - The budget line, period, budget figure and actual figure
  - Your connected mailbox and the team space with project documents
runs: on demand
writes: none
outputs: Commentary in your usual structure, a table of causes with evidence, and the part of the gap nothing explains.
---

# Explain a budget variance

## Flow description

```text
Build a flow called "Budget variance notes".

Inputs:
- Budget line name
- Period
- Budget figure
- Actual figure

Steps:
1. Restate the line, the period and both figures exactly as I gave them.
   Do not calculate any other number.
2. Search my mail and the space SPACE NAME for that period for anything
   touching this line: approvals, delays, hiring, scope changes,
   supplier issues, one off costs.
3. List each possible cause with the message or document that supports
   it, and how directly it speaks to this line.
4. Write the commentary: for each cause, what happened, when, the
   evidence, and whether it is likely to happen again.
5. Say plainly what part of the gap the evidence does not explain.

Checks:
- After step 4, check that every figure in the commentary is one I gave
  in the inputs. If any other number appears, remove it and run the
  step again once.
- Check that every cause has a source. Remove any cause without one.

Rules:
- The flow only reads. It must not change any file, budget or report,
  and it must not send the commentary to anyone.
- It never names a person as the cause of a variance.
- If nothing in the period explains the line, the output says so and
  stops. It does not guess a reason.

Before you build it, list every step, what it reads and whether it
changes anything, so I can check it.
```

## Before you run it

- Type the figures exactly as your finance system shows them. The flow never works out a number for you, on purpose.
- "Largely unexplained" is a useful answer. A commentary that explains every last dollar is usually guesswork.

## What you get

A draft you can paste into the budget pack, where every cause points to the message or document behind it.

## Boundaries

Your finance system stays the source of truth for every figure. The flow only writes the words around the numbers you give it.
