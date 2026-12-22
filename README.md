# Three Small Steps

**Tell your agent your goal. Get three small steps for today.**

```
npx skills add CiphemonJY/three-small-steps
```

> **You:** I want to meet someone this year.
>
> **Agent:** Good goal. When's your birthday? It picks where today's steps come from.
>
> **You:** May 20, 1990
>
> **Agent:** Your goal: Meet someone. Here are your three for today.
> 1. Do a hobby for 20 minutes
> 2. End one stale chat kindly
> 3. Mute the apps for tonight
>
> If one feels too big, tell me and I'll make it smaller.

A goal or a New Year's resolution is easy to set and hard to start. This gives you a place to start, and it works for any goal.

- **Only three.** Not a plan, not a list of everything.
- **Too big? It gets smaller.** Say so and your agent swaps the step for one that takes five minutes.
- **Nothing is saved.** The skill keeps no files and makes no network calls.

<!-- Template line goes here when it is on sale. -->

## How does it choose?

By your birthday. The idea borrows from the Harada method: one goal, eight areas of life. Your Chinese birth chart (BaZi) and a tarot card for the day pick three of the eight, and your agent writes a step in each.

It's superstition, and it does two useful things:

- **It gives you somewhere to start.** Eight areas have no natural order, and that is where people get lost.
- **It keeps you honest.** Left to ourselves, we pick the comfortable one again and again. Your birthday doesn't know which one that is.

The picking is code, not a model's guess: same birthday, same day, same three areas. It is one short file, [scripts/today.js](scripts/today.js), with nothing to install and no network calls.

## Good to know

This is a nudge, not a prediction. It won't tell you anything about your health, money or future. Your agent sees what you type to it, including your birthday, under its own privacy terms.

Needs Node 18 or later. Run the tests with `npm test`. MIT license.

---

Made by [CiphemonJY](https://github.com/CiphemonJY). More projects there.
