#!/usr/bin/env python3
"""Prove each rule in check.py fires on a broken file and stays quiet on a good one.

Builds throwaway flows in memory, breaks each one way per case, and checks
that check_flow reports the expected problem. Standard library only.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check

READ_FLOW = """Build a flow called "Sample".

Steps:
1. Read the space and list what changed.
2. Create a table of the main points.

Rules:
- The flow only reads. It must not send messages or update any record.

Before you build it, list every step, so I can check it."""

WRITE_FLOW = """Build a flow called "Sample".

Steps:
1. Read the file and draft one note per row.
2. Wait for my approval. Show me every draft and let me approve or
   reject each one.
3. Send only the notes I approved. Do not send anything I rejected.

Before you build it, list every step, so I can check it."""


def make(flow, area="finance", runs="on demand", writes="none", extra=""):
    return f"""---
name: sample
area: {area}
summary: A sample.
use_when: Use when testing.
inputs:
  - Something
runs: {runs}
writes: {writes}
outputs: Text.
---

# Sample

## Flow description

```text
{flow}
```

## Before you run it

- Nothing.

## What you get

Text.
{extra}
## Boundaries

It reads only.
"""

GOOD = make(READ_FLOW)
WRITES = make(WRITE_FLOW, writes="Sends notes.", extra="\n## What it writes\n\nNotes.\n")

CASES = [
    # (label, folder, stem, text, expected substring or None for clean)
    ("clean read only flow", "finance", "sample", GOOD, None),
    ("clean flow that writes", "finance", "sample", WRITES, None),
    ("missing field", "finance", "sample", GOOD.replace("use_when: Use when testing.\n", ""), "use_when is missing"),
    ("name mismatch", "finance", "other", GOOD, "does not match the file name"),
    ("area mismatch", "people", "sample", GOOD, "does not match its folder"),
    ("unknown folder", "misc", "sample", GOOD.replace("area: finance", "area: misc"), "is not one of"),
    ("unknown runs", "finance", "sample", GOOD.replace("runs: on demand", "runs: hourly"), "runs 'hourly'"),
    ("writes without section", "finance", "sample", GOOD.replace("writes: none", "writes: Sends notes."), "no '## What it writes'"),
    ("scheduled flow that writes", "finance", "sample", WRITES.replace("runs: on demand", "runs: weekly"), "must only read"),
    ("missing section", "finance", "sample", GOOD.replace("## Boundaries", "## Limits"), "missing section"),
    ("sections out of order", "finance", "sample",
        GOOD.replace("## What you get\n\nText.\n\n## Boundaries\n\nIt reads only.\n",
                     "## Boundaries\n\nIt reads only.\n\n## What you get\n\nText.\n"), "out of order"),
    ("two text blocks", "finance", "sample", GOOD + "\n```text\nmore\n```\n", "expected one"),
    ("no step review", "finance", "sample", GOOD.replace("Before you build it, list", "List"), "before you build it"),
    ("read only flow that does not say so", "finance", "sample", GOOD.replace("The flow only reads. ", ""), "only reads"),
    ("write verb in a read only flow", "finance", "sample",
        GOOD.replace("Create a table of the main points.", "Send the table to the team."), "write verb"),
    ("create aimed at a record", "finance", "sample",
        GOOD.replace("Create a table of the main points.", "Create a ticket for each point."), "write verb"),
    ("add across a wrapped line", "finance", "sample",
        GOOD.replace("Create a table of the main points.", "Then add each point\n   as a task in the tracker."), "write verb"),
    ("negative control: create a table is not a write", "finance", "sample", GOOD, None),
    ("negative control: negation on the wrapped line", "finance", "sample",
        GOOD.replace("Create a table of the main points.", "It must not email anyone or\n   update any system."), None),
    ("writes with no approval step", "finance", "sample",
        WRITES.replace("2. Wait for my approval. Show me every draft and let me approve or\n   reject each one.\n", "2. Check each draft.\n"),
        "Wait for my approval"),
    ("write step far from its approval", "finance", "sample",
        WRITES.replace("3. Send only the notes I approved.", "3. Sort the notes.\n4. Send the notes."),
        "step 4 writes"),
]


def main():
    bad = 0
    for label, folder, stem, text, expect in CASES:
        fm, body = check.front_matter(text)
        found = check.check_flow(f"flows/{folder}/{stem}.md", folder, stem, fm, body)
        if expect is None and found:
            print(f"FAIL {label}: expected clean, got {found}"); bad += 1
        elif expect is not None and not any(expect in f for f in found):
            print(f"FAIL {label}: expected {expect!r}, got {found}"); bad += 1
    tmp = os.path.join(check.ROOT, "tools", "_dash_probe.md")
    open(tmp, "w", encoding="utf-8").write("a " + chr(0x2014) + " b\n")
    try:
        if not any("_dash_probe" in p for p in check.check_dashes()):
            print("FAIL dash rule: em dash not caught"); bad += 1
    finally:
        os.remove(tmp)
    print(f"{len(CASES) + 1} cases, {bad} problems")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
