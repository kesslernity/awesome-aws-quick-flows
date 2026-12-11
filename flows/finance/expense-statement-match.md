---
name: expense-statement-match
area: finance
summary: Match each line on a card statement to a receipt, and list what is missing, duplicated or does not match.
use_when: Use before you submit an expense claim or close the month, so you chase the missing receipts first.
inputs:
  - The card statement (file)
  - The receipts (files) or the folder they are in
runs: on demand
writes: none
outputs: A table of every statement line with its matching receipt, plus a list of what is missing or does not match.
---

# Match a card statement to receipts

## Flow description

```text
Build a flow called "Expense statement match".

Inputs:
- Card statement (file)
- Receipts (files)

Steps:
1. Read the statement and list every line: date, merchant, amount,
   currency.
2. Read each receipt: date, merchant, amount, currency.
3. Match each statement line to one receipt by amount, then by date
   within 3 days, then by merchant name.
4. List statement lines with no receipt, receipts with no statement
   line, amounts that differ, and receipts that match more than one
   line.

Checks:
- After step 3, check that no receipt is matched to two statement
  lines. If one is, run the step again once and mark it for me to
  decide.

Rules:
- The flow only reads. It must not change the files or submit any
  claim.
- Show amounts exactly as the statement and receipts give them. Do not
  convert currencies.
- If every line matches, the output says so in one line.

Before you build it, list every step, what it reads and whether it
changes anything, so I can check it.
```

## Before you run it

- Photos of receipts work, but blurry ones come back as "could not read". Retake those rather than typing the amount in.
- Foreign currency lines often differ by the card fee. The flow lists them so you can decide.

## What you get

A clean table you can attach to your claim, and a short list of the receipts to find before you submit.

## Boundaries

It compares what is in the files you give it. It never submits a claim or changes your expense system.
