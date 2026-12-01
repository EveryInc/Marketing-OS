#!/usr/bin/env python3
"""Check a plan page before it is published. See references/plan-build.md.

Usage:
  python3 check_plan_page.py PAGE.html [--brief BRIEF.txt] [--terms TERMS.txt] [--year 2026]

PAGE.html   The page as published. If it keeps its content as JSON in
            <script type="application/json" id="state"> with "body", "ev" (calendar:
            {"YYYY-MM-DD": [[class, label], ...]}) and "off" (no-email days), that is read too.
BRIEF.txt   One brief item per line: "item | word one, word two". The item passes when
            every listed word appears on the page. Lines starting with # are ignored.
TERMS.txt   Internal names the reader would not know (tools, channels, codenames),
            one per line. Each one found in body text is an error.

Exit code 1 when any error is found. Warnings do not fail the check.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
import sys
from pathlib import Path

# Words ad blockers hide when they appear in a class or id. A hidden element is a missing
# part of the plan to anyone running a blocker.
BLOCKED_CLASS = re.compile(
    r"""(?:class(?:Name)?|id|classList\.(?:add|toggle))\s*[=(]?\s*["'`][^"'`]*?(?<![\w-])"""
    r"""(?:[\w]+[-_])?(?:ad|ads|advert\w*|sponsor\w*|banner|promo\w*)(?:[-_][\w-]*)?(?![\w-])[^"'`]*["'`]""")
RESEARCH_NOTES = re.compile(r"\b(I did not|I didn't|I could not|I couldn't|I found|I checked|I was unable)\b")
PLACEHOLDERS = re.compile(r"\[[^\]]*(?:number|fill|tbd|todo|add)[^\]]*\]|lorem ipsum", re.I)
OPEN_ITEMS = re.compile(r"\b(TBD|TK|TODO)\b")
DATE = re.compile(r"\b(Mon|Tue|Wed|Thu|Fri|Sat|Sun), (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) (\d{1,2})\b")
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def text_of(markup: str) -> str:
    markup = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", markup, flags=re.S)
    markup = re.sub(r'<a [^>]*class="src"[^>]*>.*?</a>', " ", markup, flags=re.S)
    markup = re.sub(r"</(p|div|li|td|th|h\d|tr|section)>", "\n", markup)
    markup = re.sub(r"<[^>]+>", " ", markup)
    return html.unescape(markup)


def load(page: Path) -> tuple[str, dict]:
    raw = page.read_text()
    match = re.search(r'<script type="application/json" id="state">(.*?)</script>', raw, re.S)
    state = json.loads(match.group(1)) if match else {}
    markup = state.get("body", "") or raw
    return markup, state


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page", type=Path)
    ap.add_argument("--brief", type=Path)
    ap.add_argument("--terms", type=Path)
    ap.add_argument("--year", type=int, default=dt.date.today().year,
                    help="year of the plan's first month; later months that wrap to January use the next year")
    ap.add_argument("--start-month", type=int, default=1,
                    help="first month of the plan when the page has no calendar data")
    a = ap.parse_args()

    markup, state = load(a.page)
    raw = a.page.read_text()
    body = text_of(markup)
    errors: list[str] = []
    warnings: list[str] = []

    # 1. Elements ad blockers hide.
    for m in sorted(set(BLOCKED_CLASS.findall(raw + markup))):
        errors.append(f"ad blockers hide this class or id, so readers lose it: {m}")
    for d, items in state.get("ev", {}).items():
        for cls, label in items:
            if BLOCKED_CLASS.search(f'class="{cls}"'):
                errors.append(f"calendar {d}: class '{cls}' is hidden by ad blockers ({label})")
                break

    # 2. Research notes, placeholders and internal names in body text.
    for m in sorted(set(RESEARCH_NOTES.findall(body))):
        errors.append(f"research note on the page ('{m}'); move it to the research record")
    for m in sorted({m.group(0) for m in PLACEHOLDERS.finditer(body)}):
        errors.append(f"placeholder on the page: {m}")
    for m in sorted({m.group(0) for m in OPEN_ITEMS.finditer(body)}):
        warnings.append(f"open item on the page ('{m}'); make sure it is a decision with an owner and a date")
    if a.terms:
        # Source notes under a block may name where a number came from; body text may not.
        prose = text_of(re.sub(r'<p class="note"[^>]*>.*?</p>', " ", markup, flags=re.S))
        for term in [t.strip() for t in a.terms.read_text().splitlines() if t.strip() and not t.startswith("#")]:
            if re.search(r"(?<!\w)" + re.escape(term) + r"(?!\w)", prose):
                errors.append(f"internal name in body text: {term}")

    # 3. Weekdays that do not match their date. The plan starts in --year; months before
    # the plan's first month (taken from the calendar when there is one) fall in the next year.
    ev_months = sorted(dt.date.fromisoformat(d) for d in state.get("ev", {}))
    first_month = ev_months[0].month if ev_months else a.start_month
    for day, mon, num in DATE.findall(body + " " + " ".join(t for v in state.get("ev", {}).values() for _, t in v)):
        mi = MONTHS.index(mon) + 1
        year = a.year + (1 if mi < first_month else 0)
        try:
            real = DAYS[dt.date(year, mi, int(num)).weekday()]
        except ValueError:
            errors.append(f"no such date: {day}, {mon} {num}")
            continue
        if real != day:
            errors.append(f"wrong weekday: '{day}, {mon} {num}' is a {real} in {year}")

    # 4. Calendar against itself and the page.
    off = set(state.get("off", []))
    for d, items in state.get("ev", {}).items():
        for _, label in items:
            if d in off and re.search(r"\bemail\b", label, re.I):
                errors.append(f"calendar {d}: an email on a no-email day ({label})")
    seen: dict[str, str] = {}
    for d, items in sorted(state.get("ev", {}).items()):
        for _, label in items:
            key = re.sub(r"\W+", " ", label.lower()).strip()
            if key in seen and seen[key] != d and not re.search(r"again|follow|reminder|message 2", key):
                warnings.append(f"same calendar label on two dates ({seen[key]} and {d}): {label}")
            seen.setdefault(key, d)
    if state.get("ev"):
        cal_days = {dt.date.fromisoformat(d) for d in state["ev"]}
        for day, mon, num in set(DATE.findall(body)):
            mi = MONTHS.index(mon) + 1
            for y in (a.year, a.year + 1):
                try:
                    if dt.date(y, mi, int(num)) in cal_days:
                        break
                except ValueError:
                    pass
            else:
                warnings.append(f"date on the page with nothing on the calendar: {day}, {mon} {num}")

    # 5. Long sentences.
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", body)) if len(s.split()) > 3]
    long = [s for s in sentences if len(s.split()) > 25]
    if sentences:
        avg = sum(len(s.split()) for s in sentences) / len(sentences)
        if avg > 15:
            warnings.append(f"sentences average {avg:.1f} words; aim for under 15")
    for s in long[:10]:
        warnings.append(f"long sentence ({len(s.split())} words): {s[:90]}...")

    # 6. Brief coverage.
    if a.brief:
        low = body.lower()
        for line in a.brief.read_text().splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            item, _, words = line.partition("|")
            missing = [w.strip() for w in words.split(",") if w.strip() and w.strip().lower() not in low]
            if missing:
                errors.append(f"brief item not on the page: {item.strip()} (missing: {', '.join(missing)})")

    for w in warnings:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(f"\n{len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
