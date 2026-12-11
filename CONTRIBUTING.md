# Contributing

Short version: **a flow here has to be honest about what it changes, and has to ask before it changes it.** The library makes three claims: a flow reads unless its front matter says what it writes, a flow that writes waits for your approval first, and a flow that can run on a timetable only reads. A contribution keeps all three true or it does not land.

## What AWS documents about flows

Read from the AWS Quick user guide, page "Flows", on 11 December 2026. Quote the guide with the date you read it, not from memory.

- **Built by describing them.** "You describe a process in chat the way you explain it to a new teammate, and Quick builds the flow." Customize, then Flows, then Create.
- **Two step types.** Agent steps for work that needs judgment; deterministic steps for exact work, where "Quick writes the code for the step, and the step has no direct internet access."
- **Flow logic.** Condition, Match, Loop, While and Parallel.
- **Validations.** "A rule that an agent step's output must meet before the flow continues", with Max retries (default one) and Continue if validations fail. The Checks block in every flow here asks Quick for these.
- **Test runs are real.** "A test run takes real actions, so review the steps before you run it." That is why every flow asks Quick to list its steps before it builds.
- **Approval pauses a run.** "When a step needs your approval, the run shows **Needs input** and pauses until you respond. If Smart Approvals is turned on, Quick can approve some actions for you based on your past choices." Every flow that writes warns about Smart Approvals in "Before you run it".
- **It runs as you.** "A flow runs as the user who runs it, and it uses that user's access."
- **No memory.** "Flow runs do not use memory, so each run starts fresh." So no flow here claims to know what changed since its last run.
- **Publish before a routine.** You must publish a flow before you can share it or run it on a routine. "Publishing clears your draft and its version history."
- **Routines** (page "Routines", same date): a schedule can run "as often as every 15 minutes", on days of the week but not a day of the month. Results go to your Feed by default, or to a connected app. "When a run reaches an action that requires your approval, the run waits until you approve or deny the action."
- **Local steps.** Steps that use local files, browser automation or local connectors run in the desktop app only; a routine skips the run when the app is not connected.

## Why scheduled flows only read

Nobody is watching a routine when it runs. A flow that sends on a timetable either waits at the approval step, which defeats the timetable, or sends without anyone reading it first. So a flow with `runs: weekly` or `runs: daily` must have `writes: none`, and its result goes to the Feed. The checker enforces this.

## How a flow file is laid out

Each flow is one Markdown file under `flows/<area>/`. Areas: `my-work`, `finance`, `people`, `projects`, `it-ops`, `customers`, `updates`.

```yaml
name: overdue-invoice-reminders
area: finance
summary: One line on what it does.
use_when: One line on when to reach for it.
inputs:
  - What you need to have ready
runs: on demand            # on demand, weekly or daily
writes: none               # or one line on what it changes
outputs: What comes back.
```

The body has these sections, in order:

1. `## Flow description`: one `text` block, the words someone pastes into Quick. It has Inputs, numbered Steps, Checks, Rules, and ends with "Before you build it, list every step, what it reads and whether it changes anything, so I can check it."
2. `## Before you run it`: what goes wrong on a first run, and for flows that write, how to test without reaching a real person.
3. `## What you get`
4. `## What it writes`: only when `writes` is not `none`. What, where, who approves, what it never does.
5. `## Boundaries`

Words the user replaces are in CAPITALS.

## The rules the checker enforces

- **Read only by default.** In a flow whose `writes` is `none`, each sentence that uses a write verb (send, post, email, delete, assign, submit, publish, share, schedule, pay, or create, add or update aimed at a record, ticket, task, message, file and the like) must also say not, no or never. The flow must say it only reads. "It must not send messages" passes; "send the summary to the team" fails. Write "mail" or "message" when you mean a noun, because "email" counts as a verb.
- **Approval before any write.** A flow that writes says "Wait for my approval", and every numbered step with a write verb must mention approval itself or come straight after the step that does.
- **Scheduled flows only read.** `runs` other than `on demand` requires `writes: none`.
- **Step review.** Every flow asks Quick to list its steps before you build it.
- **House rules.** No en dashes or em dashes anywhere. Plain words. Name a product feature as AWS names it.
- **README in step.** The counts and the list in README.md are generated from the files.

If your flow really writes, do not reword it until the verb disappears. Fill in `writes`, add the approval step and the `## What it writes` section.

## The loop

```bash
python3 tools/check.py           # updates the README counts and list, then checks
python3 tools/selftest.py        # proves each rule fires on a broken file
python3 tools/check.py --check   # what CI runs
```

Standard library only, any `python3`.

## Adding a flow

1. **Pick one narrow job** you can name in eight words, that someone repeats the same way every time. If the steps change from run to run, it is a skill, not a flow.
2. **Decide what it writes.** Most flows should not write at all. If it must, put the approval step straight before the write.
3. **Define the empty case.** Say what the output is when there is nothing to report. One line is a good answer.
4. **Write the file** in the shape of any file in `flows/`.
5. **Build and run it in AWS Quick** against real material, and for a flow that writes, against a test recipient or a test project.
6. **Write "Before you run it" from what went wrong the first time**, and Boundaries last.
7. Run the loop, then commit.

## Changing a rule

Rules live in `tools/check.py`. If you add or change one, add a broken case to `tools/selftest.py` in the same commit, and a negative control if the rule looks for a word.

## Where the library is going

See [docs/OUTLINE.md](docs/OUTLINE.md).
