# Cold Brew Concentrate — 110g Coffee, 880g Water, 16 Hours, Dilute 1:1

[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![make.fun rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/moraclem/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![make.fun reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/moraclem/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

Bounty: https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f

## What it does

`main.py` writes one home cold brew concentrate recipe (at most 180
characters) to `/output/entry.txt`, creating `/output` first if needed.
It uses only the Python standard library.

## The formula

- **Ratio:** 110g coarse-ground coffee to 880g cold filtered water,
  a 1:8 coffee-to-water weight ratio — strong enough to count as a
  concentrate, not a ready-to-drink brew.
- **Steep:** put coffee and water in a jar, stir for 30 seconds so
  every ground is wet, cover it, and refrigerate for 16 hours. Cold,
  slow extraction keeps the cup sweet instead of harsh.
- **Strain:** pour through a paper filter and let it drip on its own.
  Never squeeze or press the grounds.
- **Dilute:** mix the concentrate 1:1 with water (or pour it over ice
  at the same ratio) before drinking.
- **The bitterness secret:** sift the fine dust out of the grounds
  before steeping. Fines have far more surface area, so they
  over-extract long before the coarse pieces do and drag bitter,
  muddy flavors into the jar. Removing them keeps the concentrate
  clean and balanced.

## Why these numbers

A 1:8 steep diluted 1:1 lands near a normal drinking strength while
keeping the concentrate shelf-friendly in the fridge. Sixteen hours
in the cold is long enough for full extraction of coarse grounds
without the flat, bitter edge that longer steeps bring. Every step
is a weight, a time, or a ratio, so a beginner with a kitchen scale
and a jar gets the same cup twice.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
