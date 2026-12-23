#!/usr/bin/env python3
"""The gate for this repository. Run it before every commit; the pre-commit hook does.

    python3 scripts/check.py            everything
    python3 scripts/check.py --privacy  the privacy scan only

It fails on:
  1. privacy    a home-directory path, an e-mail address, a private network address, a
                credential, or a term on the private deny list, anywhere in a tracked or
                about-to-be-tracked file
  2. links      a relative Markdown link whose file or heading does not exist
  3. budgets    a page that has outgrown its size limit (see BUDGETS below): split it
  4. indexes    a generated index that no longer matches the rule files
  5. structure  a topic without a README, a rule file without a title or headings

Sizes are budgets for a reader's attention, not style: an agent should be able to read the
entry page and one topic's README for a few thousand tokens, and open one rule file for a
few thousand more.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# (glob, limit in KB, what to do about it)
BUDGETS = [
    ("AGENTS.md", 12, "it is the page every agent reads first: move detail into a topic"),
    ("MAINTAINING.md", 14, "move examples out, keep the rules"),
    ("INBOX.md", 12, "file its entries under their topics"),
    ("guide/*/README.md", 40, "the topic has too many rules for one index: split the topic"),
    ("guide/*/[!R]*.md", 48, "split the file by heading into two files"),
]
INBOX_MAX_ENTRIES = 25
START_WITH_MAX = 10          # rules under a topic README's "Start with these"

# ---- privacy -------------------------------------------------------------------------------
PRIVACY = [
    (r"/home/(?!user\b|you\b|me\b|USER\b)[a-z][a-z0-9_-]+", "a path under someone's home directory"),
    (r"/Users/(?!user\b|you\b|me\b|USER\b)[A-Za-z][A-Za-z0-9_-]+", "a path under someone's home directory"),
    (r"[A-Za-z]:\\Users\\[A-Za-z]", "a path under someone's home directory"),
    (r"[A-Za-z0-9._%+-]+@(?!anthropic\.com|example\.(?:com|org)|github\.com)[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[a-z]{2,}",
     "an e-mail address (or a user@host)"),
    (r"\b(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b", "a private network address"),
    (r"\b(?:ghp|gho|ghu|ghs|github_pat)_[A-Za-z0-9_]{20,}", "a GitHub token"),
    (r"\bsk-[A-Za-z0-9_-]{20,}", "an API key"),
    (r"\bAKIA[0-9A-Z]{16}\b", "an AWS key"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "a private key"),
    (r"(?i)\b(?:password|passwd|api[_-]?key|secret|token)\s*[:=]\s*['\"]?[A-Za-z0-9+/_-]{12,}", "a credential"),
]
SKIP_DIRS = {".git", "private", "__pycache__"}
TEXT_SUFFIXES = {".md", ".py", ".sh", ".txt", ".json", ".yml", ".yaml", ".toml", ".cfg", ".csv", ".tsv", ""}


def repo_files():
    try:
        out = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-co", "--exclude-standard"],
                             capture_output=True, text=True, check=True).stdout.split("\n")
        files = [ROOT / f for f in out if f]
    except Exception:
        files = [p for p in ROOT.rglob("*") if p.is_file()]
    return sorted(p for p in files if p.is_file() and not (set(p.relative_to(ROOT).parts) & SKIP_DIRS))


def deny_list():
    p = ROOT / "private" / "denylist.txt"
    if not p.exists():
        return None
    terms = []
    for ln in p.read_text().split("\n"):
        ln = ln.split("#", 1)[0].strip() if not ln.startswith("\\#") else ln[1:]
        if ln:
            terms.append(re.compile(ln))
    return terms


def check_privacy(files):
    errs = []
    deny = deny_list()
    me = Path(__file__).resolve()
    for p in files:
        if p.suffix not in TEXT_SUFFIXES or p.resolve() == me:
            continue
        try:
            text = p.read_text()
        except (UnicodeDecodeError, OSError):
            continue
        rel = p.relative_to(ROOT)
        for n, ln in enumerate(text.split("\n"), 1):
            if "privacy-ok" in ln:
                continue
            for pat, what in PRIVACY:
                m = re.search(pat, ln)
                if m:
                    errs.append(f"{rel}:{n}: {what}: {m.group(0)[:60]!r}")
            for term in deny or []:
                m = term.search(ln)
                if m:
                    errs.append(f"{rel}:{n}: a term on the private deny list: {m.group(0)!r}")
    note = None
    if deny is None:
        note = ("privacy: private/denylist.txt is not here, so only the pattern scan ran. "
                "Clone the private overlay (see MAINTAINING.md) before committing lessons from a private board.")
    return errs, note


# ---- links ---------------------------------------------------------------------------------
LINK = re.compile(r"(?<!\!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def anchor(title):
    a = re.sub(r"[`*_]", "", title.strip().lower())
    a = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", a)
    a = re.sub(r"[^\w\- ]", "", a)
    return a.replace(" ", "-")


def anchors_of(path, cache={}):
    if path not in cache:
        seen, out = {}, set()
        in_fence = False
        for ln in path.read_text().split("\n"):
            if re.match(r"^\s*```", ln):
                in_fence = not in_fence
            m = None if in_fence else re.match(r"^#{1,6} (.*)", ln)
            if m:
                a = anchor(m.group(1))
                k = seen.get(a, 0)
                seen[a] = k + 1
                out.add(a if k == 0 else f"{a}-{k}")
            for m2 in re.finditer(r"<a (?:id|name)=\"([^\"]+)\"", ln):
                out.add(m2.group(1))
        cache[path] = out
    return cache[path]


def check_links(files):
    errs = []
    for p in files:
        if p.suffix != ".md":
            continue
        in_fence = False
        for n, ln in enumerate(p.read_text().split("\n"), 1):
            if re.match(r"^\s*```", ln):
                in_fence = not in_fence
            if in_fence:
                continue
            for m in LINK.finditer(re.sub(r"`[^`]*`", "", ln)):
                target = m.group(1)
                if re.match(r"^[a-z][a-z0-9+.-]*:", target) or target.startswith("<"):
                    continue
                path_part, _, frag = target.partition("#")
                dest = (p.parent / path_part).resolve() if path_part else p
                rel = p.relative_to(ROOT)
                if not dest.exists():
                    errs.append(f"{rel}:{n}: link to a file that is not there: {target}")
                elif frag and dest.suffix == ".md" and frag.lower() not in anchors_of(dest):
                    errs.append(f"{rel}:{n}: link to a heading that is not there: {target}")
    return errs


# ---- budgets and structure -----------------------------------------------------------------
def check_budgets():
    errs = []
    for pattern, kb, advice in BUDGETS:
        for p in sorted(ROOT.glob(pattern)):
            size = p.stat().st_size / 1000
            if size > kb:
                errs.append(f"{p.relative_to(ROOT)}: {size:.0f} KB, over its {kb} KB budget: {advice}")
    inbox = ROOT / "INBOX.md"
    if inbox.exists():
        n = sum(1 for ln in inbox.read_text().split("\n") if re.match(r"^- \*\*", ln))
        if n > INBOX_MAX_ENTRIES:
            errs.append(f"INBOX.md: {n} entries, over {INBOX_MAX_ENTRIES}: file them under their topics")
    for p in sorted(ROOT.glob("guide/*/README.md")):
        m = re.search(r"^## Start with these\n(.*?)(?=^## |^<!--)", p.read_text(), re.M | re.S)
        n = len(re.findall(r"^- ", m.group(1), re.M)) if m else 0
        if n > START_WITH_MAX:
            errs.append(f"{p.relative_to(ROOT)}: {n} rules under 'Start with these', over {START_WITH_MAX}: "
                        "adding one means deciding which one leaves")
    return errs


def check_structure():
    errs = []
    guide = ROOT / "guide"
    if not guide.is_dir():
        return ["guide/ is missing"]
    for tdir in sorted(p for p in guide.iterdir() if p.is_dir()):
        rel = tdir.relative_to(ROOT)
        if not (tdir / "README.md").exists():
            errs.append(f"{rel}: no README.md")
        rule_files = [p for p in tdir.glob("*.md") if p.name != "README.md"]
        if not rule_files:
            errs.append(f"{rel}: no rule files")
        for p in rule_files:
            text = p.read_text()
            if not text.startswith("# "):
                errs.append(f"{p.relative_to(ROOT)}: must open with a '# ' title")
            if "\n## " not in text:
                errs.append(f"{p.relative_to(ROOT)}: no '## ' heading; rules sit under headings")
    return errs


def check_indexes():
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_index.py"), "--check"],
                       capture_output=True, text=True)
    return [ln for ln in (r.stdout + r.stderr).split("\n") if ln.strip()] if r.returncode else []


def main():
    files = repo_files()
    results = []
    perr, note = check_privacy(files)
    results.append(("privacy", perr))
    if "--privacy" not in sys.argv:
        results += [("links", check_links(files)), ("budgets", check_budgets()),
                    ("structure", check_structure()), ("indexes", check_indexes())]
    bad = 0
    for name, errs in results:
        print(f"{name}: " + ("ok" if not errs else f"{len(errs)} problem(s)"))
        for e in errs[:60]:
            print("   ", e)
        if len(errs) > 60:
            print(f"    ... and {len(errs) - 60} more")
        bad += len(errs)
    if note:
        print(note)
    print(f"{len(files)} files checked: " + ("PASS" if not bad else "FAIL"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
