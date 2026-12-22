#!/usr/bin/env python3
"""Which three areas are up today, from a birthday and a date.

    python3 today.py --dob 1990-05-20 [--tz America/Chicago] [--date 2027-01-04]

Same birthday and same day, same three. Nothing to install, no network, nothing saved.
"""
import argparse
import json
import re
import sys
from datetime import date, datetime

AREAS = [
    ("body", "energy, movement, food"),
    ("people", "friends, family, allies"),
    ("craft", "making the thing itself"),
    ("voice", "sharing, asking, selling"),
    ("results", "numbers, money, finished work"),
    ("focus", "rules, time, saying no"),
    ("learning", "study, feedback, mentors"),
    ("rest", "sleep, play, quiet"),
]

# The main stem inside each of the twelve branches.
MAIN_STEM = [9, 5, 0, 1, 4, 2, 3, 5, 6, 7, 4, 8]
# The area for each of the ten ways a stem can relate to the birth day's stem.
RELATION_AREA = [1, 2, 3, 4, 5, 5, 6, 6, 8, 7]
# The area for each of the 78 tarot cards: 22 majors, then wands, cups, swords, pentacles.
CARD_AREA = [int(c) for c in "3381672517558616387445" "36422465157345" "22288866824422" "65882737117347" "56354253157316"]


def pick(dob, day):
    """Three different areas, numbered 1 to 8."""
    start = date(2000, 1, 1)
    birth = ((dob - start).days + 54) % 60
    n = (day - start).days
    me = birth % 10

    def area(stem):
        return RELATION_AREA[2 * ((stem // 2 - me // 2) % 5) + (stem - me) % 2]

    taken = []
    for a in (area((n + 4) % 10), area(MAIN_STEM[(n + 6) % 12]), CARD_AREA[(7 * birth + 29 * n) % 78]):
        while a in taken:
            a = a % 8 + 1
        taken.append(a)
    return taken


def read_date(text, label):
    try:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
            raise ValueError
        day = date(*map(int, text.split("-")))
    except ValueError:
        raise ValueError(f"{label} must be a real date written YYYY-MM-DD") from None
    if not 1900 <= day.year <= 2100:
        raise ValueError(f"{label} must be between 1900 and 2100")
    return day


def today(tz):
    if not tz:
        return date.today()
    try:
        from zoneinfo import ZoneInfo
        return datetime.now(ZoneInfo(tz)).date()
    except Exception:
        raise ValueError(f"Could not use the time zone {tz}. Write it like America/Chicago, or give today's date there with --date YYYY-MM-DD") from None


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise ValueError(message)


def main(argv):
    p = Parser(description="Which three areas are up today")
    p.add_argument("--dob", required=True, help="birthday, YYYY-MM-DD")
    p.add_argument("--tz", help="where they are now, like America/Chicago (default: this computer's)")
    p.add_argument("--date", help="the day to read, YYYY-MM-DD (default: today)")
    o = p.parse_args(argv)
    dob = read_date(o.dob, "--dob")
    day = read_date(o.date, "--date") if o.date else today(o.tz)
    if dob > day:
        raise ValueError("--dob is after the day being read")
    return {"date": day.isoformat(), "areas": [{"row": a, "area": AREAS[a - 1][0], "about": AREAS[a - 1][1]} for a in pick(dob, day)]}


if __name__ == "__main__":
    try:
        print(json.dumps(main(sys.argv[1:]), indent=2))
    except ValueError as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False), file=sys.stderr)
        sys.exit(1)
