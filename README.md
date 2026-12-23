# Three Small Steps

**Don't know where to start? Start with three small things. Then show a friend.**

<p align="center">
  <img src="examples/run-my-first-5k.png" width="480" alt="A goal card headed 64 small steps to Run my first 5K. Eight rows of eight squares each hold a small step, such as Walk for ten minutes, Pick a 5K race and Pack your race bag. Three are outlined with the words Start here: Run a bit, walk a bit; Choose your run days; Take a rest day.">
</p>

Big goals and New Year's resolutions are easy to set and hard to start. Tell your AI the goal, and it cuts it into 64 small steps on one card.

1. **Make your card.**
2. **Do three small things.** The other 61 can wait.
3. **Show a friend.**
4. **Come back tomorrow** and watch it fill in.

What makes it work:

- **You get your own goal card** as a picture to save, share or print, in a color you like.
- **Key steps come first**, and the rest follow in an order that makes sense. You pick a race before you pack for it. If your AI is connected to your calendar, ask it to find days for them.
- **It fits you.** Your AI uses what it already knows about you, or asks a couple of short questions.
- **Too big? It gets smaller.** Say so, and your AI swaps that step for one that takes five minutes.
- **It's free**, with nothing to buy, and it works for almost any goal.

## Get it

### On your phone, with nothing to install

**[Make a card](https://ciphemonjy.github.io/three-small-steps/)**

The page gives you a message for your AI. Paste it into any AI chat app, such as Claude, ChatGPT or Gemini, answer its questions, and paste its list back. You get your card and your first three steps. Tap a square when it's done, and save the new picture to share. Nothing you type on the page is sent anywhere.

<details>
<summary>The message, if you'd rather copy it from here</summary>

```
My goal: run my first 5K

First, tell me in two lines what you already know about me that could help, so I can correct it, and wait for my answer. If you know nothing about me, ask me up to three short questions instead, one at a time. Don't guess.

Then cut my goal into 64 small steps that fit me: 8 areas with 8 steps each. The areas are always about my goal: 1 getting my body ready for it, 2 people who can help, 3 doing it, 4 telling and asking people, 5 milestones, 6 making time for it, 7 learning how, 8 recovering and enjoying it. Step 1 of each area is its key step. I'll do step 1 of every area before step 2 of any, and so on, so no step may need one with the same step number or a later one. Each step starts with a verb, is under 30 characters, is small enough for an ordinary day, and sounds like something I'd be glad to do. No two are the same. A stranger should see how every step helps with my goal, so check all 64 and replace any that don't. If my goal is a broad one, everyday steps are fine. Leave out anything private, because I may share this.

Write them in one code block that I can copy. Its first line is "Goal: " and my goal in a few words. Then come 64 lines, each with the area, a dot, the step number and the step, like this:
1.1 Walk for ten minutes
No emoji, and nothing else in the block.

Don't pick where I start. Tell me to paste the block at ciphemonjy.github.io/three-small-steps, which draws my card and gives me my first three. If I ever say a step is too big, give me one that takes five minutes.
```

</details>

### Add it to Claude

With the skill, your AI makes the card itself, with no pasting back and forth. A skill is a small set of instructions your AI keeps. It takes about two minutes, and it's easiest on a computer.

1. **[Download three-small-steps.zip](https://github.com/CiphemonJY/three-small-steps/raw/main/three-small-steps.zip).** Leave it zipped. If your computer unzips it by itself, as Safari does, zip the `three-small-steps` folder again.
2. In [Claude](https://claude.ai), open **Settings**, then **Capabilities**, and turn on **Code execution and file creation**. It may be called **Create and edit files**.
3. Click **Plugins** in the sidebar, then **Add**, then **Upload plugin**, and choose the zip. If your sidebar says **Customize** instead, go to **Skills**, click **+**, then **Create skill**, then **Upload a skill**.
4. Start a new chat and say: **"Make me a goal card."**

It works on the free plan. Menus move around, so if yours look different, see [Claude's own steps](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### Other apps

Gemini takes the same zip on its website: open the menu, then **Customize**, **Skills**, **Create**, **Upload** ([Google's steps](https://support.google.com/gemini/answer/17094296)). We haven't tried it there yet. If an app can't draw the picture, it can write the list for [the page](https://ciphemonjy.github.io/three-small-steps/) instead.

For Claude Code and other coding agents:

```
npx skills add CiphemonJY/three-small-steps
```

## Every day after that

On the page, tap what you finished and save the new picture. With the skill, send your AI your last card with one sentence:

> I picked a race and ran with a friend. Update my card.

You get today's card back, with those squares filled in and the next three outlined.

<p align="center">
  <img src="examples/run-my-first-5k-day-5.png" width="400" alt="The same goal card a few days later. It says 14 of 64 at the top. Fourteen squares are filled in and three are outlined with the words Next up: Stretch your calves, Tell a friend you ran, Mark race day.">
</p>

- **Keep the newest picture.** Your card is the memory, so the last one is all you need. The page and the skill can both open it. In the same chat, you don't even need to send it.
- **Use the original file.** The page can't open screenshots or pictures saved from social media. Your AI usually can, by eye, so check the squares.
- **It counts squares, not days.** Miss a week and nothing on the card changes.

## Show a friend

It's easier to keep going when someone knows.

- **Send your card to one friend** and tell them your next three. That's enough.
- **Better, make one each.** Every card has this page's address at the bottom, so they can start their own.
- **Posting it?** Pick the tall one, or ask your AI for it "as a story". It's a new picture every time.
- **Private goal?** Hide the words, or ask for it "with the words hidden". Friends see the squares fill in, not what they say.

## What it's like

> **You:** I want to meet someone this year.
>
> **AI:** Good goal. Do you already have a plan for it, or are we starting fresh?
>
> **You:** Starting fresh.
>
> **AI:** What usually gets in the way?
>
> **You:** I'm shy, and I work late.
>
> **AI:** Got it: small groups, and days when you're off. When's your birthday? It sets the order your steps come up in.
>
> **You:** May 20, 1990
>
> **AI:** Your goal: Meet someone. Here are your three for today.
> 1. Pick a day off to go out
> 2. Say hi in one small group
> 3. Take yourself somewhere fun
>
> If one feels too big, tell me and I'll make it smaller. Want your goal card, with all 64 steps, as a picture?

## What you just learned

You can use AI this way for almost anything, not just goals.

1. **Give it background.** "I work late and I'm shy" gets you a better answer than "help me meet people".
2. **Ask what it's assuming.** Then correct it. It can be wrong and still sound sure.
3. **Ask for a smaller step.** "That's too much, what's the first five minutes?" works on taxes, too.
4. **Keep private things private.** Leave out what you wouldn't want saved or shared.

## How does it choose?

Key steps come first. After that, each step waits for the ones it needs. That still leaves several that could go first, and your birthday settles it: your birth day's place in the 60-day cycle of the Chinese calendar, the one behind BaZi birth charts, puts the eight parts of your goal in an order.

It's superstition, and it does two useful things:

- **It gives you somewhere to start.** With 64 steps in front of you, choosing is where people get lost.
- **It keeps you honest.** Left to ourselves, we pick the comfortable one again and again. Your birthday doesn't know which one that is.

The three are picked by code, not by the AI: same birthday, same order. If you miss a few days, nothing is skipped: tell your AI what's done, and the next three pick up from there. If you'd rather not give your birthday, say so and it will use a stand-in.

## Good to know

- This is a nudge, not a prediction. It won't tell you anything about your health, money or future.
- The skill sends nothing anywhere and keeps only what you ask for: the picture, drawn from a temporary file of your steps, or dates on your own calendar. The picture file also holds the words on the card and the order of its rows, so your AI can pick up from it. Your birthday isn't in it, and a card with the words hidden holds no words at all. Your AI app sees what you type under its own privacy terms.
- The page keeps your card in your own browser, and nowhere else. It doesn't keep your birthday.
- The card's built-in font covers English and Western European languages. Others depend on the fonts where your AI runs.

## For developers

The skill is in [skills/three-small-steps](skills/three-small-steps): one page of instructions and two short Python scripts. `card.py` needs Pillow. The page is one file, [docs/index.html](docs/index.html), with no build step. Run the tests with `python3 -m unittest discover tests`, and rebuild the zip with `python3 build_zip.py`.

Code: MIT. Font: [Zen Kaku Gothic New](https://github.com/googlefonts/zen-kakugothic), SIL Open Font License.

---

Made by [CiphemonJY](https://github.com/CiphemonJY). More projects there.
