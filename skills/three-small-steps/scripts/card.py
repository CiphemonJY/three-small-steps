#!/usr/bin/env python3
"""Draws a goal card: one goal, 64 small steps, as a picture to save and share.

    python3 card.py card.json goal-card.png                      a new card
    python3 card.py goal-card.png goal-card.png --done "6.1"     yesterday's card, with more done
    python3 card.py goal-card.png                                what's on a card, as text

card.json: {"goal": "...", "color": "green", "order": [the 8 rows in order, from pick.py], "steps": [8 rows of 8 short steps]}
Finished squares are filled in and the next three are outlined. The picture file also holds the words
on the card, so the next one can be made from it. With --private it holds and shows no words.
Needs Pillow. No network. The font is Zen Kaku Gothic New (SIL Open Font License, see font_license.txt).
"""
import argparse
import base64
import io
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pick import next_in_order  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, WHITE = "#2c2a26", "#655f55", "#ffffff"
COLORS = {  # paper, the next three, lines, finished squares
    "green": ("#f5f1e9", "#e7dfd0", "#d3cabb", "#56614a"),
    "clay": ("#f7efe8", "#eddccf", "#dcc8b9", "#8a4f3d"),
    "blue": ("#f0f2f1", "#d9e1e5", "#c4ced3", "#46607a"),
    "plum": ("#f5eff0", "#e6d9de", "#d5c5cb", "#6e4a60"),
    "gold": ("#f8f2e2", "#ede0bf", "#dccfab", "#7d5f1a"),
    "charcoal": ("#f2f0ec", "#dfdbd4", "#cbc6be", "#45423d"),
}
ADDRESS = "github.com/CiphemonJY/three-small-steps"
DATA = "three-small-steps"  # the name of the note inside the picture file
SCALE = 2  # drawn at twice the size, so it stays sharp when someone zooms in
SHAPES = {
    "post": dict(w=1080, h=1350, top=44, cell=120, goal=88, title=128),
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
    rows = [[tidy(s) for s in row] for row in rows]
    flat = [s for row in rows for s in row]
    twice = sorted({s for s in flat if [x.lower() for x in flat].count(s.lower()) > 1})
    if twice:
        raise ValueError(f"These steps are there twice: {', '.join(twice)}")
    order = card.get("order")
    if not isinstance(order, list) or sorted(map(str, order)) != list("12345678"):
        raise ValueError('"order" needs the 8 row numbers that pick.py prints')
    if not isinstance(card.get("done", []), list):
        raise ValueError('"done" is a list of finished steps')
    done = {square(rows, x) for x in card.get("done", [])}
    color = card.get("color", "green")
    if not isinstance(color, str) or color not in COLORS:
        raise ValueError(f'"color" is one of: {", ".join(COLORS)}')
    return {"goal": tidy(card["goal"]), "color": color, "order": [int(x) for x in order], "steps": rows,
            "done": sorted(f"{r}.{c}" for r, c in done)}


def tidy(text):
    return " ".join(text.replace("'", "\u2019").split())


def square(rows, name):
    """(row, column) from "6.1" or from the words of a step."""
    if re.fullmatch(r"[1-8]\.[1-8]", str(name).strip()):
        return int(str(name).strip()[0]), int(str(name).strip()[2])
    for r, row in enumerate(rows, 1):
        for c, words in enumerate(row, 1):
            if words.lower() == tidy(str(name)).lower():
                return r, c
    raise ValueError(f'"{name}" is not on the card. Use the same words, or its square, like 6.1')


def split(names):
    return {(int(x[0]), int(x[2])) for x in names}


def upcoming(card):
    return next_in_order(card["order"], split(card["done"]))


def draw(card, shape="post", private=False, coming=None):
    pillow()
    from PIL import Image, ImageDraw
    card = check(card)
    goal, rows = card["goal"], card["steps"]
    paper, next_up, line_color, filled = COLORS[card["color"]]
    done = split(card["done"])
    coming = upcoming(card) if coming is None else coming
    if private:
        goal, rows = "my goal", [[""] * 8] * 8
    fonts = Fonts(goal + "".join(s for row in rows for s in row))
    s = SHAPES[shape]
    margin, cell_h = 40, s["cell"]
    cell_w = (s["w"] - 2 * margin) // 8
    im = Image.new("RGB", (s["w"] * SCALE, s["h"] * SCALE), paper)
    d = ImageDraw.Draw(im)

    def box(x, y, w, h, fill, line, width):
        d.rectangle([x * SCALE, y * SCALE, (x + w) * SCALE, (y + h) * SCALE], fill=fill, outline=line, width=width * SCALE)

    def write(x, y, text, font, fill, anchor="la"):
        d.text((x * SCALE, y * SCALE), text, font=font, fill=fill, anchor=anchor)

    y = s["top"]
    write(margin, y, "64 small steps to", fonts.get(38, "regular", False), SOFT)
    if done:
        write(s["w"] - margin, y, f"{len(done)} of 64", fonts.get(38, "bold", False), INK, "ra")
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
            here = (r + 1, c + 1)
            box(x, top, cell_w, cell_h, filled if here in done else next_up if here in coming else WHITE, line_color, 2)
            if here in coming:
                marked.append((x, top))
            if private:
                continue
            words = fit(fonts, text, cell_w - 14, cell_h - 12, 25, 17)
            if not words:
                too_long.append(text)
                continue
            font, lines, step = words
            # Centered from the top of the first line's capitals to the bottom of the last line.
            capital = -font.getbbox("H", anchor="ls")[1] / SCALE
            line_y = top + (cell_h - capital - step * (len(lines) - 1)) / 2 + capital
            for line in lines:
                write(x + cell_w / 2, line_y, line, font, WHITE if here in done else INK, "ms")
                line_y += step
    if too_long:
        raise ValueError(f"Too long to read on a phone, use fewer or shorter words: {'; '.join(too_long)}")
    for x, top in marked:
        box(x - 2, top - 2, cell_w + 4, cell_h + 4, None, INK, 7)

    y += 8 * cell_h + 22
    x = margin
    for shown, label, fill, line in [(marked, "Next up" if done else "Start here", next_up, INK),
                                     (done, "Done" if len(done) < 64 else "All done", filled, filled)]:
        if shown:
            box(x, y + 6, 34, 34, fill, line, 5)
            font = fonts.get(32, "regular", False)
            write(x + 48, y, label, font, INK)
            x += 48 + font.getlength(label) / SCALE + 36
    write(s["w"] - margin, y, "Three Small Steps", fonts.get(32, "bold", False), INK, "ra")
    write(s["w"] - margin, y + 43, ADDRESS, fonts.get(22, "regular", False), SOFT, "ra")
    return im


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise ValueError(message)


def load(path):
    """A card from a JSON file, or from a picture this script made."""
    try:
        with open(path, "rb") as f:
            data = f.read()
    except OSError as e:
        raise ValueError(f"Could not read {path}: {e}") from None
    note = data
    if not data.lstrip(b"\xef\xbb\xbf \t\r\n").startswith(b"{"):
        pillow()
        from PIL import Image
        try:
            with Image.open(io.BytesIO(data)) as im:
                note = im.info.get(DATA)
        except (OSError, SyntaxError, ValueError):
            raise ValueError(f"{path} is neither a card picture nor a JSON file") from None
        if not note:
            raise ValueError(f"{path} has no words stored in it, as with a screenshot, a picture that went through another app, or one with "
                             "the words hidden. Read the squares from the picture, or ask for the card with the words, and write card.json again")
        note = note.encode("utf-8", "replace")
    try:
        return json.loads(note.decode("utf-8-sig"))
    except (ValueError, RecursionError) as e:
        raise ValueError(f"The words in {path} are damaged ({e}). Read them from the picture and write card.json again") from None


def has_words(path):
    """Whether this file is a card, so a picture without words doesn't take its place."""
    try:
        return os.path.exists(path) and bool(load(path))
    except ValueError:
        return False


def pillow():
    try:
        import PIL  # noqa: F401
    except ImportError:
        raise ValueError("Pillow is not installed. Run: python3 -m pip install pillow") from None


def save(im, out, note):
    """Written beside the old picture first, so a failed save can't damage someone's only card."""
    draft = f"{out}.part"
    try:
        im.quantize(64, dither=0).save(draft, "PNG", pnginfo=note)
        os.replace(draft, out)
    except OSError as e:
        if os.path.exists(draft):
            os.remove(draft)
        raise ValueError(f"Could not save {out}: {e}") from None


def update(card, done=(), undo=(), change=()):
    """The card with finished steps marked and words changed. A step goes by its old words, its new words or its square."""
    old = card["steps"]
    new = [list(row) for row in old]
    for item in change:
        name, _, words = item.partition("=")
        if not words.strip():
            raise ValueError('--change is written like "6.1=New words"')
        r, c = square(old, name)
        new[r - 1][c - 1] = tidy(words)

    def find(name):
        try:
            return square(old, name)
        except ValueError:
            return square(new, name)
    finished = (split(card["done"]) | {find(x) for x in done}) - {find(x) for x in undo}
    return check({**card, "steps": new, "done": [f"{r}.{c}" for r, c in finished]})


def main(argv):
    p = Parser(description="Draws a goal card")
    p.add_argument("card", help="the JSON file with the goal and 64 steps, or a card picture made earlier")
    p.add_argument("out", nargs="?", help="the picture to write, ending in .png. Without it, prints what's on the card")
    p.add_argument("--done", action="append", default=[], metavar="STEP", help="a finished step, by its words or square, like 6.1. Repeat for more")
    p.add_argument("--undo", action="append", default=[], metavar="STEP", help="a step that isn't finished after all")
    p.add_argument("--change", action="append", default=[], metavar="6.1=WORDS", help="new words for a square")
    p.add_argument("--next", action="append", metavar="STEP", help='what to outline instead of the usual three, when steps have dates. "none" for an empty day')
    p.add_argument("--color", choices=list(COLORS), help="stays with the card")
    p.add_argument("--private", action="store_true", help="hide the goal and the words")
    p.add_argument("--shape", choices=list(SHAPES), default="post", help="post (4:5, the default) or story (9:16)")
    o = p.parse_args(argv)
    if o.out and not o.out.lower().endswith(".png"):
        raise ValueError("The picture's name must end in .png")
    if o.private and o.out and has_words(o.out):
        raise ValueError("Give the private picture another name. It has no words in it, so it can't replace the card")
    card = update(check(load(o.card)), o.done, o.undo, o.change)
    if o.color:
        card["color"] = o.color
    coming = upcoming(card)
    if o.next:
        coming = [square(card["steps"], x) for x in o.next if x.lower() != "none"]
        if set(coming) & split(card["done"]):
            raise ValueError("A step in --next is already finished")
    result = {"goal": card["goal"], "color": card["color"], "done": len(card["done"]),
              "next": [{"square": f"{r}.{c}", "step": card["steps"][r - 1][c - 1]} for r, c in coming]}
    if not o.out:
        return {**result, "finished": card["done"], "order": card["order"], "steps": card["steps"]}
    pillow()
    from PIL.PngImagePlugin import PngInfo
    note = PngInfo()
    if not o.private:
        note.add_text(DATA, json.dumps(card))
    save(draw(card, o.shape, o.private, coming), o.out, note)
    return {"picture": os.path.abspath(o.out), **result}


if __name__ == "__main__":
    try:
        print(json.dumps(main(sys.argv[1:]), indent=2, ensure_ascii=False))
    except ValueError as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False), file=sys.stderr)
        sys.exit(1)
