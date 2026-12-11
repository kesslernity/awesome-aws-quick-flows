---
name: task-breakdown-to-tracker
area: projects
summary: Split a goal into owned tasks, each with a due date and a clear finish line, then add the ones you approve to your task tracker.
use_when: Use at the start of a project or a new phase, when you would otherwise type twenty tasks into the tracker by hand.
inputs:
  - The goal or brief
  - The team members and what each one does
  - The tracker project to add tasks to
runs: on demand
writes: Creates the tasks you approve in the tracker project you name.
outputs: The approved tasks, each with a link to where it was created, and the ones you rejected.
---

# Break a project into tasks and add them to your tracker

## Flow description

```text
Build a flow called "Task breakdown".

Inputs:
- Goal or brief (text or file)
- Team members and their roles (list)
- Tracker project: TRACKER PROJECT NAME
- Target finish date

Steps:
1. Read the goal and list the outcomes it needs.
2. Break each outcome into tasks small enough for one person to finish
   in a week or less.
3. For each task give a title, an owner from the team list only, a due
   date before the target finish date, and one line on how we will
   know it is done.
4. Order the tasks so nothing is due before the task it depends on.
5. Wait for my approval. Show me the full list and let me approve,
   edit or reject each task.
6. Add only the tasks I approved to TRACKER PROJECT NAME, with the
   title, owner, due date and done line I approved. Do not add
   anything I rejected or did not answer.

Checks:
- After step 3, check that every task has an owner from the team list,
  a due date and a done line. If one does not, run the step again once,
  then mark it for me.

Rules:
- Step 6 is the only step that changes anything. Every step before it
  only reads and drafts.
- Never change or close a task that is already in the tracker.
- Never give a task to someone who is not on the team list.

Before you build it, list every step, what it reads and whether it
changes anything, so I can check it.
```

## Before you run it

- A test run takes real actions. Point the first run at an empty test project in your tracker, not the live one.
- Your admin may need to connect the tracker to Quick before step 6 can run.
- If Smart Approvals is turned on for your account, Quick can approve some actions for you based on your past choices. Ask your admin before you rely on step 5.

## What you get

A first task list in minutes, checked for owners and dates, and in your tracker only once you have read it.

## What it writes

- **What:** one new task per line you approve.
- **Where:** in the tracker project you name in the inputs.
- **Who approves:** you, task by task, in step 5. The run pauses and shows Needs input until you answer.
- **What it never does:** change or close an existing task, or assign anyone outside your team list.

## Boundaries

It adds new tasks and nothing else. It never edits existing tasks, and it never assigns work to anyone you did not list.
