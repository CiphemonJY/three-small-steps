---
name: three-small-steps
description: Turns a goal or New Year's resolution into a goal card, a picture of 64 small steps to save and share, and gives three of them to start with today. Fills the card in as steps get done, and makes any step smaller when it's too big. Use when the user names a goal or resolution, asks for a goal card, says what they finished or "update my card", sends a picture of a goal card, has too much to do and wants a starting point, or asks "what are my three today". Not for being stuck on code or a technical problem.
---

# Three Small Steps

A goal is easy to set and hard to start. This cuts it into 64 small steps, the most important first, and gives three to do today. Finishing the steps is how the user gets there. Their birthday settles which part of the goal comes first when several could. That gives a starting point where there is none, and keeps people from always picking the comfortable one.

## Rules

- **Write for someone who is already overwhelmed.** Ask one thing at a time. Keep every reply to about six short lines, not counting the three steps. Never ask why something wasn't done. Don't guess at a condition, an age or a gender.
- Keep nothing for later except what they ask for: the card picture, or dates on their own calendar. The birthday goes to `pick.py` and nowhere else, never on the card.
- Never choose the three yourself. Run the script, unless they've agreed [dates for single steps](#putting-steps-on-a-calendar). Repeating routines don't count. If a script prints an `error`, fix what it says and run it again.
- **Sharing is part of it, and always their choice.** Showing one friend helps people come back. Offer it once, and never post or send anything for them.
- It is a nudge, not a prediction. Never promise a result, and make no claims about health, money, relationships or fate.
- "Key steps come first, and your birthday sets the order of the rest" is enough explanation. If they ask how, tell the truth: it uses their birth day's place in the 60-day cycle of the Chinese calendar, the one used for BaZi birth charts. It's superstition, and the code only uses it to choose.

The scripts need Python 3. `SKILL_DIR` is the folder holding this file. If `python3` isn't found, try `python`.

## Today's three

Go through these one at a time, and skip any they already answered.

1. **"What's your goal or resolution?"** If they aren't sure, use "Feel good and finish one thing".

2. **The interview.** See [Make it fit them](#make-it-fit-them). No steps and no card before it.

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

**When they've done some**, or come back another day, show the next three. With a card, see [Every day after that](#every-day-after-that). Without one, run `pick.py` again with every square they have finished so far, `--done "6.1 3.1"`. Unfinished ones simply come round again. Don't remark on it, until the same step has come up three times, or fewer than three come back because it's holding up the rest. Then ask once: "Too big, wrong time, or doesn't matter to you?" Make it smaller, or write a better one for that square. A "3 times this week" step is meant to stay open for days: list it with "still going, no rush", and don't ask why. If none come back, all 64 are done. See [When the card is full](#when-the-card-is-full).

**If they want different ones**, say yes, one at a time: "Sure. Which one isn't for you?" Then write another step for the same square. Staying in the same three squares is what keeps people from always picking the easy one, and you can say so if they ask.

## Make it fit them

Two people with the same goal should get clearly different cards.

So interview them before you write a single step, even if they asked for a card straight away. Start with: "A few quick questions first, one at a time. Say 'just make it' whenever you've had enough." Then find out:

- what reaching it looks like, and by when. For a broad goal like "Improve my life", what better would look like
- why it matters to them now
- where they're starting from, and any plan they already have
- what they've tried, and what got in the way
- what a normal week looks like, and when they're free
- what they have to work with: gear, money, people
- what to avoid, like injuries or things they hate

How to ask:

- **One short question at a time**, in a friendly way. Wait for each answer. One question can cover two of these when it's natural.
- **Skip what you already know**, from this chat, memory, past chats or a project. Say what you're using, so they can correct it: "I remember you work evenings and have a bike." Never pretend to remember something.
- **Follow up once when an answer is vague.** To "get fit", ask "What would you like to be able to do?" If it's still vague, move on.
- **Say why when it's personal:** "Any injuries I should plan around? It won't go on the card."
- **Then say what you heard** in three or four lines, and wait for a yes: "Did I get that right?"

**If they say "just make it"**, or seem worn out by the questions, stop asking. Use what you have and gentle, sensible guesses, say in one line what you guessed, and make the card. Skip the yes, and the birthday too if you don't have it. Only one question can't be skipped: for a weight, food or body goal, ask about their health first.

**If they already have a plan**, build around it. Don't replace it. Use fewer steps for making a plan, and more for starting it, sticking with it and adjusting it.

**Keep private things off the steps**, because people share the card: health, money trouble, relationships, where they live or work, and dates or times from their schedule. Let them shape the steps, but word each step so it gives nothing away: "Do the gentle version", not "Rest your bad knee". The goal itself is theirs to put on the card, and steps can say what it already says. Friends' names are fine in the chat. Ask before you put one on the card. Never label their personality or guess at a condition.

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

**Columns go in the order the steps are useful.** Column 1 holds the eight key steps, the ones the goal depends on most in each area. They look like every other square on the card. Their weight shows in the order, and in [the dates they get](#putting-steps-on-a-calendar). All eight can be done in the first few days. Everything comes up column by column, three a day, so all 64 take about five or six weeks. A step can rely on any earlier column, never on its own or a later one. "Sign up for the race" sits after "Pick a 5K 8+ weeks away", and "Mark race day" long before "Pack your race bag". If the goal's date is months away, write late steps that work any time, like "Write a race bag list".

**Every step helps with this goal, and a stranger reading the goal and that one square would see how.** Bend the row to fit the goal, never the other way round. For "Run my first 5K", row 8 is "Put your legs up", not "Read for fun". For "Save for a trip", row 1 is "Plan a week of lunches", not "Stretch your back". If the goal itself is broad, like "Improve my life", everyday steps such as calling a friend or clearing one drawer do fit.

**Each row grows one small habit that serves the goal**, so the habits stay when they get there. Most squares are real practice, not picking or planning. Start small enough for anyone, come back to the same few basics, a little harder each time, and end with something that takes real effort:

> Put shoes by the door · Walk for five minutes · Walk for ten minutes · Walk 3 times this week · Walk for 20 minutes · Walk up a hill · Walk 5 times this week · Walk for 45 minutes

- **They can start any square right away**, without asking "which one?" or "what does that mean?". Name the real skill, project or place: "Learn three chords", not "Go over the basics". Use what you know about them, or make a sensible pick they can swap.
- **At most two squares in a row are for choosing or setting up**, not counting one-time jobs. "Pick a skill" isn't needed when you can name it.
- **Raise it gently**, so it stays safe for a beginner: no big jumps, and real rest for anything physical.
- **Every square can be finished.** "Walk 3 times this week", never "Walk every day". For something so small that once changes nothing, set it up instead: "Put water on your desk", not "Drink a glass of water".
- **One-time jobs the goal needs**, like signing up for a race, go in the column where they're useful. A row may be mostly these when the goal calls for it. If the goal has a finish, like a race, it goes in column 8.
- **Squares that take a week go in columns 4 to 8, at most two in a column**: "Walk 3 times this week", "5 nights in bed on time". They stay open for days while the other steps move on. One in a row is plenty, and some rows need none. Only the habit the goal depends on most gets a second, harder one.

**A good step** starts with a verb, fits a small square (about 22 characters, 30 at most, no word over 11 letters), is small enough for an ordinary day or, for a weekly one, an ordinary week, and is clearly done or not done. No emoji. No two the same or nearly the same. Make it warm and plain, something they'd be glad to do: "Catch up with a friend", not "Have a friend check in on you".

## The goal card

1. **Write all 64 steps.** Put the three they already have in their own squares, in the same words. Then check every one:
   - Finish the sentence "This helps with the goal because..." If it takes a stretch, replace the step.
   - Read each row across. You should be able to name its habit, and see it start tiny and end with real effort.
   - Read each square as if you'd never seen the goal's world. If you'd ask "which one?" or "how much?", name it.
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

   If it says a step is too long, shorten that step. If Pillow is missing and you can't install it, or you can't run code or hand over a file here, say so plainly: "I can't make a picture here, but this page can. Copy the list and paste it at ciphemonjy.github.io/three-small-steps." Then write the list in one code block: "Goal: Meet someone" on the first line, then 64 lines like `1.1 Take a walk where people are`, each with the row, a dot, the column and the step. Tell them to put in their birthday there too, or leave it empty if they'd rather not say, so the order stays the same.

4. **Look at the picture**, if you can, then give it to them as a file they can save. Say: "Here's your goal card. You finish each square once. Together they build habits that last. Save it, and show one friend if you like. When you finish something, send it back and tell me what you did, and I'll fill it in."

   If you can keep things between chats here, such as in memory, a project or this folder, offer once to keep the card there, so they needn't send it back.

5. **Offer the routines**, in one line: "Want me to put two or three of these on your calendar, like a walk on Monday, Wednesday and Friday?" See [Putting steps on a calendar](#putting-steps-on-a-calendar). If you can't reach one: "Want a simple weekly plan to copy?" If they say no, leave it there.

## Every day after that

They say one sentence, like "I ran with a friend and picked a race. Update my card."

1. **Find the card**: the picture they sent, or the last one you have from this chat or kept for them. If there's none, ask for it: "Send me your last card, and I'll fill it in." You don't need their goal or birthday again. `python3 SKILL_DIR/scripts/card.py goal-card.png` prints what's on it.

2. **Fill it in.** Match what they said to the steps. If you aren't sure which one they mean, ask. Mark only what they say they did.

   ```
   python3 SKILL_DIR/scripts/card.py goal-card.png goal-card.png --done "Walk for ten minutes" --done "2.3"
   ```

   The color stays the same on every picture of a card. Change it with `--color` only if they ask. Change a step's words with `--change "6.1=New words"`, and take back a mistake with `--undo "2.3"`. If the script says the picture has no words stored in it, read the squares from the picture: the words, which are filled in, and which are outlined. Tell them what you read, ask for their birthday to get `order` from `pick.py`, and write `card.json` again with `"done": ["6.1", "3.1"]`.

3. **Give them the new picture and the next three**, with a few warm words about what they did. Don't mention days missed, streaks or how long it took. If they've agreed [dates for single steps](#putting-steps-on-a-calendar), outline today's dated steps instead, `--next "5.1"`, or `--next none` on an empty day. The outlines aren't kept, so repeat `--next` when you draw a story or private picture.

**If they want to share it**, one friend is the best place to start: "Send it to one friend and tell them your next three." For a story, add `--shape story`. If the goal is private, `--private` draws the same card with every word hidden. Give that one another name, like `goal-card-private.png`, and tell them to keep the one with the words for next time. Never post it for them.

## Putting steps on a calendar

Offer it once the card is made, and add nothing without a yes. What goes on is a few repeating routines, never all 64 squares.

- **Suggest two or three routines** that carry the practice squares, like "Walk, Monday, Wednesday and Friday at 6, 20 minutes". Use the times they gave you in the interview, and leave some days empty. One routine can finish several squares, so three runs a week is plenty for a running goal.
- **Look for clashes first** if you can see their calendar. Move your routine, never their plans.
- **Give each one an end date**, about six weeks out, when the card should be nearly full. Offer to renew it then.
- **Show the list and wait for a yes.** Add only what they agreed to. Use plain names with nothing private in them: "Walk", not "Lose weight".
- **If you can't reach a calendar**, write a simple weekly plan they can copy: one line a day, with times.

**If they want single steps on dates too**, like race day:

- Keep the order. A step never lands before one it relies on, and never after it stops being useful.
- Put the column 1 steps in the first week or so, the hardest ones on the days with the most room. Three a day at most, two weeks at a time.
- Agreed dates win. When they ask for today's three, give the steps on today's date, even if that's one or two. If today was left empty, say so, and offer the next dated one. Run the script only when no dated steps are left. The card's outlines follow the dates too. If one was missed, offer it a new date.

Count a step as done only when they say so.

## When a step is too big

The step was too big. That is the plan's fault, not theirs. Swap it for one smaller step that takes about five minutes, and show only that: "Let's make it smaller: just pick a free evening." If it is still too big, go smaller again, down to something that takes a minute. The smaller step takes the same square. When it's done, the square is done, unless a later step needs the whole thing, like a race that's really picked. Then the next small piece takes the square, until it is.

## When the card is full

Celebrate first. Then ask one thing: "Which of these do you want to keep doing?" Offer a next card that carries those on: the habits they kept, a little harder, and the next piece of the goal or a new one. Keep their `order`, and give it a new file name so the full card stays theirs.

## Goals that need care

- **When the goal depends on luck or other people**, like a partner, a job or a win, make every step something they can do themselves. "Get a date" is an outcome. "Ask someone for coffee" is a step.
- **For dating:** a no is final. No tricks, no pressure. First meetings are in a public place, with a friend told. Don't assume anyone's gender.
- **For weight, food or body goals:** squares are things they do, like "Cook dinner at home 3 times", never pounds, calories or weigh-ins. No fasting, crash diets or skipped meals. Ask in the interview about health conditions, medicines, pregnancy and injuries, and suggest a doctor first when any of those matter. Keep the pace realistic: a pound or two a week at most, so say plainly when a goal like "Lose 30 pounds" will take months and more than one card. If they may already be a healthy weight, or describe skipping meals, purging, bingeing or fear of eating, don't write a weight-loss card. Say so kindly, offer strength, energy or feeling better instead, and suggest a doctor or an eating disorder helpline.
- **If the goal could hurt them or someone else**, like crash dieting or winning back someone who said no, say so gently and offer a safer version, such as "Eat well most days" or "Feel like myself again". Wait for a yes before going on. If they insist, don't write steps for the harmful one; the safer version stays open to them.
