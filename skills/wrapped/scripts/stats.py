#!/usr/bin/env python3
"""Compute real year-in-review numbers for Claude Wrapped.

Sources (use any you have):
  --export PATH       claude.ai data export: the conversations.json file, or the
                      folder or .zip that contains it
  --claude-code PATH  Claude Code session logs, usually ~/.claude/projects

Prints one JSON object to stdout. Every number in it is counted, never guessed.

  python3 stats.py --export ~/Downloads/data-export.zip --year 2026
  python3 stats.py --claude-code ~/.claude/projects --year 2026
"""
import argparse, collections, datetime as dt, json, os, re, sys, zipfile

STOP = set("""a an and are as at be but by can do for from how i in is it its me my of on or
so that the this to was what when why with you your new chat help about using use vs""".split())


def parse_ts(v):
    if not v:
        return None
    try:
        return dt.datetime.fromisoformat(str(v).replace("Z", "+00:00"))
    except ValueError:
        return None


def load_export(path):
    if os.path.isdir(path):
        path = os.path.join(path, "conversations.json")
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            name = next((n for n in z.namelist() if n.endswith("conversations.json")), None)
            if not name:
                sys.exit("No conversations.json inside the zip")
            return json.loads(z.read(name))
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def export_events(convos, year):
    """Yield (timestamp, title, conversation_id, sender) for every message in the year."""
    for c in convos:
        title = c.get("name") or c.get("title") or "Untitled"
        cid = c.get("uuid") or c.get("id")
        msgs = c.get("chat_messages") or c.get("messages") or []
        if not msgs:
            t = parse_ts(c.get("created_at"))
            if t and t.year == year:
                yield t, title, cid, "human"
        for m in msgs:
            t = parse_ts(m.get("created_at") or c.get("created_at"))
            if t and t.year == year:
                yield t, title, cid, m.get("sender") or m.get("role") or "human"


def code_events(root, year):
    """Yield (timestamp, project, session_id, kind, tool_name) from Claude Code JSONL logs."""
    root = os.path.expanduser(root)
    for dirpath, _, files in os.walk(root):
        for fn in files:
            if not fn.endswith(".jsonl"):
                continue
            with open(os.path.join(dirpath, fn), encoding="utf-8", errors="ignore") as f:
                for line in f:
                    try:
                        e = json.loads(line)
                    except ValueError:
                        continue
                    t = parse_ts(e.get("timestamp"))
                    if not t or t.year != year:
                        continue
                    proj = os.path.basename((e.get("cwd") or dirpath).rstrip("/")) or "unknown"
                    sid = e.get("sessionId") or fn
                    kind = e.get("type")
                    tools = []
                    msg = e.get("message") or {}
                    if kind == "assistant" and isinstance(msg.get("content"), list):
                        tools = [x.get("name") for x in msg["content"] if isinstance(x, dict) and x.get("type") == "tool_use"]
                    if kind == "user" and isinstance(msg.get("content"), list) and all(
                        isinstance(x, dict) and x.get("type") == "tool_result" for x in msg["content"]
                    ):
                        kind = "tool_result"
                    yield t, proj, sid, kind, tools


def streak(days):
    best = run = 0
    prev = None
    for d in sorted(days):
        run = run + 1 if prev and (d - prev).days == 1 else 1
        best = max(best, run)
        prev = d
    return best


def time_shape(stamps):
    stamps = [s.astimezone() for s in stamps]
    days = {s.date() for s in stamps}
    months = collections.Counter(s.strftime("%B") for s in stamps)
    wd = collections.Counter(s.strftime("%A") for s in stamps)
    hrs = collections.Counter(s.hour for s in stamps)
    hour = hrs.most_common(1)[0][0] if hrs else None
    return {
        "active_days": len(days),
        "longest_streak_days": streak(days),
        "busiest_month": months.most_common(1)[0][0] if months else None,
        "busiest_weekday": wd.most_common(1)[0][0] if wd else None,
        "busiest_hour": f"{(hour % 12) or 12}{'am' if hour < 12 else 'pm'}" if hour is not None else None,
        "late_night_share": round(sum(v for h, v in hrs.items() if h < 5) / max(1, len(stamps)), 3),
        "by_month": {m: months.get(m, 0) for m in [dt.date(2000, i, 1).strftime("%B") for i in range(1, 13)]},
        "first_active": min(stamps).date().isoformat() if stamps else None,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--export")
    ap.add_argument("--claude-code")
    ap.add_argument("--year", type=int, default=dt.date.today().year)
    a = ap.parse_args()
    if not a.export and not a.claude_code:
        ap.error("give --export and/or --claude-code")
    out = {"year": a.year}

    if a.export:
        ev = list(export_events(load_export(a.export), a.year))
        human = [e for e in ev if e[3] in ("human", "user")]
        convs = {}
        for t, title, cid, _ in ev:
            if cid not in convs or t < convs[cid][0]:
                convs[cid] = (t, title)
        msgs_per = collections.Counter(cid for _, _, cid, s in ev if s in ("human", "user"))
        words = collections.Counter(
            w for _, title in convs.values() for w in re.findall(r"[a-z][a-z0-9+#.]{2,}", title.lower()) if w not in STOP
        )
        first = min(convs.values()) if convs else None
        longest = msgs_per.most_common(1)
        out["claude_ai"] = {
            "conversations": len(convs),
            "messages_sent": len(human),
            **time_shape([e[0] for e in human] or [e[0] for e in ev]),
            "first_conversation": {"date": first[0].date().isoformat(), "title": first[1]} if first else None,
            "longest_conversation": {"title": next((v[1] for k, v in convs.items() if k == longest[0][0]), None), "messages_sent": longest[0][1]} if longest else None,
            "top_title_words": words.most_common(25),
            "titles": sorted(((v[0].date().isoformat(), v[1]) for v in convs.values()))[:2000],
        }

    if a.claude_code:
        ev = list(code_events(a.claude_code, a.year))
        prompts = [e for e in ev if e[3] == "user"]
        sessions = {e[2] for e in ev}
        proj_sessions = collections.defaultdict(set)
        for t, p, sid, *_ in ev:
            proj_sessions[p].add(sid)
        tools = collections.Counter(n for *_, ts in ev for n in ts if n)
        out["claude_code"] = {
            "sessions": len(sessions),
            "prompts_sent": len(prompts),
            "tool_calls": sum(tools.values()),
            "top_tools": tools.most_common(8),
            "top_projects": sorted(((p, len(s)) for p, s in proj_sessions.items()), key=lambda x: -x[1])[:10],
            **time_shape([e[0] for e in prompts] or [e[0] for e in ev]),
        }

    json.dump(out, sys.stdout, indent=2, default=str)
    print()


if __name__ == "__main__":
    main()
