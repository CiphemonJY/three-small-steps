#!/usr/bin/env python3
"""Draws a goal card: one goal, 64 small steps, as a picture to save and share.

    python3 card.py card.json goal-card.png [--shape story]

card.json: {"goal": "...", "steps": [8 rows of 8 short steps], "today": [up to 3 of those steps]}
The first step in each row is a key step and gets a small mark in its corner.
Needs Pillow. No network. The font is Zen Kaku Gothic New (SIL Open Font License, see font_license.txt).
"""
import argparse
import base64
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER, OAT, LINE, INK, SOFT, MOSS, WHITE = "#f5f1e9", "#e7dfd0", "#d3cabb", "#2c2a26", "#655f55", "#56614a", "#ffffff"
SCALE = 2  # drawn at twice the size, so it stays sharp when someone zooms in
SHAPES = {
    "post": dict(w=1080, h=1350, top=52, cell=120, goal=88, title=136),
    "story": dict(w=1080, h=1920, top=270, cell=130, goal=96, title=210),
}
# Tried in turn when the words use letters the built-in font doesn't have.
OTHER_FONTS = [
    "NotoSansCJK-Bold.ttc", "NotoSansCJK-Regular.ttc", "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", "DejaVuSans-Bold.ttf", "arialbd.ttf", "msyh.ttc",
    "/System/Library/Fonts/Supplemental/Arial Unicode.ttf", "Arial Unicode.ttf",
]


def built_in(weight):
    with open(os.path.join(HERE, f"font_{weight}.txt"), encoding="ascii") as f:
        return base64.b64decode(f.read())


def covers(font, text):
    """Does the font have every letter? A missing one is drawn as the same empty box as U+FFFF."""
    def shape(c):
        m = font.getmask(c)
        return m.size, bytes(m)
    missing = shape("\uffff")
    return all(c.isspace() or shape(c) != missing for c in set(text))


class Fonts:
    def __init__(self, text):
        from PIL import ImageFont
        self.make = ImageFont.truetype
        self.data = {w: built_in(w) for w in ("regular", "bold")}
        self.other = None
        if not covers(self.make(io.BytesIO(self.data["bold"]), 40), text):
            for name in OTHER_FONTS:
                try:
                    if covers(self.make(name, 40), text):
                        self.other = name
                        break
                except OSError:
                    continue
            else:
                have = self.make(io.BytesIO(self.data["bold"]), 40)
                bad = " ".join(sorted({c for c in text if not covers(have, c)}))
                raise ValueError(f"No font here can draw: {bad}  Leave out emoji and symbols. For another alphabet, install a font for it or show the card as text")

    def get(self, size, weight="bold", own_words=True):
        source = self.other if self.other and own_words else io.BytesIO(self.data[weight])
        return self.make(source, round(size * SCALE))


def unspaced(word):
    """Chinese, Japanese and Thai are written without spaces, so those may break between letters."""
    return any("\u0e00" <= c < "\u0e80" or "\u2e80" <= c < "\ua000" or "\uf900" <= c < "\ufb00" for c in word)


def wrap(text, font, width):
    lines = [""]
    for word in text.split():
        longer = f"{lines[-1]} {word}".strip()
        if font.getlength(longer) <= width:
            lines[-1] = longer
            continue
        if lines[-1]:
            lines.append("")
        for c in word if unspaced(word) else [word]:
            if lines[-1] and font.getlength(lines[-1] + c) > width:
                lines.append("")
            lines[-1] += c
    return lines


def fit(fonts, text, width, height, start, low):
    """The largest size at which the words fit without breaking one."""
    for size in range(start, low - 1, -1):
        font = fonts.get(size)
        lines = wrap(text, font, width * SCALE)
        step = round(size * 1.16)
        if max(font.getlength(x) for x in lines) <= width * SCALE and step * len(lines) <= height:
            return font, lines, step
    return None


def check(card):
    if not isinstance(card, dict) or not isinstance(card.get("goal"), str) or not card["goal"].strip():
        raise ValueError('The file needs a "goal"')
    rows = card.get("steps")
    if not isinstance(rows, list) or len(rows) != 8:
        raise ValueError(f'"steps" needs 8 rows, one for each area, and has {len(rows) if isinstance(rows, list) else 0}')
    for i, row in enumerate(rows, 1):
        if not isinstance(row, list) or len(row) != 8 or not all(isinstance(s, str) and s.strip() for s in row):
            raise ValueError(f"Row {i} needs 8 steps, each with words in it")
    tidy = lambda s: " ".join(s.replace("'", "\u2019").split())
    rows = [[tidy(s) for s in row] for row in rows]
    flat = [s for row in rows for s in row]
    twice = sorted({s for s in flat if [x.lower() for x in flat].count(s.lower()) > 1})
    if twice:
        raise ValueError(f"These steps are there twice: {', '.join(twice)}")
    today = card.get("today", [])
    if not isinstance(today, list) or len(today) > 3 or not all(isinstance(s, str) for s in today):
        raise ValueError('"today" is a list of up to three of the steps')
    today = [tidy(s) for s in today]
    for s in today:
        if s not in flat:
            raise ValueError(f'"{s}" is in "today" but not in "steps". Use the same words')
    return tidy(card["goal"]), rows, today


def draw(card, shape="post"):
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        raise ValueError("Pillow is not installed. Run: python3 -m pip install pillow") from None
    goal, rows, today = check(card)
    fonts = Fonts(goal + "".join(s for row in rows for s in row))
    s = SHAPES[shape]
    margin, cell_h = 40, s["cell"]
    cell_w = (s["w"] - 2 * margin) // 8
    im = Image.new("RGB", (s["w"] * SCALE, s["h"] * SCALE), PAPER)
    d = ImageDraw.Draw(im)

    def box(x, y, w, h, fill, line, width):
        d.rectangle([x * SCALE, y * SCALE, (x + w) * SCALE, (y + h) * SCALE], fill=fill, outline=line, width=width * SCALE)

    def corner(x, y, size):
        """The small mark on a key step."""
        d.polygon([(x * SCALE, y * SCALE), ((x + size) * SCALE, y * SCALE), (x * SCALE, (y + size) * SCALE)], fill=MOSS)

    def write(x, y, text, font, fill, anchor="la"):
        d.text((x * SCALE, y * SCALE), text, font=font, fill=fill, anchor=anchor)

    y = s["top"]
    write(margin, y, "64 small steps to", fonts.get(38, "regular", False), SOFT)
    y += 54
    title = fit(fonts, goal, s["w"] - 2 * margin, s["title"], s["goal"], 38)
    if not title:
        raise ValueError("The goal is too long for the card. Keep it under about 60 letters")
    font, lines, step = title
    for line in lines:
        write(margin, y, line, font, INK)
        y += step
    y += 34

    too_long, marked = [], []
    for r, row in enumerate(rows):
        for c, text in enumerate(row):
            x, top = margin + c * cell_w, y + r * cell_h
            box(x, top, cell_w, cell_h, OAT if text in today else WHITE, LINE, 2)
            if text in today:
                marked.append((x, top))
            words = fit(fonts, text, cell_w - 14, cell_h - 12, 25, 17)
            if not words:
                too_long.append(text)
                continue
            font, lines, step = words
            # Centered from the top of the first line's capitals to the bottom of the last line.
            capital = -font.getbbox("H", anchor="ls")[1] / SCALE
            line_y = top + (cell_h - capital - step * (len(lines) - 1)) / 2 + capital
            for line in lines:
                write(x + cell_w / 2, line_y, line, font, INK, "ms")
                line_y += step
    if too_long:
        raise ValueError(f"Too long to read on a phone, use fewer or shorter words: {'; '.join(too_long)}")
    for x, top in marked:
        box(x - 2, top - 2, cell_w + 4, cell_h + 4, None, INK, 7)
    for r, row in enumerate(rows):
        inside = 5 if row[0] in today else 1
        corner(margin + inside, y + r * cell_h + inside, 17)

    y += 8 * cell_h + 30
    if marked:
        box(margin, y + 6, 34, 34, OAT, INK, 5)
        write(margin + 48, y, "Start here", fonts.get(32, "regular", False), INK)
    x = margin + (250 if marked else 0)
    corner(x, y + 11, 26)
    write(x + 38, y, "Key step", fonts.get(32, "regular", False), INK)
    write(s["w"] - margin, y, "Three Small Steps", fonts.get(32, "bold", False), INK, "ra")
    return im


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise ValueError(message)


def main(argv):
    p = Parser(description="Draws a goal card")
    p.add_argument("card", help="the JSON file with the goal and 64 steps")
    p.add_argument("out", help="the picture to write, ending in .png")
    p.add_argument("--shape", choices=list(SHAPES), default="post", help="post (4:5, the default) or story (9:16)")
    o = p.parse_args(argv)
    if not o.out.lower().endswith(".png"):
        raise ValueError("The picture's name must end in .png")
    try:
        with open(o.card, encoding="utf-8-sig") as f:
            card = json.load(f)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as e:
        raise ValueError(f"Could not read {o.card}: {e}") from None
    im = draw(card, o.shape)
    try:
        im.quantize(64, dither=0).save(o.out)
    except OSError as e:
        raise ValueError(f"Could not save {o.out}: {e}") from None
    return {"picture": os.path.abspath(o.out), "size": list(im.size)}


if __name__ == "__main__":
    try:
        print(json.dumps(main(sys.argv[1:]), indent=2))
    except ValueError as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False), file=sys.stderr)
        sys.exit(1)
