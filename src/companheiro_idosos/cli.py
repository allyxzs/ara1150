"""CLI of ARA 1150 Elder Companion (Companheiro de Idosos).

  bin/ara1150 demo [--json] [--lang en|pt|es]
  bin/ara1150 plan exemplo/rotina.json [--json]
  bin/ara1150 grafico [file.svg]
  bin/ara1150 serve
  bin/ara1150 --version
"""

import argparse
import json
import sys

from . import __version__
from .core import analyze, chart_svg, demo_routine
from .server import serve

TITLES = {
    "en": "ARA 1150 · Elder Companion — demo day (2026-12-17, fictional)",
    "pt": "ARA 1150 · Companheiro de Idosos — dia de demonstração (2026-12-17, fictício)",
    "es": "ARA 1150 · Compañero de Mayores — día de demostración (2026-12-17, ficticio)",
}
NEXT_LABEL = {"en": "Next up", "pt": "A seguir", "es": "A continuación"}


def show(result, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    print(f"{result['name']} · {result['day']} · awake {result['wake']}–{result['sleep']} "
          f"({result['awake_hours']}h) · {result['items_today']} routine items")
    for it in result["timeline"]:
        mark = "✓" if it["done_by_now"] else "·"
        print(f"  {mark} {it['time']}  [{it['category']:<19}] {it['title']}")
    if result["next"]:
        nxt = result["next"][0]
        print(f"{NEXT_LABEL.get(lang, NEXT_LABEL['en'])}: {nxt['time']} {nxt['title']} "
              f"(in {nxt['in_minutes']} min)")
    if result["suggestions"]:
        print("Suggestions:", ", ".join(result["suggestions"]))
    if result["long_gaps"]:
        for g in result["long_gaps"]:
            print(f"Long gap: {g['from']}–{g['to']} ({g['minutes']} min) after {g['after']}")
    if result["crowded"]:
        for c in result["crowded"]:
            print(f"Crowded: {c['first']} / {c['second']} only {c['gap_minutes']} min apart")
    print(result["disclaimer"])


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "-v", "version"):
        print(f"ara1150 {__version__}")
        return 0
    ap = argparse.ArgumentParser(prog="ara1150", description=TITLES["en"])
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "plan", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--day", default="mon")
    ap.add_argument("--now", default="09:00")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "demo":
            result = analyze(demo_routine(), day=a.day, now=a.now)
            print(json.dumps(result, indent=2, ensure_ascii=False) if a.json else "", end="")
            if not a.json:
                show(result, a.lang)
            return 0
        if a.cmd == "plan":
            if not a.arg:
                print("usage: ara1150 plan exemplo/rotina.json", file=sys.stderr)
                return 2
            with open(a.arg, encoding="utf-8") as fh:
                data = json.load(fh)
            result = analyze(data.get("routine", data), day=a.day, now=a.now)
            if a.json:
                print(json.dumps(result, indent=2, ensure_ascii=False))
            else:
                show(result, a.lang)
            return 0
        if a.cmd == "grafico":
            out = a.arg or "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as fh:
                fh.write(chart_svg())
            print("wrote", out)
            return 0
        if a.cmd == "serve":
            serve()
            return 0
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 2
