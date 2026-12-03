#!/usr/bin/env python3
"""Build a self-contained Claude Wrapped page from a data file.

  python3 build.py wrapped.json -o my-wrapped.html

Checks the data against the slide types the template knows, then writes one
HTML file with the data inlined. Open it in a browser or publish it as is.
"""
import argparse, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "..", "template", "wrapped.html")
TYPES = {
    "intro": ["title"], "moment": ["title"], "count": ["value", "label"], "ranked": ["items"],
    "teaser": ["title"], "spotlight": ["name"], "toplist": ["items"], "tracklist": ["title", "items"],
    "personality": ["name"], "notes": ["tags"], "tickets": ["items"], "lined": ["items"], "letter": ["title"],
}
START = '<script id="wrapped-data" type="application/json">'


def check(d):
    errs = []
    if not isinstance(d.get("slides"), list) or not d["slides"]:
        errs.append("slides must be a non-empty list")
    for i, s in enumerate(d.get("slides", [])):
        t = s.get("type")
        if t not in TYPES:
            errs.append(f"slide {i + 1}: unknown type {t!r} (use one of {', '.join(TYPES)})")
            continue
        for k in TYPES[t]:
            if s.get(k) in (None, "", []):
                errs.append(f"slide {i + 1} ({t}): missing {k}")
        if t == "count" and not isinstance(s.get("value"), (int, float)):
            errs.append(f"slide {i + 1} (count): value must be a number")
    sm = d.get("summary")
    if sm is not None and not isinstance(sm, dict):
        errs.append("summary must be an object")
    return errs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("data")
    ap.add_argument("-o", "--out", default="claude-wrapped.html")
    a = ap.parse_args()
    with open(a.data, encoding="utf-8") as f:
        data = json.load(f)
    errs = check(data)
    if errs:
        sys.exit("Data problems:\n  " + "\n  ".join(errs))
    with open(TEMPLATE, encoding="utf-8") as f:
        html = f.read()
    i = html.index(START) + len(START)
    j = html.index("</script>", i)
    blob = json.dumps(data, ensure_ascii=False, indent=1).replace("</", "<\\/")
    html = html[:i] + "\n" + blob + "\n" + html[j:]
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Wrote {a.out} ({len(data['slides'])} stories{' + share card' if data.get('summary') else ''})")


if __name__ == "__main__":
    main()
