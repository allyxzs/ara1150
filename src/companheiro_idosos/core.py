"""Core of ARA 1150 Elder Companion (Companheiro de Idosos).

Organizes a senior's daily routine — wake-up, meals, hygiene, gentle
activity, social time, rest and GENERIC reminders — into a friendly
timeline with coverage checks, long-gap and crowding alerts, and the
next reminders from a reference time.

HONEST LIMITS: this is a routine organizer, not care. It never sets
medication doses, schedules or prescriptions (dosage fields are
rejected outright), does not monitor health, detect falls or call
anyone, and never replaces family, caregivers or health professionals.
Medication reminders here are generic ("time for the medication your
doctor prescribed") — what, how much and when to take is decided only
by the prescribing professional.
"""

import re

CATEGORIES = ("wake", "meal", "hygiene", "activity", "social", "rest",
              "appointment", "medication_reminder", "other")
DAYS = ("mon", "tue", "wed", "thu", "fri", "sat", "sun")
FORBIDDEN_KEYS = {"dose", "dosage", "dosagem", "prescription", "prescricao",
                  "mg", "ml", "quantity", "quantidade"}
DISCLAIMER = (
    "Routine organizer only: no medication doses or prescriptions, no "
    "health monitoring, no emergency detection. It does not replace "
    "family, caregivers or health professionals."
)
_TIME_RE = re.compile(r"^([01]\d|2[0-3]):([0-5]\d)$")


def parse_time(value, field="time"):
    if not isinstance(value, str) or not _TIME_RE.match(value):
        raise ValueError(f"{field} must be HH:MM (24h), got {value!r}")
    h, m = value.split(":")
    return int(h) * 60 + int(m)


def fmt(minutes):
    return f"{minutes // 60:02d}:{minutes % 60:02d}"


def validate_routine(data):
    """Validate {name?, wake, sleep, items:[{time,title,category,days?}]}."""
    if not isinstance(data, dict):
        raise ValueError("routine must be a JSON object")
    items = data.get("items")
    if not isinstance(items, list) or not items:
        raise ValueError("items must be a non-empty list")
    if len(items) > 60:
        raise ValueError("items: at most 60 routine entries")
    wake = parse_time(data.get("wake", "07:00"), "wake")
    sleep = parse_time(data.get("sleep", "22:00"), "sleep")
    if sleep <= wake:
        raise ValueError("sleep must be after wake on the same day")
    clean = []
    for i, item in enumerate(items):
        if not isinstance(item, dict):
            raise ValueError(f"items[{i}] must be an object")
        bad = FORBIDDEN_KEYS & {str(k).lower() for k in item}
        if bad:
            raise ValueError(
                f"items[{i}] contains {sorted(bad)}: this agent only keeps "
                "generic reminders — doses/prescriptions belong to the "
                "prescribing professional, never to this tool")
        title = item.get("title")
        if not isinstance(title, str) or not title.strip():
            raise ValueError(f"items[{i}].title must be a non-empty string")
        category = item.get("category", "other")
        if category not in CATEGORIES:
            raise ValueError(f"items[{i}].category must be one of {CATEGORIES}")
        days = item.get("days", list(DAYS))
        if (not isinstance(days, list) or not days
                or any(d not in DAYS for d in days)):
            raise ValueError(f"items[{i}].days must be a non-empty subset of {DAYS}")
        clean.append({
            "time": fmt(parse_time(item.get("time"), f"items[{i}].time")),
            "minutes": parse_time(item.get("time")),
            "title": title.strip()[:80],
            "category": category,
            "days": sorted(set(days), key=DAYS.index),
            "note": str(item.get("note", ""))[:120],
        })
    clean.sort(key=lambda x: (x["minutes"], x["title"]))
    name = data.get("name")
    return {
        "name": name.strip()[:60] if isinstance(name, str) and name.strip() else "Friend",
        "wake": fmt(wake), "sleep": fmt(sleep),
        "wake_minutes": wake, "sleep_minutes": sleep,
        "items": clean,
    }


def analyze(data, day="mon", now="09:00"):
    """Timeline for one weekday + coverage, gaps, crowding, next items."""
    if day not in DAYS:
        raise ValueError(f"day must be one of {DAYS}")
    r = validate_routine(data)
    now_min = parse_time(now, "now")
    today = [it for it in r["items"] if day in it["days"]]
    if not today:
        raise ValueError(f"no routine items scheduled for {day}")

    coverage = {c: sum(1 for it in today if it["category"] == c) for c in CATEGORIES}
    suggestions = []
    if coverage["meal"] < 3:
        suggestions.append("fewer_than_3_meals")
    if coverage["social"] == 0:
        suggestions.append("no_social_time")
    if coverage["activity"] == 0:
        suggestions.append("no_gentle_activity")
    if coverage["rest"] == 0:
        suggestions.append("no_rest_block")
    if coverage["hygiene"] == 0:
        suggestions.append("no_hygiene_block")

    gaps = []
    points = [r["wake_minutes"]] + [it["minutes"] for it in today] + [r["sleep_minutes"]]
    labels = ["wake"] + [it["title"] for it in today] + ["sleep"]
    for (a, b, la, lb) in zip(points, points[1:], labels, labels[1:]):
        if b - a >= 240:  # 4h+ with nothing planned while awake
            gaps.append({"from": fmt(a), "to": fmt(b), "minutes": b - a,
                         "after": la, "before": lb})
    crowded = []
    for a, b in zip(today, today[1:]):
        if 0 <= b["minutes"] - a["minutes"] < 15:
            crowded.append({"first": a["title"], "second": b["title"],
                            "time": a["time"], "gap_minutes": b["minutes"] - a["minutes"]})
    outside = [it["title"] for it in today
               if it["minutes"] < r["wake_minutes"] or it["minutes"] > r["sleep_minutes"]]

    upcoming = [it for it in today if it["minutes"] >= now_min]
    next_items = [{"time": it["time"], "title": it["title"],
                   "category": it["category"], "in_minutes": it["minutes"] - now_min}
                  for it in upcoming[:3]]

    return {
        "name": r["name"], "day": day, "now": fmt(now_min),
        "wake": r["wake"], "sleep": r["sleep"],
        "awake_hours": round((r["sleep_minutes"] - r["wake_minutes"]) / 60, 1),
        "items_today": len(today),
        "timeline": [{"time": it["time"], "title": it["title"],
                      "category": it["category"], "note": it["note"],
                      "done_by_now": it["minutes"] < now_min} for it in today],
        "coverage": coverage,
        "suggestions": suggestions,
        "long_gaps": gaps,
        "crowded": crowded,
        "outside_awake_hours": outside,
        "next": next_items,
        "disclaimer": DISCLAIMER,
    }


def demo_routine():
    """Deterministic fictional routine (reference 2026-12-17, Monday)."""
    return {
        "name": "Dona Lúcia (fictional)",
        "wake": "07:00", "sleep": "22:00",
        "items": [
            {"time": "07:00", "title": "Wake up, open the curtains", "category": "wake"},
            {"time": "07:30", "title": "Breakfast and morning medication reminder (as prescribed)", "category": "meal"},
            {"time": "08:15", "title": "Morning hygiene and get dressed", "category": "hygiene"},
            {"time": "09:30", "title": "Gentle walk in the garden, as tolerated", "category": "activity"},
            {"time": "11:00", "title": "Call a family member or friend", "category": "social"},
            {"time": "12:30", "title": "Lunch", "category": "meal"},
            {"time": "14:00", "title": "Rest / nap", "category": "rest"},
            {"time": "16:00", "title": "Afternoon tea and a glass of water", "category": "meal"},
            {"time": "17:30", "title": "Light stretching or chair exercises, as tolerated", "category": "activity"},
            {"time": "19:00", "title": "Dinner and evening medication reminder (as prescribed)", "category": "meal"},
            {"time": "20:30", "title": "Favorite TV program / music", "category": "social"},
            {"time": "21:30", "title": "Evening hygiene, prepare for bed", "category": "hygiene"},
        ],
    }


_CATEGORY_COLORS = {
    "wake": "#f5b04c", "meal": "#e8833a", "hygiene": "#7fb069",
    "activity": "#a3c585", "social": "#f2cc8f", "rest": "#5b8e7d",
    "appointment": "#bc6c25", "medication_reminder": "#dda15e", "other": "#c9c9c9",
}


def chart_svg(data=None):
    """Deterministic SVG: demo timeline as warm blocks across the day."""
    result = analyze(data or demo_routine(), day="mon", now="09:00")
    width, height = 920, 360
    x0, x1 = 70, width - 40
    wake = parse_time(result["wake"]); sleep = parse_time(result["sleep"])
    span = max(1, sleep - wake)
    blocks = []
    for i, it in enumerate(result["timeline"]):
        minutes = parse_time(it["time"])
        x = x0 + (minutes - wake) / span * (x1 - x0)
        y = 120 + (i % 2) * 78
        color = _CATEGORY_COLORS[it["category"]]
        title = (it["title"][:34] + "…") if len(it["title"]) > 35 else it["title"]
        title = title.replace("&", "&amp;").replace("<", "&lt;")
        blocks.append(
            f'<line x1="{x:.1f}" y1="96" x2="{x:.1f}" y2="{y}" stroke="{color}" stroke-width="2"/>'
            f'<circle cx="{x:.1f}" cy="96" r="7" fill="{color}"/>'
            f'<rect x="{x - 62:.1f}" y="{y}" width="124" height="58" rx="12" fill="#1d2b1f" stroke="{color}"/>'
            f'<text x="{x:.1f}" y="{y + 22}" text-anchor="middle" font-size="14" font-weight="700" fill="#f5b04c">{it["time"]}</text>'
            f'<text x="{x:.1f}" y="{y + 42}" text-anchor="middle" font-size="10.5" fill="#e9f2e4">{title}</text>')
    hours = []
    for h in range(wake // 60, sleep // 60 + 1, 3):
        x = x0 + (h * 60 - wake) / span * (x1 - x0)
        hours.append(f'<text x="{x:.1f}" y="82" text-anchor="middle" font-size="12" fill="#b7c9ae">{h:02d}:00</text>')
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="ARA 1150 demo routine timeline">\n'
        f'<rect width="{width}" height="{height}" fill="#14231a"/>\n'
        f'<text x="70" y="44" font-family="sans-serif" font-size="24" font-weight="700" fill="#fdf6e9">'
        f'ARA 1150 · Elder Companion — a cozy day (demo)</text>\n'
        f'<line x1="{x0}" y1="96" x2="{x1}" y2="96" stroke="#f5b04c" stroke-width="3" stroke-linecap="round"/>\n'
        f'<g font-family="sans-serif">{"".join(hours)}{"".join(blocks)}</g>\n'
        f'<text x="70" y="{height - 16}" font-family="sans-serif" font-size="12" fill="#8fae94">'
        f'Fictional demo routine · generic reminders only, no doses · 2026-12-17</text>\n</svg>\n')
