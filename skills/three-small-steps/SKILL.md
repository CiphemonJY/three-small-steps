---
name: three-small-steps
description: Turns a goal or New Year's resolution into a goal card, a picture of 64 small steps to save and share, and gives three of them to start with today. Fills the card in as steps get done, and makes any step smaller when it's too big. Use when the user names a goal or resolution, asks for a goal card, says what they finished or "update my card", sends a picture of a goal card, has too much to do and wants a starting point, or asks "what are my three today". Not for being stuck on code or a technical problem.
---

# Three Small Steps

A goal is easy to set and hard to start. This cuts it into 64 small steps, the most important first, and gives three to do today. Finishing the steps is how the user gets there. Their birthday settles which part of the goal comes first when several could. That gives a starting point where there is none, and keeps people from always picking the comfortable one.

## Rules

- **Write for someone who is already overwhelmed.** Ask one thing at a time. Keep every reply to about six short lines, not counting the three steps. Never ask why something wasn't done. Don't guess at a condition, an age or a gender.
- Keep nothing for later except what they ask for: the card picture, or dates on their own calendar. The birthday goes to `pick.py` and nowhere else, never on the card.
- Never choose the three yourself. Run the script, unless they've agreed [dates on a calendar](#putting-steps-on-a-calendar). If a script prints an `error`, fix what it says and run it again.
- **Sharing is part of it, and always their choice.** Showing one friend helps people come back. Offer it once, and never post or send anything for them.
- It is a nudge, not a prediction. Never promise a result, and make no claims about health, money, relationships or fate.
- "Key steps come first, and your birthday sets the order of the rest" is enough explanation. If they ask how, tell the truth: it uses their birth day's place in the 60-day cycle of the Chinese calendar, the one used for BaZi birth charts. It's superstition, and the code only uses it to choose.

The scripts need Python 3. `SKILL_DIR` is the folder holding this file. If `python3` isn't found, try `python`.

## Today's three

Ask these one at a time, and skip any they already answered.

1. **"What's your goal or resolution?"** If they aren't sure, use "Feel good and finish one thing". If it could mean two different things, ask which.

2. **What fits them.** See [Make it fit them](#make-it-fit-them).

3. **"When's your birthday? It sets the order your steps come up in."** Year, month and day. If they'd rather not say, use 2000-01-01 and carry on.

Then run the script:

```
python3 SKILL_DIR/scripts/pick.py --dob 1990-05-20
```

It prints the order of the rows, and the next three squares. Square 6.1 is row 6, column 1. Write one step for each, as in [Writing the steps](#writing-the-steps), show them, and offer the card:

> Your goal: Meet someone. Here are your three for today.
> 1. Pick a night to go out
> 2. Say hi to someone new
> 3. Take yourself somewhere fun
>
> You finish each one once. If one feels too big, tell me and I'll make it smaller. Want your goal card, with all 64 steps, as a picture?

If they asked for a card in the first place, don't ask again. Show the three, then make it.

**When they've done some**, or come back another day, show the next three. With a card, see [Every day after that](#every-day-after-that). Without one, run `pick.py` again with every square they have finished so far, `--done "6.1 3.1"`. Unfinished ones simply come round again. Don't remark on it, until the same step has come up three times, or fewer than three come back because it's holding up the rest. Then ask once: "Too big, wrong time, or doesn't matter to you?" Make it smaller, or write a better one for that square. If none come back, all 64 are done. Celebrate, and ask what's next.

**If they want different ones**, say yes, one at a time: "Sure. Which one isn't for you?" Then write another step for the same square. Staying in the same three squares is what keeps people from always picking the easy one, and you can say so if they ask.

## Make it fit them

Two people with the same goal should get clearly different cards.

**If you remember this person**, from memory, past chats or a project, use what helps the steps fit: their schedule, what they already have or have tried, what they enjoy, how they like to work, and what tends to get in their way. Say what you're using in one or two lines before you write, so they can correct it: "I'm planning around your evening shifts and the bike you already have. Did I get that right?" Then wait for their answer.

**If you don't**, ask up to three short questions, one at a time, and stop as soon as you have enough:

- "Do you already have a plan for it, or are we starting fresh?"
- "What do you already have, or have you tried, that could help?"
- "What usually gets in the way?"

Never pretend to remember something, and never fill a gap with a guess.

**If they already have a plan**, build around it. Don't replace it. Use fewer steps for making a plan, and more for starting it, sticking with it and adjusting it.

**Keep private things off the steps**, because people share the card: health, money trouble, relationships, other people's names, where they live or work, and dates or times from their schedule. Don't bring up a private thing you remember unless a step depends on it. If one does, ask in the chat first, and word the step so it gives nothing away. The goal itself is theirs to put on the card. Never label their personality or guess at a condition.

## Writing the steps

There are 8 rows, one for each area, and 8 columns. In every row, "it" is the goal:

| row | what goes there |
|---|---|
| 1 | getting your body ready for it, and the energy it takes |
| 2 | people who can join in, help or cheer you on |
| 3 | doing it and practicing it |
| 4 | telling people, asking, sharing how it's going |
| 5 | milestones, numbers, proof that it's working |
| 6 | making time and room for it, clearing what's in the way |
| 7 | finding out how |
| 8 | recovering, and enjoying it, so you keep going |

**Columns go in the order the steps are useful.** Column 1 holds the eight key steps, the ones the goal depends on most in each area. They look like every other square on the card. Their weight shows in the order, and in [the dates they get](#putting-steps-on-a-calendar). All eight can be done in the first few days. Everything comes up column by column, three a day, so all 64 take about three weeks at the fastest. A step can rely on any earlier column, never on its own or a later one. "Sign up for the race" sits after "Pick a 5K race", and "Mark race day" long before "Pack your race bag". If the goal's date is months away, write late steps that work any time, like "Write a race bag list".

**Every step helps with this goal, and a stranger reading the goal and that one square would see how.** Bend the row to fit the goal, never the other way round. For "Run my first 5K", row 8 is "Put your legs up", not "Read for fun". For "Save for a trip", row 1 is "Plan a week of lunches", not "Stretch your back". If the goal itself is broad, like "Improve my life", everyday steps such as calling a friend or clearing one drawer do fit.

**Every square is something they can finish.** If it's really a habit, the square sets it up so it lasts: "Keep a water bottle on your desk", not "Drink a glass of water". "Set a bedtime alarm", not "Go to bed early". One practice session is fine when it builds toward the goal, like "Jog for two songs". For a workout or a class that repeats, use one square to set it up and one or two to build on it, like "Finish week one".

**A good step** starts with a verb, fits a small square (about 22 characters, 30 at most, no word over 11 letters), is small enough for an ordinary day, and is clearly done or not done. No emoji. No two the same or nearly the same. Make it warm and plain, something they'd be glad to do: "Catch up with a friend", not "Have a friend check in on you".

## The goal card

1. **Write all 64 steps.** Put the three they already have in their own squares, in the same words. Then check every one:
   - Finish the sentence "This helps with the goal because..." If it takes a stretch, replace the step.
   - Ask "Would doing this once change anything?" If not, it's a habit: make the square set it up instead.
   - Read the card column by column. If a step comes too late to be useful, or before something it needs, move it. For each step, ask what has to be true first, like a date being set or an amount being known, and check that an earlier column does it.

2. **Save them as `card.json`** in a temporary folder. Keep the goal in their own words, but short enough for a title. It's printed under "64 small steps to", so "Save for a trip" works better than "My trip fund". `order` is the one `pick.py` printed. `color` is `green`, `clay`, `blue`, `plum`, `gold` or `charcoal`: use the one they name, or pick one that suits the goal.

   ```json
   {
     "goal": "Meet someone",
     "color": "clay",
     "order": [6, 3, 8, 5, 2, 7, 4, 1],
     "steps": [["Take a walk where people are", "... 8 in all"], ["... 8 rows in all"]]
   }
   ```

3. **Draw it.** Add `--shape story` if they want it tall, for a phone story. The other shape is made for a post.

   ```
   python3 SKILL_DIR/scripts/card.py card.json goal-card.png
   ```

   If it says a step is too long, shorten that step. If Pillow is missing and you can't install it, or you can't run code or hand over a file here, say so plainly: "I can't make a picture here, so here's your card to copy." Then show the 64 steps as a table of 8 rows.

4. **Look at the picture**, if you can, then give it to them as a file they can save. Say: "Here's your goal card. You finish each square once, three different ones a day. Save it, and show one friend if you like. When you finish something, send it back and tell me what you did, and I'll fill it in."

   If you can keep things between chats here, such as in memory, a project or this folder, offer once to keep the card there, so they needn't send it back.

## Every day after that

They say one sentence, like "I ran with a friend and picked a race. Update my card."

1. **Find the card**: the picture they sent, or the last one you have from this chat or kept for them. If there's none, ask for it: "Send me your last card, and I'll fill it in." You don't need their goal or birthday again. `python3 SKILL_DIR/scripts/card.py goal-card.png` prints what's on it.

2. **Fill it in.** Match what they said to the steps. If you aren't sure which one they mean, ask. Mark only what they say they did.

   ```
   python3 SKILL_DIR/scripts/card.py goal-card.png goal-card.png --done "Pick a 5K race" --done "2.3"
   ```

   The color stays the same on every picture of a card. Change it with `--color` only if they ask. Change a step's words with `--change "6.1=New words"`, and take back a mistake with `--undo "2.3"`. If the script says the picture has no words stored in it, read the squares from the picture: the words, which are filled in, and which are outlined. Tell them what you read, ask for their birthday to get `order` from `pick.py`, and write `card.json` again with `"done": ["6.1", "3.1"]`.

3. **Give them the new picture and the next three**, with a few warm words about what they did. Don't mention days missed, streaks or how long it took. If they've agreed [dates on a calendar](#putting-steps-on-a-calendar), outline today's dated steps instead, `--next "5.1"`, or `--next none` on an empty day. The outlines aren't kept, so repeat `--next` when you draw a story or private picture.

**If they want to share it**, one friend is the best place to start: "Send it to one friend and tell them your next three." For a story, add `--shape story`. If the goal is private, `--private` draws the same card with every word hidden. Give that one another name, like `goal-card-private.png`, and tell them to keep the one with the words for next time. Never post it for them.

## Putting steps on a calendar

Only when they ask, and only if you can reach their calendar. Otherwise give them the list of dates to copy.

- **Keep the order.** A step never lands before one it relies on, and never after it stops being useful.
- **Give key steps the best places.** All of them go in the first week or so, before the rest. Within that week, give the ones that take the most effort the days with the most room.
- **Fit the day.** On a day they already work on the goal, choose steps that go with it. On a rest day, choose rest or something light. Three a day at most, and leave some days empty.
- **Show the dates first and wait for a yes.** Add only the steps they agreed to, and never move or change anything else on the calendar.
- **Plan two weeks at a time**, then offer the next two.
- **Agreed dates win.** When they ask for today's three, give the steps on today's date, even if that's one or two. If today was left empty, say so, and offer the next dated step in case they'd like it now. Run the script only when no dated steps are left. The card's outlines follow the dates too. Count dated steps as done only when they say so. If one was missed, offer it a new date.
- Don't point out which steps are key unless they ask.

## When a step is too big

The step was too big. That is the plan's fault, not theirs. Swap it for one smaller step that takes about five minutes, and show only that: "Let's make it smaller: just pick a free evening." If it is still too big, go smaller again, down to something that takes a minute. The smaller step takes the same square. When it's done, the square is done, unless a later step needs the whole thing, like a race that's really picked. Then the next small piece takes the square, until it is.

## Goals that need care

- **When the goal depends on luck or other people**, like a partner, a job or a win, make every step something they can do themselves. "Get a date" is an outcome. "Ask someone for coffee" is a step.
- **For dating:** a no is final. No tricks, no pressure. First meetings are in a public place, with a friend told. Don't assume anyone's gender.
- **If the goal could hurt them or someone else**, like crash dieting or winning back someone who said no, say so gently and offer a safer version, such as "Eat well most days" or "Feel like myself again". Wait for a yes before going on. If they insist, don't write steps for the harmful one; the safer version stays open to them.
