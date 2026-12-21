#!/usr/bin/env python3
"""Check a plan page before it is published. See references/plan-build.md.

Usage:
  python3 check_plan_page.py PAGE [--start 2026-12-01] [--brief BRIEF.txt] [--terms TERMS.txt]

PAGE        The page as published (HTML, Markdown or plain text). If it keeps its content as JSON in
            <script type="application/json" id="state"> with "body", "ev" (calendar:
            {"YYYY-MM-DD": [[class, label], ...]}) and "off" (no-email days), that is read too.
--start     The plan's first day. Each month and day gets the year that puts it on or
            after this date, within twelve months. Defaults to today.
BRIEF.txt   One brief item per line: "item | phrase one, phrase two | section-id". The item
            passes when every phrase appears as whole words, inside the element with that
            id when one is given. Lines starting with # are ignored.
TERMS.txt   Internal names the reader would not know (tools, channels, people), one per
            line. Defaults to the file in MARKETING_OS_PRIVATE_TERMS. Each one found in
            body text is an error. Keep the list private; never commit it.

Exit code 1 when any error is found. Warnings do not fail the check.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import re
import sys
from pathlib import Path

# Words ad blockers hide when they appear in a class or id. A hidden element is a missing
# part of the plan to anyone running a blocker.
BLOCKED_CLASS = re.compile(
    r"""(?<![\w-])(?:class(?:Name)?|id|classList\.(?:add|toggle))\s*(?:=|\()\s*["'`][^"'`<>]*?(?<![\w-])"""
    r"""(?:[\w]+[-_])?(?:ad|ads|advert\w*|sponsor\w*|banner|promo\w*)(?:[-_][\w-]*)?(?![\w-])[^"'`<>]*["'`]""")
RESEARCH_NOTES = re.compile(r"\b(What I did not check|I did not check|I didn't check|I could not (?:read|open|confirm|check)|I was unable to)\b")
FIRST_PERSON = re.compile(r"\b(I found|I checked|I could not|I couldn't|I did not|I didn't)\b")
PLACEHOLDERS = re.compile(r"\[[^\]]*(?:number|fill|tbd|todo|add)[^\]]*\]|lorem ipsum", re.I)
OPEN_ITEMS = re.compile(r"\b(TBD|TK|TODO)\b")
DATE = re.compile(r"\b(Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*\.?,? (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.? (\d{1,2})\b")
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


# Flag only specific constructions. Tables, prices and labelled quantities
# need different treatment. A clean pass still needs a reader.
COUNT = r"(?:\d{1,3}(?:,\d{3})+|\d+)"
BARE_NET = re.compile(
    rf"\b(?:add(?:ed|ing|s)?|gain(?:ed|ing|s)?|los(?:e|ing|t))\s+(?:about\s+)?{COUNT}\s+net"
    r"(?=\s*(?:[.!?,;:]|$)|\s+(?:by|in|this|last|next|over|for|during)\b)", re.I)
VAGUE_TOTAL = re.compile(
    rf"\b(?:bring|brings|brought|take|takes|took|push|pushes|pushed)\s+(?:that|it|us)\s+to\s+"
    rf"(?:about\s+)?{COUNT}(?=\s*(?:[!?;:]|[.,](?!\d)|$))", re.I)
STAGE_AS_CAUSE = re.compile(
    r"\b(?:(?:break(?:through)?|growth|success|turnaround) (?:came|happened|started)|"
    r"(?:sales|growth|subscriptions?|orders?) (?:took off|accelerated|surged)) "
    r"(?:at|during|on) (?:the )?(?:sign[ -]?up|checkout|onboarding|registration)"
    r"(?=\s*(?:[.!?]|$))", re.I)
PROCESS_COPY = re.compile(
    r"\b(?:wording needs reconciliation|reconcile (?:this|the) wording|"
    r"insert (?:the )?(?:latest|updated) (?:numbers|figures) here)\b", re.I)


def review_language(body: str) -> list[str]:
    prose = re.sub(r"[*_]", "", body)
    prose = re.sub(r"[ \t]+", " ", prose)
    findings = []
    for pattern, advice in (
        (BARE_NET, "name what changed, over which period, and what was deducted"),
        (VAGUE_TOTAL, "name the metric and distinguish the ending total from the change"),
        (STAGE_AS_CAUSE, "a stage only tells us when. Name the action and result the evidence supports"),
        (PROCESS_COPY, "move the editing instruction to working notes and state the consequence"),
    ):
        for phrase in sorted({m.group() for m in pattern.finditer(prose)}):
            findings.append(f"review '{phrase}': {advice}")
    return findings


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
    ap.add_argument("--start", type=dt.date.fromisoformat, default=None,
                    help="the plan's first day, YYYY-MM-DD (default: today)")
    ap.add_argument("--year", type=int, default=None, help="deprecated: same as --start YEAR-01-01")
    a = ap.parse_args()
    if a.start is None:
        a.start = dt.date(a.year, 1, 1) if a.year else dt.date.today()
    if a.terms is None and os.environ.get("MARKETING_OS_PRIVATE_TERMS"):
        a.terms = Path(os.environ["MARKETING_OS_PRIVATE_TERMS"])

    markup, state = load(a.page)
    raw = a.page.read_text()
    body = text_of(markup)
    errors: list[str] = []
    warnings = review_language(body)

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
    for m in sorted(set(FIRST_PERSON.findall(body)) - set(RESEARCH_NOTES.findall(body))):
        warnings.append(f"first-person line on the page ('{m}'); check it is not a working note")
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

    # 3. Weekdays that do not match their date. Each date takes the year that puts it on or
    # after --start, within twelve months.
    def resolve(mi: int, day_num: int) -> dt.date:
        for y in (a.start.year, a.start.year + 1):
            d = dt.date(y, mi, day_num)
            if a.start <= d < a.start.replace(year=a.start.year + 1):
                return d
        return dt.date(a.start.year, mi, day_num)

    for day, mon, num in DATE.findall(body + " " + " ".join(t for v in state.get("ev", {}).values() for _, t in v)):
        mi = MONTHS.index(mon) + 1
        try:
            d = resolve(mi, int(num))
        except ValueError:
            errors.append(f"no such date: {day}, {mon} {num}")
            continue
        real = DAYS[d.weekday()]
        if real != day[:3]:
            errors.append(f"wrong weekday: '{day}, {mon} {num}' is a {real} ({d.isoformat()})")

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
            try:
                if resolve(MONTHS.index(mon) + 1, int(num)) not in cal_days:
                    warnings.append(f"date on the page with nothing on the calendar: {day}, {mon} {num}")
            except ValueError:
                pass

    # 5. Long sentences.
    # Markdown headings, table rows and rules end a line without a full stop. Treat each as a
    # break so a table or heading is not read as one long sentence. Other line breaks stay
    # joined, so a sentence wrapped across source lines is still counted whole.
    structural = re.compile(r"\s*(#{1,6}\s|\||[-*_]{3,}\s*$)")
    chunks, current = [], []
    for ln in body.splitlines():
        if structural.match(ln):
            chunks.append(" ".join(current))
            current = []
        else:
            current.append(re.sub(r"^\s*(?:[-*+]|\d+\.)\s+", "", ln))
    chunks.append(" ".join(current))
    sentences = [s.strip() for chunk in chunks
                 for s in re.split(r"(?<=[.!?])[*_\"')\]]*\s+", re.sub(r"\s+", " ", chunk))
                 if len(s.split()) > 3]
    long = [s for s in sentences if len(s.split()) > 25]
    for s in long[:10]:
        warnings.append(f"long sentence ({len(s.split())} words): {s[:90]}...")

    # 6. Brief coverage: whole-word phrases, inside the named section when one is given.
    if a.brief:
        for line in a.brief.read_text().splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            parts = [x.strip() for x in line.split("|")]
            item, phrases = parts[0], parts[1] if len(parts) > 1 else ""
            section = parts[2] if len(parts) > 2 else ""
            scope = body
            if section:
                sec = re.search(r'<(\w+)[^>]*\bid="%s"[^>]*>.*?</\1>' % re.escape(section), markup, re.S)
                if not sec:
                    errors.append(f"brief item has no section '{section}': {item}")
                    continue
                scope = text_of(sec.group(0))
            missing = [w.strip() for w in phrases.split(",") if w.strip()
                       and not re.search(r"(?<!\w)" + re.escape(w.strip()) + r"(?!\w)", scope, re.I)]
            if missing:
                errors.append(f"brief item not on the page: {item} (missing: {', '.join(missing)})")

    for w in warnings:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(f"\n{len(errors)} errors, {len(warnings)} warnings")
    print("Check meaning, evidence and approved scope separately with a reader.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
