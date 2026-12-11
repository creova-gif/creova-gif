#!/usr/bin/env python3
"""Regenerate the dynamic lines inside assets/terminal.svg from live repo data.

Run by .github/workflows/readme-sync.yml on a daily cron. Rewrites:
  - #work-list  : most recently pushed public repos (ls ~/work output)
  - #sync-line  : sync date, repo count, and top languages by bytes

Both lines are font-size-fitted so longer repo names can never clip the card.
"""

import json
import re
import subprocess
import sys
import xml.sax.saxutils as saxutils
from datetime import datetime, timezone

OWNER = "creova-gif"
SVG_PATH = "assets/terminal.svg"
MAX_WORK_REPOS = 5
TOP_LANGS = 4
MAX_TEXT_WIDTH = 674  # 720px viewBox - 34px left offset - 12px right padding
CHAR_WIDTH_EM = 0.602  # Menlo advance width per em
FONT_CAP = 12.5
FONT_FLOOR = 9.5


def fit_font_size(text: str) -> float:
    """Largest half-point font size that keeps the line inside the card."""
    size = MAX_TEXT_WIDTH / (max(len(text), 1) * CHAR_WIDTH_EM)
    return round(max(FONT_FLOOR, min(FONT_CAP, size)) * 2) / 2


def gh_json(path: str):
    out = subprocess.run(
        ["gh", "api", path],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    return json.loads(out)


def main() -> int:
    repos = gh_json(f"users/{OWNER}/repos?per_page=100&visibility=public&sort=pushed")
    repos = [r for r in repos if not r.get("fork") and r.get("name") != "creova-gif"]
    repos.sort(key=lambda r: r.get("pushed_at", ""), reverse=True)

    # Aggregate languages across public repos (bytes as proxy for usage)
    lang_bytes: dict[str, int] = {}
    for r in repos:
        try:
            langs = gh_json(f"repos/{OWNER}/{r['name']}/languages")
        except subprocess.CalledProcessError:
            continue
        for lang, size in langs.items():
            lang_bytes[lang] = lang_bytes.get(lang, 0) + size
    top_langs = sorted(lang_bytes, key=lang_bytes.get, reverse=True)[:TOP_LANGS]

    work_names = [r["name"] for r in repos[:MAX_WORK_REPOS]]
    extra = len(repos) - MAX_WORK_REPOS
    esc = saxutils.escape
    suffix = (
        f"# +{extra} public, private client systems"
        if extra > 0
        else "# + private client systems"
    )
    work_plain = "> " + " ".join(n + "/" for n in work_names) + " " + suffix
    work_inner = (
        "&gt; "
        + " ".join(esc(n) + "/" for n in work_names)
        + f' <tspan fill="#5a5a66">{esc(suffix)}</tspan>'
    )

    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    lang_str = ", ".join(l.lower() for l in top_langs) if top_langs else "n/a"
    sync_plain = f"> synced {today} · {len(repos)} public repos · {lang_str} lead the stack"
    sync_inner = f"&gt; synced {today} · {len(repos)} public repos · {esc(lang_str)} lead the stack"
    work_font = fit_font_size(work_plain)
    sync_font = fit_font_size(sync_plain)

    with open(SVG_PATH, encoding="utf-8") as f:
        svg = f.read()

    svg, n1 = re.subn(
        r'(<text id="work-list"[^>]*>).*?(</text>)',
        lambda m: m.group(1) + work_inner + m.group(2),
        svg,
        count=1,
        flags=re.S,
    )
    svg, n2 = re.subn(
        r'(<text id="sync-line"[^>]*>).*?(</text>)',
        lambda m: m.group(1) + sync_inner + m.group(2),
        svg,
        count=1,
        flags=re.S,
    )
    svg, n3 = re.subn(
        r'(<text id="work-list"[^>]*font-size=")[^"]*(")',
        lambda m: f"{m.group(1)}{work_font:g}{m.group(2)}",
        svg,
        count=1,
    )
    svg, n4 = re.subn(
        r'(<text id="sync-line"[^>]*font-size=")[^"]*(")',
        lambda m: f"{m.group(1)}{sync_font:g}{m.group(2)}",
        svg,
        count=1,
    )
    if n1 != 1 or n2 != 1 or n3 != 1 or n4 != 1:
        print("marker elements not found in terminal.svg", file=sys.stderr)
        return 1

    with open(SVG_PATH, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"work-list: {work_names} (+{extra}) @ {work_font:g}px")
    print(f"sync-line: {len(repos)} repos, top langs {top_langs} @ {sync_font:g}px")
    return 0


if __name__ == "__main__":
    sys.exit(main())
