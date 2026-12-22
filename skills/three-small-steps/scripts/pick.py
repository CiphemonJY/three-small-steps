#!/usr/bin/env python3
"""Which three squares come next, from a birthday and what is already done.

    python3 pick.py --dob 1990-05-20 [--done "1.1 3.1 5.1"]

A square is written row.column. Column 1 holds the key steps, and later columns can rely on
earlier ones. The birthday puts the eight rows in an order. The next three are the earliest
unfinished squares, never two from the same row, so nothing is skipped after a break. None is
more than one column past the earliest unfinished one, so whatever a step may rely on is
either done or listed above it.
Nothing to install, no network, nothing saved.
"""
import argparse
import json
import re
import sys
from datetime import date

# Each row's area, as seen through the goal ("it").
AREAS = [
    ("body", "getting your body ready for it, and the energy it takes"),
    ("people", "people who can join in, help or cheer you on"),
    ("craft", "doing it and practicing it"),
    ("voice", "telling people, asking, sharing how it's going"),
    ("results", "milestones, numbers, proof that it's working"),
    ("focus", "making time and room for it, clearing what's in the way"),
    ("learning", "finding out how"),
    ("rest", "recovering, and enjoying it, so you keep going"),
]


def row_order(dob):
    """The eight rows, 1 to 8, in the order this birthday gives them."""
    # The day's place in the 60-day cycle of the Chinese calendar.
    b = ((dob - date(2000, 1, 1)).days + 54) % 60
    stride = 2 * ((b // 8) % 4) + 1  # odd, so all eight rows come up
    return [(b + stride * i) % 8 + 1 for i in range(8)]


def next_three(dob, done=()):
    return next_in_order(row_order(dob), done)


def next_in_order(order, done=()):
    """Up to three (row, column) squares, for rows in this order."""
    done = set(done)
    waiting = []
    for place, row in enumerate(order):
        column = next((c for c in range(1, 9) if (row, c) not in done), None)
        if column:
            waiting.append((column, place, row))
    waiting.sort()
    return [(row, column) for column, _, row in waiting[:3] if column <= waiting[0][0] + 1]


def read_birthday(text):
    try:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
            raise ValueError
        day = date(*map(int, text.split("-")))
    except ValueError:
        raise ValueError("--dob must be a real date written YYYY-MM-DD") from None
    if day.year < 1900 or day > date.today():
        raise ValueError("--dob must be between 1900 and today")
    return day


def read_done(text):
    squares = [s for s in re.split(r"[\s,]+", text) if s]
    for s in squares:
        if not re.fullmatch(r"[1-8]\.[1-8]", s):
            raise ValueError(f'--done takes squares written row.column, like "1.1 3.1", not {s}')
    return [(int(s[0]), int(s[2])) for s in squares]


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise ValueError(message)


def main(argv):
    p = Parser(description="Which three squares come next")
    p.add_argument("--dob", required=True, help="birthday, YYYY-MM-DD")
    p.add_argument("--done", default="", help='finished squares, like "1.1 3.1 5.1"')
    o = p.parse_args(argv)
    order = row_order(read_birthday(o.dob))
    three = next_in_order(order, read_done(o.done))
    return {"order": order, "next": [{"square": f"{r}.{c}", "area": AREAS[r - 1][0], "about": AREAS[r - 1][1]} for r, c in three]}


if __name__ == "__main__":
    try:
        print(json.dumps(main(sys.argv[1:]), indent=2))
    except ValueError as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False), file=sys.stderr)
        sys.exit(1)
