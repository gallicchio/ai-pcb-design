#!/usr/bin/env python3
"""Regenerate the indexes of the guide from the rule files themselves.

    python3 scripts/build_index.py           rewrite the generated parts
    python3 scripts/build_index.py --check   exit 1 if any generated part is stale

What it writes, always between `<!-- index:begin -->` and `<!-- index:end -->` markers so
that the hand-written text around them is never touched:

  guide/<topic>/README.md   a table of the topic's files, then every rule's bold lead under
                            its heading, each heading with its rule count and the newest
                            date its rules cite
  guide/README.md           one row per topic: files, rules, size, newest date

A "rule" is a top-level list item of a rule file; its "lead" is the bold text it opens
with (or its first sentence). The index is therefore always the rule files' own words:
to change an index line, change the rule.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUIDE = ROOT / "guide"
BEGIN, END = "<!-- index:begin -->", "<!-- index:end -->"
DATE = re.compile(r"\b(20\d\d-[01]\d-[0-3]\d)\b")
ITEM = re.compile(r"^(- |\* |\d+\. )")
FENCE = re.compile(r"^\s*```")


def anchor(title):
    """GitHub's anchor for a heading."""
    a = title.strip().lower()
    a = re.sub(r"[^\w\- ]", "", a)
    return a.replace(" ", "-")


def lead_of(first_lines):
    """A rule's index line: its bold lead, or its first sentence."""
    t = " ".join(x.strip() for x in first_lines)
    t = ITEM.sub("", t, count=1)
    m = re.match(r"\*\*(.+?)\*\*", t)
    if m:
        lead = m.group(1).strip()
        if len(lead.split()) <= 3:
            # a label ("Pins.", "A fuse") rather than a sentence: carry on to the end of the
            # rule's first sentence, so that the index line says what the rule is
            rest = re.sub(r"^[\s:.]*(- )?", "", t[m.end():]).replace("**", "")
            more = re.match(r"(.{15,150}?\.)(\s|$)", rest)
            more = (more.group(1) if more else rest[:130]).strip()
            if more:
                lead = lead.rstrip(".: ") + (": " if lead[-1] in ".:" else " ") + more
    else:
        t = re.sub(r"[*`]", "", t)
        m = re.match(r"(.{20,150}?[.:;])(\s|$)", t)
        lead = m.group(1) if m else t[:130]
    lead = lead.strip().rstrip(".:;")
    return lead if len(lead) <= 170 else lead[:167].rstrip() + "..."


def parse(path):
    """-> title, scope, [(heading, [lead, ...], newest_date)]"""
    lines = path.read_text().split("\n")
    title, scope, sections = path.stem, "", []
    cur = None
    in_fence = False
    i = 0
    while i < len(lines):
        ln = lines[i]
        if FENCE.match(ln):
            in_fence = not in_fence
        elif not in_fence:
            if ln.startswith("# ") and title == path.stem:
                title = ln[2:].strip()
                j = i + 1
                while j < len(lines) and not lines[j].strip():
                    j += 1
                if j < len(lines) and not lines[j].startswith("#") and not ITEM.match(lines[j]):
                    k = j
                    while k < len(lines) and lines[k].strip():
                        k += 1
                    scope = " ".join(x.strip() for x in lines[j:k])
            elif ln.startswith("## "):
                cur = {"heading": ln[3:].strip(), "leads": [], "dates": []}
                sections.append(cur)
            elif cur is not None and ITEM.match(ln):
                cur["leads"].append(lead_of(lines[i:i + 5]))
        if cur is not None:
            cur["dates"] += DATE.findall(ln)
        i += 1
    return title, scope, [(s["heading"], s["leads"], max(s["dates"]) if s["dates"] else "") for s in sections]


def size(path):
    kb = path.stat().st_size / 1000
    return f"{kb:.0f} KB (~{kb / 4:.0f}k tokens)" if kb >= 2 else f"{path.stat().st_size} bytes"


def topic_index(tdir):
    files = sorted(p for p in tdir.glob("*.md") if p.name != "README.md")
    rows, detail = [], []
    n_rules, newest_all, bytes_all = 0, "", 0
    for p in files:
        title, scope, sections = parse(p)
        n = sum(len(leads) for _, leads, _ in sections)
        newest = max((d for _, _, d in sections if d), default="")
        n_rules += n
        newest_all = max(newest_all, newest)
        bytes_all += p.stat().st_size
        rows.append(f"| [{p.name}]({p.name}) | {title} | {n} | {size(p)} | {newest or '-'} |")
        detail.append(f"### [{title}]({p.name})")
        detail.append("")
        for heading, leads, date in sections:
            if not leads:
                continue
            tag = f"{len(leads)} rule{'s' if len(leads) != 1 else ''}" + (f", newest {date}" if date else "")
            detail.append(f"**[{heading}]({p.name}#{anchor(heading)})** ({tag})")
            detail.append("")
            detail += [f"- {lead}" for lead in leads]
            detail.append("")
    out = ["## Files in this topic", "",
           "| file | covers | rules | size | newest lesson |", "|---|---|---|---|---|", *rows, "",
           "## Every rule, by file and heading", "",
           "Each line is a rule's own opening words. Open the file at the heading for the reason,",
           "the evidence and how to check it.", "", *detail]
    return "\n".join(out).rstrip("\n"), len(files), n_rules, bytes_all, newest_all


def splice(path, generated):
    text = path.read_text() if path.exists() else f"# {path.parent.name}\n\n{BEGIN}\n{END}\n"
    if BEGIN not in text or END not in text:
        raise SystemExit(f"{path.relative_to(ROOT)}: missing {BEGIN} / {END} markers")
    head, rest = text.split(BEGIN, 1)
    _, tail = rest.split(END, 1)
    return f"{head}{BEGIN}\n{generated}\n{END}{tail}"


def first_sentence_after_title(path):
    """The topic README's own 'read this when' line: the first paragraph under its title."""
    lines = path.read_text().split("\n")
    for i, ln in enumerate(lines):
        if ln.startswith("# "):
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            k = j
            while k < len(lines) and lines[k].strip() and not lines[k].startswith(("#", "<!--")):
                k += 1
            return " ".join(x.strip() for x in lines[j:k])
    return ""


def main():
    check = "--check" in sys.argv
    stale = []
    rows = []
    for tdir in sorted(p for p in GUIDE.iterdir() if p.is_dir()):
        gen, n_files, n_rules, nbytes, newest = topic_index(tdir)
        readme = tdir / "README.md"
        new = splice(readme, gen)
        if not readme.exists() or readme.read_text() != new:
            stale.append(readme)
            if not check:
                readme.write_text(new)
        when = first_sentence_after_title(readme) if readme.exists() else ""
        rows.append(f"| [{tdir.name}]({tdir.name}/README.md) | {when} | {n_files} | {n_rules} | "
                    f"{nbytes / 1000:.0f} KB | {newest or '-'} |")
    top = GUIDE / "README.md"
    gen = "\n".join(["| topic | read it when | files | rules | size | newest lesson |",
                     "|---|---|---|---|---|---|", *rows])
    new = splice(top, gen)
    if not top.exists() or top.read_text() != new:
        stale.append(top)
        if not check:
            top.write_text(new)
    if check and stale:
        print("stale indexes (run python3 scripts/build_index.py):")
        for p in stale:
            print("  ", p.relative_to(ROOT))
        return 1
    if not check:
        print(f"indexes written: {len(stale)} file(s) changed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
