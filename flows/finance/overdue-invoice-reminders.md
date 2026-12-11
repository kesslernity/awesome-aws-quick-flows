---
name: overdue-invoice-reminders
area: finance
summary: Turn your overdue invoice list into one polite reminder per customer, show you each one, and send only the ones you approve.
use_when: Use once a week or once a month when you chase late payments by hand, one customer at a time.
inputs:
  - An export of overdue invoices: customer, contact address, invoice number, amount, due date
  - Your connected mailbox
runs: on demand
writes: Sends the reminder messages you approve, one per customer, from your own mailbox.
outputs: A table of every customer: reminder sent, skipped because they replied recently, or rejected by you.
---

# Chase overdue customer invoices

## Flow description

```text
Build a flow called "Overdue invoice reminders".

Inputs:
- Overdue invoice list (file): customer, contact address, invoice
  number, amount, currency, due date

Steps:
1. Read the file. Check every row has a contact address, an invoice
   number, an amount and a due date. List any row that does not and
   leave it out.
2. Work out how many days each invoice is overdue and group the
   invoices by customer.
3. Read my mail for the last 14 days. Set aside any customer who has
   written to me about payment in that time, and say why.
4. Draft one short, polite reminder per remaining customer. List each
   invoice with its number, amount and due date exactly as in the file,
   and ask when payment will be made. Tone: TONE, for example friendly
   for under 30 days and firmer after 60.
5. Wait for my approval. Show me every draft in full with its
   recipient, and let me approve, edit or reject each one.
6. Send only the reminders I approved, each from my own mailbox to the
   contact address in the file. Do not send anything I rejected or did
   not answer.

Checks:
- After step 4, check that every invoice number, amount and date in a
  draft matches the file exactly. If one does not, run the step again
  once, then stop and show me the difference.

Rules:
- Step 6 is the only step that changes anything. Every step before it
  only reads and drafts.
- Never add a late fee, interest or a threat that is not in the file.
- If the file is empty, the output says "No overdue invoices" and stops.

Before you build it, list every step, what it reads and whether it
changes anything, so I can check it.
```

## Before you run it

- A test run takes real actions. For the first run, use a file with one row whose contact address is your own, so the only reminder that can go out comes to you.
- Read the drafts before you approve them. Step 5 is there so nothing goes out you have not seen.
- If Smart Approvals is turned on for your account, Quick can approve some actions for you based on your past choices. Ask your admin before you rely on step 5.

## What you get

Every reminder written in one go, checked against your list, and sent only after you said yes to each one.

## What it writes

- **What:** one reminder message per customer you approve.
- **Where:** from your own mailbox, to the contact address in your file.
- **Who approves:** you, message by message, in step 5. The run pauses and shows Needs input until you answer.
- **What it never does:** send to anyone not in the file, or send a message you rejected or left unanswered.

## Boundaries

It writes only to the customers in your file and only what is in your file. It never changes the invoice, your accounting system or the amount owed.
