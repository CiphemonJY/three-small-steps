import copy
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from datetime import date, timedelta
from urllib.parse import parse_qs, urlsplit
from random import Random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "skills", "three-small-steps")
SCRIPTS = os.path.join(SKILL, "scripts")
sys.path[:0] = [SCRIPTS, ROOT]
sys.dont_write_bytecode = True
import build_zip  # noqa: E402
import card  # noqa: E402
import pick  # noqa: E402

with open(os.path.join(ROOT, "examples", "run-my-first-5k.json"), encoding="utf-8") as f:
    EXAMPLE = json.load(f)


def run(script, *args):
    return subprocess.run([sys.executable, "-B", os.path.join(SCRIPTS, script), *args], capture_output=True, text=True, encoding="utf-8")


class Pick(unittest.TestCase):
    def test_known_orders(self):  # worked out by hand from the rule, with made-up birthdays
        for dob, want in [("2000-01-01", [7, 4, 1, 6, 3, 8, 5, 2]), ("1990-05-20", [6, 3, 8, 5, 2, 7, 4, 1])]:
            self.assertEqual(pick.row_order(date.fromisoformat(dob)), want)

    def test_a_full_run_for_every_birthday(self):
        for b in range(60):
            dob, done, days = date(1990, 1, 1) + timedelta(b), [], []
            self.assertEqual(sorted(pick.row_order(dob)), list(range(1, 9)))
            while len(done) < 64:
                three = pick.next_three(dob, done)
                self.assertEqual(len({r for r, _ in three}), len(three))
                days.append(three)
                done += three
            self.assertEqual(len(days), 22)
            self.assertEqual(len(set(done)), 64)
            self.assertEqual({c for _, c in done[:8]}, {1})  # the key steps come first
            columns = [c for _, c in done]
            self.assertEqual(columns, sorted(columns))  # nothing before what it relies on

    def test_nothing_is_skipped_after_a_break(self):
        dob = date(1990, 5, 20)
        first = pick.next_three(dob)
        self.assertEqual(pick.next_three(dob, []), first)
        self.assertIn(first[0], pick.next_three(dob, first[1:]))
        self.assertEqual(pick.next_three(dob, [(r, c) for r in range(1, 9) for c in range(1, 9)]), [])

    def test_whatever_a_step_relies_on_is_done_or_listed_above_it(self):
        random = Random(1)
        for b in range(60):
            dob, done = date(1990, 1, 1) + timedelta(b), set()
            avoided = set(random.sample([(r, c) for r in range(1, 9) for c in range(1, 9)], 6))
            for _ in range(80):
                three = pick.next_three(dob, done)
                self.assertTrue(three)
                for i, (_, column) in enumerate(three):
                    earlier = {(r, c) for r in range(1, 9) for c in range(1, column)}
                    self.assertLessEqual(earlier - done, set(three[:i]))
                done |= {s for s in three if s not in avoided and random.random() < 0.6}

    def test_race_day_is_marked_before_race_day(self):
        dob, done, words = date(1990, 5, 9), [], []
        while len(done) < 64:
            done += pick.next_three(dob, done)
        words = [EXAMPLE["steps"][r - 1][c - 1] for r, c in done]
        for early, late in [("Pick a 5K 8+ weeks away", "Sign up for the race"), ("Sign up for the race", "Mark race day on calendar"), ("Mark race day on calendar", "Pack race shoes and water")]:
            self.assertLess(words.index(early), words.index(late))
        self.assertEqual(EXAMPLE["order"], pick.row_order(dob))

    def test_command(self):
        a = run("pick.py", "--dob", "1990-05-20")
        self.assertEqual([x["square"] for x in json.loads(a.stdout)["next"]], ["6.1", "3.1", "8.1"])
        a = run("pick.py", "--dob", "1990-05-20", "--done", "6.1, 3.1")
        self.assertEqual([x["square"] for x in json.loads(a.stdout)["next"]], ["8.1", "5.1", "2.1"])

    def test_bad_input_says_what_to_fix(self):
        for args in [[], ["--dob", "1990-02-30"], ["--dob", "05/20/1990"], ["--dob", "1890-01-01"], ["--dob"],
                     ["--dob", "2099-01-01"], ["--dob", "1990-05-20", "--done", "9.1"], ["--name", "x"]]:
            r = run("pick.py", *args)
            self.assertEqual(r.returncode, 1, args)
            self.assertTrue(json.loads(r.stderr)["error"], args)


class Card(unittest.TestCase):
    def test_draws_both_shapes(self):
        self.assertEqual(card.draw(EXAMPLE).size, (2160, 2700))
        self.assertEqual(card.draw(EXAMPLE, "story").size, (2160, 3840))

    def test_finished_squares_are_green_and_the_next_three_outlined(self):
        green, oat = (86, 97, 74), (231, 223, 208)
        for done in [[], ["6.1"], ["6.1", "3.1", "8.1", "5.1"]]:
            im = card.draw({**EXAMPLE, "done": done}, private=True)
            grid = [[im.getpixel((2 * (40 + c * 125 + 20), 2 * (44 + 54 + 102 + 34 + r * 120 + 60))) for c in range(8)] for r in range(8)]
            found = {color: {(r + 1, c + 1) for r in range(8) for c in range(8) if grid[r][c] == color} for color in (green, oat)}
            self.assertEqual(found[green], {(int(d[0]), int(d[2])) for d in done})
            self.assertEqual(found[oat], set(pick.next_in_order(EXAMPLE["order"], found[green])))

    def test_a_card_picks_up_from_yesterdays_picture(self):
        with tempfile.TemporaryDirectory() as d:
            a, b, hidden = (os.path.join(d, n) for n in ("a.png", "b.png", "hidden.png"))
            card.main([os.path.join(ROOT, "examples", "run-my-first-5k.json"), a])
            r = card.main([a, b, "--done", "pick 3 days to run", "--done", "3.1", "--change", "8.1=Sit down for a minute"])
            self.assertEqual((r["done"], [n["square"] for n in r["next"]]), (2, ["1.1", "4.1", "7.1"]))
            r = card.main([b, b, "--undo", "3.1"])
            self.assertEqual((r["done"], [n["square"] for n in r["next"]]), (1, ["3.1", "1.1", "4.1"]))
            self.assertEqual(card.main([b])["steps"][7][0], "Sit down for a minute")
            card.main([b, hidden, "--private"])
            with open(hidden, "rb") as f:
                data = f.read()
            for word in (b"Run my first", b"Sit down", b"three-small-steps"):
                self.assertNotIn(word, data)
            with self.assertRaisesRegex(ValueError, "no words stored"):
                card.main([hidden])
            with self.assertRaisesRegex(ValueError, "another name"):
                card.main([b, b, "--private"])
            with self.assertRaisesRegex(ValueError, "not on the card"):
                card.main([b, b, "--done", "Fly to the moon"])

    def test_every_color_is_readable_and_stays_with_the_card(self):
        def light(color):
            parts = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            r, g, b = [p / 12.92 if p <= 0.03928 else ((p + 0.055) / 1.055) ** 2.4 for p in parts]
            return 0.2126 * r + 0.7152 * g + 0.0722 * b

        def contrast(a, b):
            low, high = sorted((light(a), light(b)))
            return (high + 0.05) / (low + 0.05)
        for paper, next_up, _, filled in card.COLORS.values():
            for words, back in [(card.WHITE, filled), (card.INK, paper), (card.INK, next_up), (card.SOFT, paper)]:
                self.assertGreater(contrast(words, back), 4.5)
        with tempfile.TemporaryDirectory() as d:
            a = os.path.join(d, "a.png")
            card.main([os.path.join(ROOT, "examples", "run-my-first-5k.json"), a, "--color", "clay"])
            self.assertEqual(card.main([a, a, "--done", "6.1"])["color"], "clay")

    def test_dated_steps_can_be_outlined_instead(self):
        with tempfile.TemporaryDirectory() as d:
            a, src = os.path.join(d, "a.png"), os.path.join(ROOT, "examples", "run-my-first-5k.json")
            self.assertEqual([n["square"] for n in card.main([src, a, "--next", "Pick a 5K 8+ weeks away"])["next"]], ["5.1"])
            self.assertEqual(card.main([src, a, "--next", "none"])["next"], [])

    def test_converted_and_damaged_pictures_say_what_to_do(self):
        with tempfile.TemporaryDirectory() as d:
            photo, junk = os.path.join(d, "a.jpg"), os.path.join(d, "b.png")
            card.draw(EXAMPLE).save(photo)
            with self.assertRaisesRegex(ValueError, "no words stored"):
                card.main([photo])
            with open(junk, "wb") as f:
                f.write(b"nothing here")
            with self.assertRaisesRegex(ValueError, "neither"):
                card.main([junk])
            with self.assertRaisesRegex(ValueError, "Could not save"):
                card.main([os.path.join(ROOT, "examples", "run-my-first-5k.json"), os.path.join(d, "missing", "c.png")])

    def test_a_private_picture_never_replaces_a_card(self):
        with tempfile.TemporaryDirectory() as d:
            a, hidden = os.path.join(d, "a.png"), os.path.join(d, "hidden.png")
            src = os.path.join(ROOT, "examples", "run-my-first-5k.json")
            card.main([src, a])
            for source in (src, a):
                with self.assertRaisesRegex(ValueError, "another name"):
                    card.main([source, a, "--private"])
                card.main([source, hidden, "--private"])

    def test_words_changed_and_finished_in_one_go(self):
        got = card.update(card.check(EXAMPLE), done=["Sit down"], change=["8.1=Sit down"])
        self.assertEqual((got["done"], got["steps"][7][0]), (["8.1"], "Sit down"))

    def test_a_finished_card(self):
        everything = [f"{r}.{c}" for r in range(1, 9) for c in range(1, 9)]
        card.draw({**EXAMPLE, "done": everything})

    def test_example_picture_is_current(self):
        from PIL import Image
        with Image.open(os.path.join(ROOT, "examples", "run-my-first-5k.png")) as im:
            self.assertEqual(im.size, card.draw(EXAMPLE).size)

    def test_the_footer_always_fits(self):
        paper = (245, 241, 233)
        for goal in ["Run", "Feel good and finish one thing", "Save money for a new house",
                     "Finally finish writing the novel I started ten years ago and send it"]:
            for shape in card.SHAPES:
                im = card.draw({**EXAMPLE, "goal": goal}, shape)
                bottom = im.crop((0, im.height - 30, im.width, im.height))
                self.assertEqual(bottom.getcolors(), [(im.width * 30, paper)], (goal, shape))

    def test_words_break_only_where_they_should(self):
        from PIL import ImageFont
        font = ImageFont.truetype(io.BytesIO(card.built_in("bold")), 50)
        self.assertEqual(card.wrap("Pack tomorrow\u2019s lunch", font, 212), ["Pack", "tomorrow\u2019s", "lunch"])
        self.assertGreater(len(card.wrap("\u5341\u5206\u3060\u3051\u6b69\u304f", font, 100)), 1)

    def test_accents_and_curly_quotes(self):
        c = copy.deepcopy(EXAMPLE)
        c["goal"] = "Apprendre à cuisiner"
        c["steps"][0][0] = "Goûte un thé"
        card.draw(c)

    def test_bad_cards_say_what_to_fix(self):
        def broken(change):
            c = copy.deepcopy(EXAMPLE)
            change(c)
            return c
        for change, words in [
            (lambda c: c.pop("goal"), "goal"),
            (lambda c: c["steps"].pop(), "8 rows"),
            (lambda c: c["steps"][2].pop(), "Row 3"),
            (lambda c: c["steps"][0].__setitem__(0, "Pick a 5K 8+ weeks away"), "twice"),
            (lambda c: c["steps"][0].__setitem__(0, "Congratulate extraordinarily uncharacteristic people"), "Too long"),
            (lambda c: c.__setitem__("goal", "Run \U0001f3c3 fast"), "emoji"),
            (lambda c: c.__setitem__("goal", "word " * 80), "goal is too long"),
            (lambda c: c.__setitem__("done", ["Not on the card"]), "same words"),
            (lambda c: c.__setitem__("order", [1, 2, 3]), "order"),
        ]:
            with self.assertRaisesRegex(ValueError, words):
                card.draw(broken(change))

    def test_command(self):
        with tempfile.TemporaryDirectory() as d:
            src, out = os.path.join(d, "card.json"), os.path.join(d, "card.png")
            with open(src, "w", encoding="utf-8") as f:
                json.dump(EXAMPLE, f)
            r = run("card.py", src, out)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertLess(os.path.getsize(out), 1_000_000)
            for args in [[src, os.path.join(d, "card.txt")], [os.path.join(d, "none.json"), out], []]:
                r = run("card.py", *args)
                self.assertEqual(r.returncode, 1)
                self.assertTrue(json.loads(r.stderr)["error"])


class Package(unittest.TestCase):
    def test_zip_is_current_and_shaped_for_upload(self):
        with open(os.path.join(ROOT, "three-small-steps.zip"), "rb") as f, zipfile.ZipFile(f) as z:
            with zipfile.ZipFile(io.BytesIO(build_zip.build())) as want:
                self.assertEqual({n: z.read(n) for n in z.namelist()}, {n: want.read(n) for n in want.namelist()}, "run python3 build_zip.py")
            self.assertIn("three-small-steps/SKILL.md", z.namelist())

    def test_front_matter_is_within_the_upload_limits(self):
        with open(os.path.join(SKILL, "SKILL.md"), encoding="utf-8") as f:
            head = f.read().split("---")[1]
        self.assertEqual(re.search(r"^name: (.+)$", head, re.M).group(1), "three-small-steps")
        self.assertLess(len(re.search(r"^description: (.+)$", head, re.M).group(1)), 1024)


class Page(unittest.TestCase):
    """docs/index.html repeats a few things from the skill, and they have to stay the same."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(ROOT, "docs", "index.html"), encoding="utf-8") as f:
            cls.page = f.read()

    def test_same_fonts_colors_and_message(self):
        message = re.search(r'id="message">(.*?)</script>', self.page, re.S).group(1)
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
            # Posts on social media send people to this heading, to copy the text and change its first line.
            start = f.read().split("### Just try it\n")[1].split("\n### ")[0]
        self.assertIn("```\n" + message.replace("{goal}", "run my first 5K") + "\n```", start)
        self.assertTrue(message.startswith("My goal: {goal}\n"))
        for weight in ("regular", "bold"):
            with open(os.path.join(ROOT, "skills", "three-small-steps", "scripts", f"font_{weight}.txt"), encoding="ascii") as f:
                self.assertIn("".join(f.read().split()), self.page)
        for name, colors in card.COLORS.items():
            self.assertIn(f"  {name}: {json.dumps(list(colors))},", self.page)

    def test_loads_nothing_from_elsewhere(self):
        self.assertIn("default-src 'none'", self.page)
        self.assertNotRegex(self.page, r"<link|<script[^>]* src|<img[^>]* src|@import|fetch\(|XMLHttpRequest|sendBeacon")

    @unittest.skipUnless(shutil.which("node"), "needs Node.js")
    def test_calendar_routine(self):
        code = self.page[self.page.index("const DAYS ="):self.page.index("const planned =")]
        js = 'const tidy = s => s.trim();\n' + code + '''
        const r = routine("Run, then stretch; " + "\u00e9".repeat(60), ["MO", "TH"], "23:45", 30, 6, new Date(2026, 11, 29, 20));
        console.log(JSON.stringify([calendarFile(r, "x"), googleLink(r), routine("Run", [], "18:00", 30, 6), routine("Run", ["MO"], "", 30, 6), googleLink(routine("Run", ["SU"], "02:30", 30, 6, new Date(2027, 2, 13, 9)))]))'''
        out = subprocess.run(["node", "-e", js], capture_output=True, text=True, encoding="utf-8", env={**os.environ, "TZ": "America/New_York"})
        self.assertEqual(out.stderr, "")
        file, link, no_days, no_time, clocks_change = json.loads(out.stdout)
        self.assertEqual((no_days, no_time), (None, None))
        self.assertTrue(all(len(line.encode()) <= 75 for line in file.split("\r\n")))
        lines = file.replace("\r\n ", "").split("\r\n")
        rule = "RRULE:FREQ=WEEKLY;BYDAY=MO,TH;COUNT=12"
        for line in ["DTSTART:20261231T234500", "DTEND:20270101T001500", rule, "SUMMARY:Run\\, then stretch\\; " + "\u00e9" * 60]:
            self.assertIn(line, lines)
        self.assertEqual(parse_qs(urlsplit(clocks_change).query)["dates"], ["20270314T023000/20270314T030000"])
        sent = parse_qs(urlsplit(link).query)
        self.assertEqual((sent["dates"], sent["recur"], sent["ctz"]), (["20261231T234500/20270101T001500"], [rule], ["America/New_York"]))

    @unittest.skipUnless(shutil.which("node"), "needs Node.js")
    def test_same_order_and_reads_lists(self):
        days = ["1900-01-01", "1969-07-20", "1990-05-20", "1999-12-31", "2000-01-01", "2000-02-29", "2024-12-31"]
        steps = EXAMPLE["steps"]
        block = "```\nGoal: Run my first 5K\n" + "\n".join(f"{r}.{c} {s}" for r, row in enumerate(steps, 1) for c, s in enumerate(row, 1)) + "\n```"
        bold = "\n".join(f"- **{r}.{c}** \u2013 {s}" for r, row in enumerate(steps, 1) for c, s in enumerate(row, 1))
        table = "| Area | " + " | ".join(f"Column {n}" for n in range(1, 9)) + " |\n" + "|---" * 9 + "|\n"
        table += "\n".join(f"| {r} | " + " | ".join(row) + " |" for r, row in enumerate(steps, 1))
        areas = re.sub(r"(?m)^(\d)\.1 ", r"\nArea \1\n\1.1 ", block.replace("4.4 Say", "4.4 Old words\n4.4 Say"))
        remarks = "Goal: here is your plan!\n1.1 is where to start.\n" + areas + "\n1.1 and 2.1 are your key steps.\nGoal: have fun"
        remarks += "\n3.4 and 7.7 were wrong, sorry!\n1.1 This is the first thing you should do tomorrow morning."
        code = self.page[self.page.index("const tidy ="):self.page.index("// A card someone opens")]
        code = "const EIGHT = [1, 2, 3, 4, 5, 6, 7, 8];" + code + f"""
        const [days, lists, card] = {json.dumps([days, [block, bold, table, remarks], card.check({**EXAMPLE, "done": ["6.1", "3.1", "8.1", "5.1"]})])};
        console.log(JSON.stringify([days.map(rowOrder), lists.map(readList), nextThree(card), problemWith(readList("hello").steps)]))"""
        orders, lists, three, problem = json.loads(subprocess.run(["node", "-e", code], capture_output=True, text=True, check=True).stdout)
        self.assertEqual(orders, [pick.row_order(date.fromisoformat(d)) for d in days])
        for got in lists:
            self.assertEqual(got["steps"], card.check(EXAMPLE)["steps"])
        self.assertEqual([lists[0]["goal"], lists[3]["goal"]], ["Run my first 5K"] * 2)
        self.assertEqual(three, ["1.1", "4.1", "7.1"])
        self.assertIn("couldn't find", problem)


if __name__ == "__main__":
    unittest.main()
