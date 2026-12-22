import copy
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile
from datetime import date, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "skills", "three-small-steps")
SCRIPTS = os.path.join(SKILL, "scripts")
sys.path[:0] = [SCRIPTS, ROOT]
sys.dont_write_bytecode = True
import build_zip  # noqa: E402
import card  # noqa: E402
import today  # noqa: E402

with open(os.path.join(ROOT, "examples", "run-my-first-5k.json"), encoding="utf-8") as f:
    EXAMPLE = json.load(f)


def run(script, *args):
    return subprocess.run([sys.executable, "-B", os.path.join(SCRIPTS, script), *args], capture_output=True, text=True, encoding="utf-8")


class Today(unittest.TestCase):
    def test_known_picks(self):  # worked out by hand from the rule, with made-up birthdays
        for dob, day, want in [
            ("2000-01-01", "2027-01-01", [3, 1, 2]), ("1980-02-29", "2027-01-01", [8, 6, 7]),
            ("1995-05-05", "2027-02-14", [8, 6, 4]), ("1972-10-10", "2027-06-30", [6, 5, 2]),
            ("2008-08-08", "2027-12-31", [5, 1, 7]), ("1960-07-04", "2028-02-29", [4, 7, 2]),
        ]:
            self.assertEqual(today.pick(date.fromisoformat(dob), date.fromisoformat(day)), want)

    def test_three_different_rows_and_all_eight_within_a_month(self):
        for b in range(60):
            dob = date(1990, 1, 1) + timedelta(b)
            days = [today.pick(dob, date(2027, 1, 1) + timedelta(d)) for d in range(400)]
            for three in days:
                self.assertEqual(len(set(three)), 3)
                self.assertTrue(set(three) <= set(range(1, 9)))
            for i in range(len(days) - 31):
                self.assertEqual(len({a for three in days[i:i + 31] for a in three}), 8)

    def test_command(self):
        a = run("today.py", "--dob", "1990-05-20", "--date", "2027-01-04")
        self.assertEqual(a.returncode, 0, a.stderr)
        self.assertEqual([x["row"] for x in json.loads(a.stdout)["areas"]], [8, 5, 6])
        self.assertEqual(run("today.py", "--dob", "1990-05-20").returncode, 0)

    def test_bad_input_says_what_to_fix(self):
        for args in [[], ["--dob", "1990-02-30"], ["--dob", "05/20/1990"], ["--dob", "1890-01-01"], ["--dob"],
                     ["--dob", "2028-01-01", "--date", "2027-01-01"], ["--dob", "1990-05-20", "--tz", "Nowhere/Here"], ["--name", "x"]]:
            r = run("today.py", *args)
            self.assertEqual(r.returncode, 1, args)
            self.assertTrue(json.loads(r.stderr)["error"], args)


class Card(unittest.TestCase):
    def test_draws_both_shapes(self):
        self.assertEqual(card.draw(EXAMPLE).size, (2160, 2700))
        self.assertEqual(card.draw(EXAMPLE, "story").size, (2160, 3840))

    def test_todays_three_are_marked(self):
        plain = card.draw({**EXAMPLE, "today": []})
        self.assertNotEqual(plain.tobytes(), card.draw(EXAMPLE).tobytes())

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
                bottom = im.crop((0, im.height - 50, im.width, im.height))
                self.assertEqual(bottom.getcolors(), [(im.width * 50, paper)], (goal, shape))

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
            (lambda c: c["steps"][0].__setitem__(0, "Pick a race"), "twice"),
            (lambda c: c["steps"][0].__setitem__(0, "Congratulate extraordinarily uncharacteristic people"), "Too long"),
            (lambda c: c.__setitem__("goal", "Run \U0001f3c3 fast"), "emoji"),
            (lambda c: c.__setitem__("goal", "word " * 80), "goal is too long"),
            (lambda c: c.__setitem__("today", ["Not on the card"]), "same words"),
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
            for args in [[src, os.path.join(d, "card.txt")], [os.path.join(d, "none.json"), out], [src]]:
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


if __name__ == "__main__":
    unittest.main()
