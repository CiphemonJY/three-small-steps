# Three Small Steps

**A bingo card for your goal. Your AI writes it, then gives you three squares to start with today.**

<p align="center">
  <img src="examples/run-my-first-5k.png" width="480" alt="A goal bingo card headed Run my first 5K. Sixty-four squares each hold a small step, such as Walk ten minutes, Invite a friend and Pick a race. Three are outlined as My first three: Run a bit, walk a bit; Lay out your clothes; Read for fun.">
</p>

Big goals and New Year's resolutions are easy to set and hard to start. So tell your AI the goal, and it cuts it into 64 small squares.

- **You get your own card** as a picture to save, share or print. Color in a square whenever you finish one.
- **You only do three a day.** The other 61 can wait.
- **Too big? It gets smaller.** Say so, and your AI swaps that step for one that takes five minutes.
- **It's free**, and it works for almost any goal.

## Get it

### Just try it

Copy this into any AI chat app and change the first line. There's nothing to install.

```
My goal: run my first 5K

Make me a goal bingo card: 64 small steps toward my goal, as a table with 8 rows of 8. Give each row its own theme: 1 body, 2 people, 3 doing the thing itself, 4 sharing and asking, 5 results, 6 focus, 7 learning, 8 rest. Each step starts with a verb, is under 30 characters, takes less than an hour, and sounds like something I'd be glad to do. Then pick three squares from three different rows for me to do today. Don't let me choose. If I say one is too big, make it smaller.
```

You'll get your card as a table. For the picture, add the skill.

### Add it to Claude

A skill is a small set of instructions your AI keeps. It takes about two minutes, and it's easiest on a computer.

1. **[Download three-small-steps.zip](https://github.com/CiphemonJY/three-small-steps/raw/main/three-small-steps.zip).** Leave it zipped. If your computer unzips it by itself, as Safari does, zip the `three-small-steps` folder again.
2. In [Claude](https://claude.ai), open **Settings**, then **Capabilities**, and turn on **Code execution and file creation**. It may be called **Create and edit files**.
3. Click **Plugins** in the sidebar, then **Add**, then **Upload plugin**, and choose the zip. If your sidebar says **Customize** instead, go to **Skills**, click **+**, then **Create skill**, then **Upload a skill**.
4. Start a new chat and say: **"Make me a goal bingo card."**

It works on the free plan. Menus move around, so if yours look different, see [Claude's own steps](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### Other apps

Gemini takes the same zip on its website: open the menu, then **Customize**, **Skills**, **Create**, **Upload** ([Google's steps](https://support.google.com/gemini/answer/17094296)). We haven't tried it there yet. If an app can't draw the picture, you'll still get the card as a table.

For Claude Code and other coding agents:

```
npx skills add CiphemonJY/three-small-steps
```

## What it's like

> **You:** I want to meet someone this year.
>
> **AI:** Good goal. When's your birthday? It picks where today's steps come from.
>
> **You:** May 20, 1990
>
> **AI:** Your goal: Meet someone. Here are your three for today.
> 1. Do a hobby for 20 minutes
> 2. End one stale chat kindly
> 3. Mute the apps for tonight
>
> If one feels too big, tell me and I'll make it smaller. Want your whole bingo card as a picture?

## The board

The card and the three steps start fresh in every new chat. A Notion board that remembers you is on its way, with boxes to tick and a calendar. It will be a paid extra, and the link will be here when it's ready. Everything on this page is free and works without it.

## How does it choose?

By your birthday. Your Chinese birth chart (BaZi) and a tarot card for the day pick three of the eight rows, and your AI picks a step from each.

It's superstition, and it does two useful things:

- **It gives you somewhere to start.** Sixty-four squares have no natural order, and that is where people get lost.
- **It keeps you honest.** Left to ourselves, we pick the comfortable one again and again. Your birthday doesn't know which one that is.

The rows are picked by code, not by the AI: same birthday, same day, same three rows. If you'd rather not give your birthday, say so and it will use a stand-in.

## Good to know

- This is a nudge, not a prediction. It won't tell you anything about your health, money or future.
- The skill sends nothing anywhere and keeps only the picture you asked for. Your birthday isn't on it. Your AI app sees what you type under its own privacy terms.
- The card's built-in font covers English and Western European languages. Others depend on the fonts where your AI runs.

## For developers

The skill is in [skills/three-small-steps](skills/three-small-steps): one page of instructions and two short Python scripts. `card.py` needs Pillow. Run the tests with `python3 -m unittest discover tests`, and rebuild the zip with `python3 build_zip.py`.

Code: MIT. Font: [Zen Kaku Gothic New](https://github.com/googlefonts/zen-kakugothic), SIL Open Font License.

---

Made by [CiphemonJY](https://github.com/CiphemonJY). More projects there.
