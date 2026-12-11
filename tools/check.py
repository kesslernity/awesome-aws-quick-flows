#!/usr/bin/env python3
"""Check the flow library and keep the README counts and list in step.

Usage:
  python3 tools/check.py           rewrite the README counts and list, then check
  python3 tools/check.py --check   check only; exit 1 if anything is wrong

Rules, in the order they are checked:
  1. Every flow file has the front matter fields in REQUIRED, its name
     matches the file name, and its area matches its folder.
  2. area is one of AREAS, and runs is one of RUNS.
  3. writes is "none", or the file has a "## What it writes" section.
  4. The sections appear in SECTIONS order, and there is exactly one
     ```text block, under "## Flow description".
  5. No en dash or em dash anywhere in a Markdown, JSON or Python file.
  6. Read only by default: in a flow whose writes is "none", every
     sentence that uses a write verb, or creates or updates something
     outside the conversation, also says not, no or never. That flow
     also says it only reads.
  7. Every flow asks Quick to list its steps before you build it.
  8. A flow that writes waits for approval first: it says "wait for my
     approval", and every numbered step with a write verb is, or comes
     straight after, a step that mentions approval.
  9. A flow that runs on a timetable only reads: its writes is "none".
 10. The README counts and flow list match the files.
Standard library only.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AREAS = ["my-work", "finance", "people", "projects", "it-ops", "customers", "updates"]
# Headings in the README list, written for the people who use the flows.
AREA_TITLES = {"my-work": "Your own week",
               "finance": "Money, invoices and renewals",
               "people": "People and new joiners",
               "projects": "Projects",
               "it-ops": "IT and operations",
               "customers": "Customers",
               "updates": "Updates and news"}
RUNS = ["on demand", "weekly", "daily"]
README_REQUIRED = ["n-flows", "list"]
REQUIRED = ["name", "area", "summary", "use_when", "inputs", "runs", "writes", "outputs"]
SECTIONS = ["## Flow description", "## Before you run it", "## What you get", "## Boundaries"]
# Verbs that always change something outside the conversation.
WRITE_VERBS = r"\b(send|sends|post|posts|email|emails|delete|deletes|assign|assigns|submit|submits|publish|publishes|share|shares|schedule|schedules|pay|pays)\b"
# create, add and update are writes only when aimed at something outside
# the conversation: "create a table" is output, "create a ticket" is a write.
WRITE_OBJECTS = r"\b(create|creates|add|adds|update|updates)\b[^.]*\b(record|records|ticket|tickets|issue|issues|task|tasks|event|events|file|files|page|pages|message|messages|entry|entries|item|items|user|users|account|accounts|system|systems|queue|tracker)\b"
NEGATION = r"\b(not|no|never|don't|doesn't)\b"
DASHES = (chr(0x2013), chr(0x2014))


def front_matter(text):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return None, text
    fields, key = {}, None
    for line in text[4:end].splitlines():
        if line.startswith("  - ") and key:
            item = line[4:].strip()
            fields[key].append(json.loads(item) if item.startswith('"') else item)
        elif ":" in line:
            key, value = line.split(":", 1)
            key, value = key.strip(), value.strip()
            if value.startswith('"'):
                value = json.loads(value)
            fields[key] = value if value else []
    return fields, text[end + 5:]


def sentences(text):
    """Join wrapped lines, then split into sentences and list items."""
    text = re.sub(r"\n(?!\s*(\d+\.|-|\n|[A-Z][a-z]+:\n))", " ", text)
    parts = re.split(r"(?<=[.!?])\s+|\n+", text)
    return [re.sub(r"\s+", " ", p).strip() for p in parts if p.strip()]


def steps(text):
    """Return the numbered steps as {number: text}, wrapped lines joined."""
    out, current = {}, None
    for line in text.splitlines():
        m = re.match(r"^(\d+)\.\s+(.*)", line)
        if m:
            current = int(m.group(1))
            out[current] = m.group(2)
        elif current is not None and line.startswith("   "):
            out[current] += " " + line.strip()
        else:
            current = None
    return out


def is_write(sentence):
    return (re.search(WRITE_VERBS, sentence, re.I) or re.search(WRITE_OBJECTS, sentence, re.I)) \
        and not re.search(NEGATION, sentence, re.I)


def load():
    flows, problems = [], []
    for area in sorted(os.listdir(os.path.join(ROOT, "flows"))):
        folder = os.path.join(ROOT, "flows", area)
        if not os.path.isdir(folder):
            continue
        for fn in sorted(os.listdir(folder)):
            if not fn.endswith(".md"):
                continue
            path = os.path.join("flows", area, fn)
            text = open(os.path.join(ROOT, path), encoding="utf-8").read()
            fm, body = front_matter(text)
            if fm is None:
                problems.append(f"{path}: no front matter")
                continue
            flows.append((path, area, fn[:-3], fm, body))
    return flows, problems


def check_flow(path, folder, stem, fm, body):
    out = []
    for k in REQUIRED:
        if k not in fm or fm[k] in ("", []):
            out.append(f"{path}: front matter field {k} is missing or empty")
    if fm.get("name") != stem:
        out.append(f"{path}: name {fm.get('name')!r} does not match the file name")
    if fm.get("area") != folder:
        out.append(f"{path}: area {fm.get('area')!r} does not match its folder")
    if folder not in AREAS:
        out.append(f"{path}: folder {folder!r} is not one of {', '.join(AREAS)}")
    if fm.get("runs") not in RUNS:
        out.append(f"{path}: runs {fm.get('runs')!r} is not one of {', '.join(RUNS)}")
    writes = fm.get("writes")
    if writes != "none" and "## What it writes" not in body:
        out.append(f"{path}: writes is {writes!r} but there is no '## What it writes' section")
    if writes != "none" and fm.get("runs") != "on demand":
        out.append(f"{path}: a flow that runs {fm.get('runs')} must only read; set writes to none")
    pos = [body.find("\n" + s + "\n") for s in SECTIONS]
    if any(p < 0 for p in pos):
        out.append(f"{path}: missing section(s): " + ", ".join(s for s, p in zip(SECTIONS, pos) if p < 0))
    elif pos != sorted(pos):
        out.append(f"{path}: sections are out of order")
    blocks = re.findall(r"```text\n(.*?)\n```", body, re.S)
    if len(blocks) != 1:
        out.append(f"{path}: expected one ```text block, found {len(blocks)}")
        return out
    flow = blocks[0]
    if pos[0] >= 0 and body.find("```text") < pos[0]:
        out.append(f"{path}: the ```text block is not under ## Flow description")
    low = flow.lower()
    if "before you build it" not in low:
        out.append(f"{path}: a flow must ask to see the steps before you build it")
    if writes == "none":
        if "only reads" not in low:
            out.append(f"{path}: a read only flow must say the flow only reads")
        for sentence in sentences(flow):
            if is_write(sentence):
                out.append(f"{path}: write verb without a negation in a read only flow: {sentence!r}")
    else:
        if "wait for my approval" not in low:
            out.append(f"{path}: a flow that writes must say 'Wait for my approval' before it writes")
        numbered = steps(flow)
        for n, text in numbered.items():
            if any(is_write(s) for s in sentences(text)):
                here = "approv" in text.lower()
                before = "approv" in numbered.get(n - 1, "").lower()
                if not (here or before):
                    out.append(f"{path}: step {n} writes with no approval in it or the step before")
    return out


def check_dashes():
    out = []
    for dirpath, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for fn in files:
            if fn.endswith((".md", ".json", ".py")):
                p = os.path.join(dirpath, fn)
                for n, line in enumerate(open(p, encoding="utf-8"), 1):
                    if any(d in line for d in DASHES):
                        out.append(f"{os.path.relpath(p, ROOT)}:{n}: en or em dash")
    return out


def tag(fm):
    if fm.get("writes") != "none":
        return "Shows you first and acts only on your yes."
    if fm.get("runs") == "weekly":
        return "Only reads. Can run every week."
    if fm.get("runs") == "daily":
        return "Only reads. Can run every day."
    return "Only reads."


def readme_values(flows):
    lines = []
    for a in AREAS:
        rows = [f for f in flows if f[1] == a]
        if not rows:
            continue
        lines.append(f"\n### {AREA_TITLES[a]}\n")
        for path, _, _, fm, body in rows:
            title = re.search(r"^# (.+)$", body, re.M).group(1)
            lines.append(f"- [{title}]({path}): {fm['summary']} *{tag(fm)}*")
    values = {"n-flows": str(len(flows)), "list": "\n".join(lines).strip("\n") + "\n"}
    values["n-writes"] = str(sum(1 for f in flows if f[3].get("writes") != "none"))
    values["n-reads"] = str(sum(1 for f in flows if f[3].get("writes") == "none"))
    values["n-weekly"] = str(sum(1 for f in flows if f[3].get("runs") in ("weekly", "daily")))
    return values


def apply_readme(text, values):
    for key, value in values.items():
        pat = re.compile(r"(<!-- %s:start -->)(.*?)(<!-- %s:end -->)" % (re.escape(key), re.escape(key)), re.S)
        if not pat.search(text):
            if key in README_REQUIRED:
                raise SystemExit(f"README.md: marker {key} not found")
            continue
        wrap = "\n" if key == "list" else ""
        text = pat.sub(lambda m: m.group(1) + wrap + value + m.group(3), text)
    return text


def main():
    check_only = "--check" in sys.argv
    flows, problems = load()
    for f in flows:
        problems += check_flow(*f)
    problems += check_dashes()
    readme = os.path.join(ROOT, "README.md")
    text = open(readme, encoding="utf-8").read()
    new = apply_readme(text, readme_values(flows))
    if new != text:
        if check_only:
            problems.append("README.md: counts or list out of date; run tools/check.py")
        else:
            open(readme, "w", encoding="utf-8").write(new)
            print("README.md updated")
    for line in problems:
        print(line)
    print(f"{len(flows)} flows, {len(problems)} problems")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
