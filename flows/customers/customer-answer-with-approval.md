---
name: customer-answer-with-approval
area: customers
summary: Draft an answer to a customer question using only your team's documents, show it to you, and send it only if you approve.
use_when: Use for product, policy or technical questions where the answer is in your documents and has to be right.
inputs:
  - The customer's question
  - The customer's address
  - The space with your product or policy documents
runs: on demand
writes: Sends one reply to the customer, from your own mailbox, after you approve it.
outputs: The reply as sent, with the documents it quoted, or a note that you rejected it.
---

# Answer a customer question from your documents

## Flow description

```text
Build a flow called "Customer answer".

Inputs:
- Customer question (text or file)
- Customer address
- Space with our documents: SPACE NAME

Steps:
1. Read the question and list each thing the customer is asking.
2. For each one, find the answer in SPACE NAME only, and note the
   document and section it comes from.
3. List any part of the question the space does not answer.
4. Draft a short, friendly reply that answers each part, quotes the
   document where it matters, and says plainly which part we will come
   back on.
5. Wait for my approval. Show me the draft in full with the recipient
   and the sources, and let me approve, edit or reject it.
6. If I approved it, send the reply from my own mailbox to the
   customer address. Do not send anything if I rejected it or did not
   answer.

Checks:
- After step 4, check that every fact in the draft comes from a
  document found in step 2. If one does not, remove it and run the
  step again once.

Rules:
- Step 6 is the only step that changes anything. Every step before it
  only reads and drafts.
- Never promise a price, a date or a refund unless a document in the
  space states it.

Before you build it, list every step, what it reads and whether it
changes anything, so I can check it.
```

## Before you run it

- A test run takes real actions. Use your own address as the customer address the first time.
- If Smart Approvals is turned on for your account, Quick can approve some actions for you based on your past choices. Ask your admin before you rely on step 5.

## What you get

An answer grounded in your own documents, with the gaps owned honestly, sent only after you read it.

## What it writes

- **What:** one reply message.
- **Where:** from your own mailbox, to the customer address you type.
- **Who approves:** you, in step 5. The run pauses and shows Needs input until you answer.
- **What it never does:** send to anyone else, or send a draft you rejected or left unanswered.

## Boundaries

It answers from the space you name and nowhere else. It sends one reply to one address, and only on your yes.
