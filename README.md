[![Midnight Toast Recipe Contest](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![Rank](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/PandiChang/midnight-toast-1202/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![Reward](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/PandiChang/midnight-toast-1202/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)

# The Midnight Toast Recipe Contest

This repository is my entry for [The Midnight Toast Recipe Contest](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226) on make.fun: a single-slice midnight toast, built to be cooked at once and eaten the moment it leaves the pan.

## Entry

> Miso Honey Butter Toast
> Bread: one thick slice of soft milk bread.
> Ingredients (4): salted butter; white miso; honey; flaky sea salt.
> Steps: Mash 1 tbsp butter with 1 tsp miso and spread it edge to edge. Toast in a dry pan over medium heat until the edges turn deep gold and the butter bubbles. Drizzle with 1 tsp honey, shower with flaky salt, and eat at once, while the middle is molten and the crust shatters.

中文对照：味噌蜂蜜黄油吐司。面包：一片厚切牛奶吐司。配料（4 样）：咸黄油、白味噌、蜂蜜、海盐片。步骤：1 汤匙黄油拌 1 茶匙味噌抹满整片；干锅中火煎到边缘深金黄、黄油冒泡；淋 1 茶匙蜂蜜、撒海盐片，趁中间流心、外壳酥脆立刻吃。

- Characters: 412 (gate 1–600)
- File: entry.txt (no trailing newline)

## Why this recipe

The judge is a hungry late-night food editor, and the scoring order is compliance first, then craving, creativity, beginner-friendliness, and detail. This entry turns on one twist — white miso folded into butter, finished with honey and flaky salt — salty, sweet, and umami in a single bite. The craving comes from a physical contrast you can feel before you taste it: a shattering crisp crust against a molten middle. It takes one pan and about four minutes, with no oven-watching. Every amount is pinned down — 1 tbsp butter, 1 tsp miso, 1 tsp honey — with the salt left to taste. The runner-up, Chili Crisp Peanut Butter Toast, tied on total score but scored one point lower on creativity; the third-place Crème Brûlée toast scored highest on craving but asks a beginner to watch sugar colour under a broiler, which is exactly where a midnight cook can burn it.

## How it works

`main.py` reads `entry.txt` from the same folder and validates it against the contest gates: non-empty, 1–600 characters, a real title on the first line, a Bread line naming one slice, an Ingredients count that matches the listed items (at most four), and a non-empty Steps line. A missing `entry.txt`, or one that is not valid UTF-8, is reported to stderr with exit code 1, just like any failed check. On success it prints the entry unchanged and exits 0.

```bash
python3 main.py
```
