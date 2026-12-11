---
name: renewal-watch
area: finance
summary: Find renewal notices, auto renewals and notice periods in your mail and documents, and list what renews in the next 90 days.
use_when: Use when a renewal has caught you out before, and you want a weekly look ahead while there is still time to cancel or renegotiate.
inputs:
  - Your connected mailbox
  - The space or folder where contracts live
  - How far ahead to look
runs: weekly
writes: none
outputs: A dated list of renewals with the last day to give notice, in your Feed, or one line when nothing needs a decision.
---

# Watch for contract and subscription renewals

## Flow description

```text
Build a flow called "Renewal watch".

Inputs:
- How far ahead to look (default: 90 days)

Steps:
1. Search my mail for the last 12 months for renewal notices,
   invoices for subscriptions, licence renewals and contracts that
   renew automatically.
2. Read the space SPACE NAME for contracts with a renewal date or a
   notice period.
3. For each renewal, list the supplier, what renews, the renewal date,
   the notice period, the last day to give notice, and the amount if a
   source states it.
4. Keep only renewals whose last day to give notice falls within the
   look ahead period. Sort them by that day, soonest first.

Checks:
- After step 3, check that every date and amount links to the message
  or document it came from. Remove any date or amount without a source
  and write "not stated" instead.

Rules:
- The flow only reads. It must not cancel, renew or reply to anything,
  and it must not send a message to any supplier.
- If nothing renews in the period, the output is one line: "No
  renewals need a decision in the next 90 days."

Before you build it, list every step, what it reads and whether it
changes anything, so I can check it.
```

## Before you run it

- Run it once by hand and check two renewals you already know about. If it misses them, tell Quick where those contracts live.
- When you trust it, publish it and ask Quick to run it every Monday morning. Keep the result going to your Feed.

## What you get

A Monday list of what renews soon and the last day you can still say no, with the source behind every date.

## Boundaries

It only knows the renewals that appear in your mail and the space you name. A contract stored somewhere else will not show up.
