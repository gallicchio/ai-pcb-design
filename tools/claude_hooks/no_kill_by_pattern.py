#!/usr/bin/env python3
"""no_kill_by_pattern.py: a Claude Code PreToolUse hook that refuses a Bash command which stops processes by a name or a pattern.

On a workstation shared by many agent sessions the same interpreters, solvers and script names run in all of them, and
`pkill -f X` cannot tell one session's processes from another's. The incidents are in guide/agent-ops/jobs-and-sessions.md.

Refused:  pkill, killall, killall5                           wherever the shell would run them: after ; && | in $( ), bash -c '...',
                                                             ssh host '...', behind sudo, nice, timeout, xargs, env, nohup, setsid
                                                             (not pkill -P PID, -g PGID, -s SID, -F FILE: those name a handle;
                                                             nor pkill -0: a test)
          kill of what pgrep, pidof, lsof or ps found        kill $(pgrep ...), pgrep ... | xargs kill, P=$(pgrep ...); kill $P,
                                                             a loop over their output: a number is followed from the search
                                                             through variables, for and read to the kill
          kill -9 -1 and the like                            every process of the user
Passed:   kill 12345, kill "$(cat run.pid)", kill -- -"$(cat run.pgid)", kill $!, kill %1, kill -0 (a test, not a signal),
          a number you hold that is looked at first: for p in 123 456; do ps -o args= -p $p | grep -q run.py && kill $p; done,
          the children, group or session of one: pgrep -P PID, ps -o pgid= -s SID,
          pgrep, pidof and ps by themselves (looking is fine), and the words in grep, echo, a commit message or a here-document

It is a check, not a fence: a kill inside a script file, in Python's os.kill, of numbers that a search wrote to a file, or spelled
some other way passes. It refuses with the reason and with what to do instead, which the agent is shown (Claude Code's hooks
reference, read 2026-12-24: `permissionDecision: "deny"`). Anything it cannot parse it lets through.

Switch it on for all of a user's sessions in ~/.claude/settings.json, or for one project in its .claude/settings.json:

    {"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "timeout": 10, "command":
        "f=\"$HOME/<where this repository is>/tools/claude_hooks/no_kill_by_pattern.py\"; [ -f \"$f\" ] && python3 \"$f\" || true"}]}]}}

The command must not fail when this file is missing: `python3 FILE` alone exits with 2 then, and exit 2 from a PreToolUse hook
refuses the call, so every shell command of every session would be refused on a computer without this repository (tried with
Claude Code 2.1.358: `echo hello` was refused). Running sessions take the change up at once; `/hooks` shows what is set.
Hooks from settings files also run inside sub-agents, which read no guide (the same documentation, "Sub-agents").

    python3 no_kill_by_pattern.py --self-test       its own cases: each must be refused or passed as listed
    echo '{"tool_name": "Bash", "tool_input": {"command": "pkill -f x"}}' | python3 no_kill_by_pattern.py
"""
import json
import re
import sys

KILLERS = {"pkill", "killall", "killall5"}
NOT_COMMANDS = {"for", "case", "select", "function", "in", "type", "which", "man", "whatis", "apropos", "alias", "export", "local", "declare",
                "readonly", "unset"}
RESERVED = {"if", "then", "elif", "else", "do", "while", "until", "!", "{", "}", "time", "coproc"}
# a wrapper runs the command that follows it: the options of it that take a value, and how many words stand before the command
WRAPPERS = {"sudo": ("ughpCDRTU", 0), "doas": ("uC", 0), "nice": ("n", 0), "ionice": ("cnp", 0), "timeout": ("sk", 1), "stdbuf": ("ioe", 0),
            "xargs": ("nPILsdaE", 0), "env": ("uCS", 0), "nohup": ("", 0), "setsid": ("", 0), "command": ("", 0), "builtin": ("", 0),
            "exec": ("a", 0), "chrt": ("", 1), "taskset": ("c", 1), "flock": ("wE", 1), "strace": ("opePs", 0), "unbuffer": ("", 0)}
SHELLS = {"bash", "sh", "zsh", "dash", "ksh", "su", "eval", "ssh", "watch", "parallel"}

HOW = ("Stop only what you started, by the handle you took when you started it:\n"
       "  - a background task of the Bash tool: TaskStop with its task id;\n"
       "  - a job started with `cmd > log 2>&1 & echo $! > job.pid`: kill \"$(cat job.pid)\";\n"
       "  - a tool with its own stop command: that command.\n"
       "If the handle is lost, look in one command and stop in the next: `pgrep -af <words>`, then for each candidate\n"
       "`readlink /proc/PID/cwd` and `ps -o pid,ppid,lstart,args -p PID`, and `kill PID` only for a number that is yours.\n"
       "If you cannot tell whose it is, leave it running and say so. If the owner asked for exactly this command, they can\n"
       "run it themselves by typing `! <command>`. The rule and its incidents: ai-pcb-design, guide/agent-ops/jobs-and-sessions.md.")


def known(w):
    """Whether a word names a process that the command already holds: a number, a variable, a substitution. Not 1, whose children are
    everybody's orphans."""
    w = w.strip("\"'")
    return bool(re.match(r"\d|\$", w)) and w != "1"


def by_handle(name, words):
    """Whether this pgrep, pkill or ps asks about a process that is already known (itself, its children, its group, its session, the one
    in a PID file). The words are taken one by one, so a `-s 5` inside a quoted pattern is no handle, nor are the signals -HUP and -STOP."""
    ps = name == "ps"
    short = r"-[A-Za-z]*[pgsq]" if ps else r"-[a-z]*[Pgs]"
    long_ = ("--pid", "--ppid", "--sid", "--quick-pid") if ps else ("--parent", "--pgroup", "--session")
    skip = False
    for k, w in enumerate(words):
        nxt = words[k + 1] if k + 1 < len(words) else ""
        if skip:
            skip = False
        elif re.fullmatch(short, w) or w in long_:
            if known(nxt):
                return True
            skip = True
        elif re.fullmatch(short + r"[\"']?[\d$].*", w) or (w.startswith(long_) and "=" in w):
            if known(re.sub(r"^--[\w-]+=|^-[A-Za-z]+", "", w)):
                return True
        elif not ps and (re.fullmatch(r"-[a-z]*F", w) and nxt or w.startswith("--pidfile")):
            return True
        elif ps and (re.fullmatch(r"-[A-Za-z]*[oOuUCtGk]|[oOUtk]", w) or w in ("--format", "--sort", "--user", "--User", "--tty", "--group",
                                                                              "--Group", "--cols", "--columns", "--width", "--lines", "--rows")):
            skip = True                                # an option whose value is no process number
        elif ps and re.fullmatch(r"[\"']?(?:\d+(?:,\d+)*|\$\$|\$\{?\w+\}?|\$\(.*\))[\"']?", w) and known(w):
            return True                                # ps 1234
    return False


def finds(text):
    """The search of the whole process table that this text makes, by a name, a pattern or a walk through it, or None. pgrep -P PID,
    ps -p PID and their like ask about a process that is already known: no search."""
    for words, _, _ in simple_commands(text):
        name, args = command_of(words)
        if name in ("pidof", "lsof") or (name in ("pgrep", "ps") and not by_handle(name, args)):
            return " ".join(words)[:60]
    return None


def word_end(t, i):
    """Where the shell word that begins at t[i] ends."""
    n = len(t)
    while i < n:
        c = t[i]
        if c == "\\":
            i += 2
        elif c == "'":
            j = t.find("'", i + 1)
            i = n if j < 0 else j + 1
        elif c == '"':
            i += 1
            while i < n and t[i] != '"':
                i = i + 2 if t[i] == "\\" else closing(t, i + 2) + 1 if t.startswith("$(", i) else i + 1
            i += 1
        elif t.startswith("$(", i):
            i = closing(t, i + 2) + 1
        elif c == "`":
            j = t.find("`", i + 1)
            i = n if j < 0 else j + 1
        elif c in " \t\n;&|()<>":
            break
        else:
            i += 1
    return min(i, n)


def flow(text, seeds):
    """Every time a variable gets a value, in the order of the text: (where, its name, the search its value comes from or None, the
    variables in its value). Assigned, looped over with for, or read (the seeds)."""
    events = list(seeds)
    for m in re.finditer(r"(?<![\w$])([A-Za-z_]\w*)\+?=", text):
        value = text[m.end():word_end(text, m.end())]
        events.append((m.start(), m.group(1), finds(value), re.findall(r"\$\{?([A-Za-z_]\w*)", value)))
    for m in re.finditer(r"\bfor\s+([A-Za-z_]\w*)\s+in\s", text):
        i = m.end()
        while i < len(text) and text[i] not in ";\n":
            i = max(word_end(text, i), i + 1)
        events.append((m.start(), m.group(1), finds(text[m.end():i]), re.findall(r"\$\{?([A-Za-z_]\w*)", text[m.end():i])))
    return sorted(events, key=lambda e: e[0])


def found_before(events, where):
    """The variables that hold what a search found, at this place in the text. Once found stays found: a later value does not clear it,
    since one of the two may be the one that is used."""
    bad = {}
    for at, name, how, names in events:
        if at > where:
            break
        how = how or next((bad[v] for v in names if v in bad), None)
        if how:
            bad[name] = how
    return bad


def strip_heredocs(text):
    """The bodies of here-documents are data, not commands."""
    out, lines, i = [], text.split("\n"), 0
    while i < len(lines):
        line = lines[i]
        out.append(line)
        i += 1
        for m in re.finditer(r"(?<!<)<<(?!<)-?\s*['\"\\]?([A-Za-z_][A-Za-z0-9_]*)", line):
            while i < len(lines) and lines[i].strip() != m.group(1):
                i += 1
            i += 1
    return "\n".join(out)


def closing(t, i, open_ch="(", close_ch=")"):
    """Where the bracket opened before t[i] closes; quoted text is passed over."""
    depth = 0
    while i < len(t):
        c = t[i]
        if c == "\\":
            i += 2
            continue
        if c == "'":
            j = t.find("'", i + 1)
            i = len(t) if j < 0 else j + 1
            continue
        if c == '"':
            i += 1
            while i < len(t) and t[i] != '"':
                i += 2 if t[i] == "\\" else 1
        elif c == open_ch:
            depth += 1
        elif c == close_ch:
            if not depth:
                return i
            depth -= 1
        i += 1
    return len(t)


def simple_commands(text):
    """Every simple command of a shell text as (its words, the earlier stages of its pipeline, where in the text it begins), those inside
    $( ), backticks and bash -c too. A word keeps its quotes and substitutions as they were written."""
    todo = [(text, 0)]
    while todo:
        t, base = todo.pop()
        n, i, words, word, before, start = len(t), 0, [], [], [], None

        def flush():
            if word:
                words.append("".join(word))
                del word[:]
        while i <= n:
            c = t[i] if i < n else "\n"
            if start is None and c not in " \t\n;&|()#":
                start = i
            if c == "\\":
                if t[i + 1:i + 2] != "\n":
                    word.append(t[i + 1:i + 2])
                i += 2
            elif c == "'":
                j = t.find("'", i + 1)
                j = n if j < 0 else j
                word.append(t[i:j + 1])
                i = j + 1
            elif c == '"':
                j = i + 1
                while j < n and t[j] != '"':
                    if t[j] == "\\":
                        j += 2
                    elif t.startswith("$(", j) and not t.startswith("$((", j):
                        k = closing(t, j + 2)
                        todo.append((t[j + 2:k], base + j + 2))
                        j = k + 1
                    elif t[j] == "`":
                        k = t.find("`", j + 1)
                        k = n if k < 0 else k
                        todo.append((t[j + 1:k], base + j + 1))
                        j = k + 1
                    else:
                        j += 1
                word.append(t[i:j + 1])
                i = j + 1
            elif t.startswith("$((", i):
                k = t.find("))", i)
                k = n if k < 0 else k + 1
                word.append(t[i:k + 1])
                i = k + 1
            elif t.startswith("$(", i) or (c in "<>" and t[i + 1:i + 2] == "("):
                k = closing(t, i + 2)
                todo.append((t[i + 2:k], base + i + 2))
                word.append(t[i:k + 1])
                i = k + 1
            elif t.startswith("${", i):
                k = closing(t, i + 2, "{", "}")
                word.append(t[i:k + 1])
                i = k + 1
            elif c == "`":
                k = t.find("`", i + 1)
                k = n if k < 0 else k
                todo.append((t[i + 1:k], base + i + 1))
                word.append(t[i:k + 1])
                i = k + 1
            elif c == "#" and not word:
                k = t.find("\n", i)
                i = n if k < 0 else k
            elif c in " \t":
                flush()
                i += 1
            elif c in ";&|\n()":
                flush()
                pipe = c == "|" and t[i + 1:i + 2] != "|"
                if words:
                    yield words, list(before), base + (start or 0)
                    for w in inner_shell(words):
                        todo.append((w, base + i))     # after everything the outer command has set
                before = before + [" ".join(words)] if pipe else []
                words, start = [], None
                i += 2 if t[i + 1:i + 2] == c and c in "&|;" else 1
            else:
                word.append(c)
                i += 1


def unquote(w):
    if len(w) >= 2 and w[0] == w[-1] and w[0] in "'\"":
        return w[1:-1].replace('\\"', '"') if w[0] == '"' else w[1:-1]
    return None


def inner_shell(words):
    """Quoted text that a shell will run: the word after -c, and the arguments of eval, ssh, watch and their like."""
    name, rest = command_of(words)
    if name not in SHELLS:
        return
    for k, w in enumerate(rest):
        q = unquote(w)
        if q is None:
            continue
        if name in ("eval", "ssh", "watch", "parallel") or (k and re.fullmatch(r"-[A-Za-z]*c", rest[k - 1])):
            yield q


def command_of(words):
    """The program a simple command runs and its arguments, looking through sudo, nice, timeout, xargs and their like. (None, []) if it runs none."""
    w = list(words)
    while w:
        while w and (w[0] in RESERVED or re.match(r"^[A-Za-z_]\w*\+?=", w[0]) or re.match(r"^\d*[<>]", w[0])):
            if re.fullmatch(r"\d*[<>]+&?", w[0]):
                w = w[1:]                              # a redirection whose file is the next word
            w = w[1:]
        if not w:
            return None, []
        name = (unquote(w[0]) or w[0]).rsplit("/", 1)[-1]
        if name in NOT_COMMANDS:
            return None, []
        if name not in WRAPPERS:
            return name, w[1:]
        takes, skip = WRAPPERS[name]
        w = w[1:]
        if name == "command" and w and w[0] in ("-v", "-V"):
            return None, []
        while w and (w[0].startswith("-") or (name == "env" and "=" in w[0])):
            if name == "taskset" and w[0].startswith(("-c", "--cpu-list", "-p", "--pid")):
                skip = 0
            two = len(w[0]) == 2 and w[0][1] in takes
            w = w[2:] if two else w[1:]
        w = w[skip:]
    return None, []


def kill_arguments(args):
    """Of a kill command: whether it only tests or lists, and the words that name what it signals."""
    a = [x for k, x in enumerate(args) if not re.match(r"^\d*[<>]", x) and not (k and re.fullmatch(r"\d*[<>]+&?", args[k - 1]))]
    if not a:
        return False, []
    if a[0] in ("-l", "-L", "--list", "--table", "-0") or (a[0] in ("-s", "-n", "--signal") and a[1:2] in (["0"], ["EXIT"])):
        return True, []
    if a[0] in ("-s", "-n", "--signal"):
        a = a[2:]
    elif a[0] != "--" and a[0].startswith("-"):         # the first word, if it begins with a dash, is always the signal
        a = a[1:]
    if a and a[0] == "--":
        a = a[1:]
    return False, a


def verdict(command):
    """Why this command is refused, or None."""
    text = strip_heredocs(command)
    cmds = [(words, before, where) + command_of(words) for words, before, where in simple_commands(text)]
    if not any(name == "kill" or name in KILLERS for _, _, _, name, _ in cmds):
        return None
    fed = next((how for words, _, _, name, _ in cmds if name == "done" for how in [finds(" ".join(words[1:]))] if how), None)
    seeds = []
    for words, before, where, name, args in cmds:      # read p, at the end of a pipe that searches or fed by one
        if name in ("read", "mapfile", "readarray"):
            how = (finds(" | ".join(before) + " |") if before else None) or finds(" ".join(args))
            if how or fed:
                names = [a for a in args if re.fullmatch(r"[A-Za-z_]\w*", a)] or ["REPLY", "MAPFILE"]
                seeds += [(where if how else -1, a, how or fed, []) for a in names]
    events = flow(text, seeds)

    def from_search(x, where):
        bad = found_before(events, where)
        return finds(x) or next((bad[v] for v in re.findall(r"\$\{?([A-Za-z_]\w*)", x) if v in bad), None)
    for words, before, where, name, args in cmds:
        if name in KILLERS:
            if "-0" in args or "--signal=0" in args or any(a == "--signal" and args[k + 1:k + 2] == ["0"] for k, a in enumerate(args)):
                continue                               # signal 0 asks whether there is such a process, and stops none
            if name == "pkill" and by_handle(name, args) and not from_search(" ".join(args), where):
                continue                               # the children, the group or the session of a process that is known
            return "`%s` stops every process that matches a name or a pattern, and on a shared machine that is other sessions' work too." % name
        if name != "kill":
            continue
        test, whom = kill_arguments(args)
        if test:
            continue
        if any(re.fullmatch(r"[\"']?-1[\"']?", x) for x in whom):
            return "`kill ... -1` signals every process of the user: every session on the machine."
        how = finds(" | ".join(before) + " |") if before else None
        if how and any((unquote(w) or w).rsplit("/", 1)[-1] == "xargs" for w in words):
            return "this `kill` takes its process numbers from `%s`: found by a search, and killed unseen." % how
        for x in whom:
            how = from_search(x, where)
            if how:
                return ("this `kill` signals `%s`, which comes from a search of the process table (`%s`): nobody has looked at what it found."
                        % (x[:40], how))
    return None


CASES = """
refuse  pkill -f "micromamba/envs/em/bin/python -"
refuse  pkill -f night.py; python3 night.py &
refuse  cd build && killall openEMS
refuse  sudo -u bob pkill -9 x
refuse  timeout -s KILL 5 pkill x
refuse  nice -n 19 killall5
refuse  /usr/bin/pkill -f foo
refuse  \\pkill foo
refuse  "pkill" -f foo
refuse  A=1 B=2 pkill foo
refuse  if true; then pkill foo; fi
refuse  sleep 1 & pkill -f foo
refuse  echo start; (cd x; pkill -f run.py)
refuse  x=$(pkill -f foo; echo done)
refuse  echo "$(pkill -f foo)"
refuse  bash -c 'pkill -f foo'
refuse  bash -lc "cd x && pkill -f foo"
refuse  ssh host "pkill -f foo"
refuse  eval "pkill -f foo"
refuse  env -u X pkill foo
refuse  setsid nohup pkill foo
refuse  taskset -c 0-3 pkill foo
refuse  ls 2>/dev/null; 2>/dev/null pkill foo
refuse  kill $(pgrep -f run.py)
refuse  kill -9 `pgrep -f run.py`
refuse  kill -9 "$(pgrep -f run.py | head -1)"
refuse  kill $(pidof openEMS)
refuse  kill $(lsof -t -i:8000)
refuse  pgrep -f run.py | xargs kill -9
refuse  pgrep -f run.py | xargs -r -n1 kill
refuse  ps aux | grep run.py | grep -v grep | awk '{print $2}' | xargs kill
refuse  for p in $(pgrep -f run.py); do kill $p; done
refuse  P=$(pgrep -f run.py); kill $P
refuse  P=$(pgrep -f run.py); sleep 1; kill -TERM "$P" 2>/dev/null
refuse  pgrep -f x | while read p; do kill -9 $p; done
refuse  for p in $(pgrep -f 'run.py child'); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && kill $p; done
refuse  kill -9 -1
refuse  kill -- -1
refuse  kill -s KILL -1
pass    pkill -P $$
pass    pkill -TERM -P "$(cat run.pid)"
pass    pkill -g 12345
pass    pkill -F run.pid
refuse  pkill -9 python
refuse  pkill -u "$USER" -f 'envs/em/bin/python chain.py'
pass    pkill -0 -f "emu/cuts.py" && echo running
pass    killall -0 openEMS 2>/dev/null
refuse  pkill -9 -f "emu/cuts.py"
pass    kill 12345
pass    kill -TERM 12345 12346
pass    kill -9 12345 2>/dev/null
pass    kill "$(cat run.pid)"
pass    kill $(cat build/run.pid)
pass    kill -- -"$(cat run.pgid)"
pass    kill -TERM -- -12345
pass    kill %1
pass    kill $!
pass    kill -0 $P
pass    while kill -0 "$P" 2>/dev/null; do sleep 5; done
pass    P=$(pgrep -f run.py | head -1); while kill -0 $P 2>/dev/null; do sleep 20; done
pass    kill -1 1234
pass    kill -l
pass    kill $PID
pass    for p in 4111 4112; do ps -o pid=,args= -p $p | grep -q "usb.py solve" && kill -STOP $p && echo paused $p; done
pass    for g in 596025 596058; do kill -- -$g; done; sleep 3; ps -eo pid,args | grep run.py
pass    for g in $(ps -o pgid= -s 2086772 | sort -u); do kill -- -$g 2>/dev/null; done
pass    for c in $(pgrep -P "$(cat run.pid)"); do kill $c; done
pass    stop() { ps -o args= -p $1 | grep -q "$2" && kill -- -$1; }; stop 123 run.py
pass    P=$(cat run.pid); G=$(ps -o pgid= -p $P | tr -d ' '); kill -- -$G
pass    kill $(cat a.pid) $(cat b.pid); ps aux | grep run.py
refuse  for p in $(pgrep -f 'tools/route.py'); do for c in $(pgrep -P $p); do kill $c; done; kill $p; done
refuse  P=$(ps -eo pid,args | awk '$3=="./j12.sh" {print $1}'); [ -n "$P" ] && kill -- -$P
refuse  A=$(pgrep -f run.py); B=$A; kill $B
refuse  for p in $(ps -eo pid,args | grep "net.vvp" | grep -v grep | awk '{print $1}'); do kill $p; done
refuse  ps -eo pid,args | grep "[o]penscad" | awk '{print $1}' | xargs -r kill 2>/dev/null
refuse  pkill -P $(pgrep -f run.py)
refuse  pkill -HUP -f run.py
refuse  pkill -STOP "$NAME"
refuse  pkill -f "openEMS -P 3"
refuse  pkill -f "python3 run.py -s 5"
refuse  pkill -P 1 -f run.py
refuse  pkill -f "x --signal 0 y"
refuse  kill $(pgrep -f "run.py -P 12")
refuse  mapfile -t P < <(pgrep -f run.py); kill "${P[@]}"
refuse  while read p; do kill $p; done < <(pgrep -f run.py)
refuse  read p <<< "$(pgrep -f run.py)"; kill $p
refuse  pgrep -f run.py | while read p; do q=$p; kill $q; done
refuse  kill $(ps -u $USER -o pid=)
refuse  ps -eo pid= | xargs kill
refuse  kill $(ps -fu $USER | grep run.py | awk '{print $2}')
refuse  kill $(ps -eF 2>/dev/null | grep run.py | awk '{print $2}')
refuse  kill $(sudo lsof -ti :8080)
pass    kill -- -$(ps -o pgid= $PID | tr -d ' ')
pass    kill $(ps -o ppid= -p "$(cat run.pid)")
pass    ps -o pid= --ppid $(cat run.pid) | xargs -r kill
pass    pgrep -P $$ | xargs -r kill
pass    pkill --signal 0 -f run.py
pass    pkill -TERM -P "$(cat run.pid)"
pass    while read p; do kill $p; done < run.pids
pass    for p in $(cat a.pid) $(cat b.pid); do ps -o args= -p $p | grep -q run.py && kill $p; done
pass    n=$(ps -e | wc -l); echo $n; kill 4123
pass    for d in a b; do p=$(cat $d/pid); for c in $(ps -o pid= --ppid $p); do kill $c; done; kill $p; done; for p in $(ps -o pid= -u $(id -u)); do c=$(readlink /proc/$p/cwd); echo "left $p $c"; done
pass    P=$(cat run.pid); kill $P; sleep 1; P=$(pgrep -f run.py); echo "left: $P"
refuse  P=$(pgrep -f run.py); echo $P; P=$(cat run.pid); kill $P
refuse  bash -c 'P=$(pgrep -f run.py); kill $P'
refuse  P=$(pgrep -f run.py); bash -c "kill $P"
refuse  PIDS=$(pgrep -f run.py) kill $PIDS
refuse  for p in $(ps -o pid= -u $(id -u)); do [ "$(readlink /proc/$p/cwd)" = "$S/t" ] && kill $p; done
refuse  echo "$(for p in $(pgrep -f run.py); do kill $p; done)"
pass    PID=$(cat x.pid); kill $PID
pass    PID=$(cat x.pid); kill $PID; sleep 1; pgrep -af run.py
pass    pgrep -af run.py; kill 12345
pass    kill "$(cat run.pid)"; sleep 1; pgrep -af run.py
pass    python3 run.py > run.log 2>&1 & echo $! > run.pid
pass    xargs kill < pids.txt
pass    cat pids.txt | xargs kill
pass    pgrep -af run.py
pass    ps aux | grep run.py
pass    for p in $(pgrep -f 'run.py child'); do readlink /proc/$p/cwd; ps -o pid,lstart,args -p $p; done
pass    grep -rn pkill guide/
pass    git ls-files | xargs grep -n pkill
pass    sudo grep pkill /etc/x
pass    echo "never pkill"
pass    echo pkill | cat
pass    git commit -m "pkill rule"
pass    git commit -m "agent-ops: never pkill -f by a pattern; kill $(echo no)"
pass    man pkill
pass    command -v pkill
pass    which killall
pass    type pkill
pass    ls # pkill -f x
pass    python3 sim/field/run.py stop
pass    tmux kill-session -t x
pass    echo 'kill $(pgrep x)'
pass    python3 -c "print('pkill')"
pass    nice -n 19 python3 solve.py
pass    timeout 600 python3 x.py
pass    cat > x.md <<'E'\\npkill -f foo\\nkill $(pgrep x)\\nE
pass    python3 - <<EOF\\nimport os\\nprint("pkill -f x")\\nEOF\\necho done
refuse  cat > x.md <<'E'\\ntext\\nE\\npkill -f foo
pass    echo $((1<<4)); kill 123
"""


def self_test():
    bad = 0
    for line in CASES.strip().split("\n"):
        want, command = line.split(None, 1)
        command = command.replace("\\n", "\n").replace("\\\\", "\\")
        got = "refuse" if verdict(command) else "pass"
        if got != want:
            bad += 1
            print("WRONG: wanted %s, got %s: %r  %s" % (want, got, command, verdict(command) or ""))
    n = len(CASES.strip().split("\n"))
    print("%d cases, %d wrong" % (n, bad))
    return 1 if bad else 0


def main():
    if "--self-test" in sys.argv:
        return self_test()
    try:
        event = json.load(sys.stdin)
        if event.get("tool_name") != "Bash":
            return 0
        why = verdict(str((event.get("tool_input") or {}).get("command") or ""))
    except Exception:                                  # a hook that breaks must not stop the session's work
        return 0
    if why:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                 "permissionDecisionReason": "Refused by no_kill_by_pattern.py: " + why + "\n" + HOW}}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
