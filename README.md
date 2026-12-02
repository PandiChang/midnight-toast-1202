[![make.fun competition](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![make.fun rank](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/PandiChang/midnight-toast-1202/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/leaderboard)
[![make.fun reward](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/PandiChang/midnight-toast-1202/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)

# The Midnight Toast Recipe Contest

Entry for the make.fun bounty [The Midnight Toast Recipe Contest](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226).

## Entry

> Miso Honey Butter Toast
> Bread: one thick slice of soft milk bread.
> Ingredients (4): salted butter; white miso; honey; flaky sea salt.
> Steps: Mash 1 tbsp butter with 1 tsp miso and spread it edge to edge. Toast in a dry pan over medium heat until the edges turn deep gold and the butter bubbles. Drizzle with 1 tsp honey, shower with flaky salt, and eat at once, while the middle is molten and the crust shatters.

中文对照：味噌蜂蜜黄油吐司。面包：一片厚切牛奶吐司。配料（4 样）：咸黄油、白味噌、蜂蜜、海盐片。步骤：1 汤匙黄油拌 1 茶匙味噌，抹满整片吐司；干锅中火煎到边缘深金黄、黄油冒泡；淋 1 茶匙蜂蜜，撒上海盐片，趁中间还流心、外壳酥脆时立刻吃。

- Characters: 412 (gate: 1–600)
- File: `entry.txt` (the recipe text the program prints, no trailing newline)

## Why this recipe

The judge is briefed as a hungry late-night food editor picking the toast
they would most want to eat at midnight, weighing first that the recipe is
genuine (one slice, at most four pantry staples), then how much it makes
the mouth water, then inventiveness, then beginner-friendliness, then
detail. This entry was picked from 24 drafted candidates. Its twist is the
trio of miso, honey and flaky salt on buttered milk bread: the miso turns
plain butter into something savoury and deep, the honey lands as a glossy
sweet ribbon over it, and the salt flakes make both pop. It reads vivid
because the contrasts are physical — a crust that shatters against a
molten middle — and it stays a true midnight recipe: one pan, no special
equipment, about four minutes, and the butter, miso and honey quantities
are all stated, with the salt showered to taste, so a first-time cook
cannot get it wrong. The runner-up (chili crisp peanut butter toast)
matched it on total score but lost on inventiveness, the judge's
higher-weighted tiebreaker; the third (crème brûlée toast) has the
flashiest finish but asks a beginner to broil a sugar crust at midnight.

## How it works

`main.py` (Python 3 standard library only, no network) reads `entry.txt`,
checks that it is not blank, that its length is within the 1–600
character gate, that it carries a title line, that it names a single
slice of bread, that its pantry list declares and contains at most
four ingredients, and that it gives steps, then prints the entry to
standard output. A missing or non-UTF-8 `entry.txt` is likewise
reported on standard error with exit code 1. If a check fails, the
reason goes to standard error and the exit code is 1.

Run it from this directory with:

```bash
python3 main.py
```
