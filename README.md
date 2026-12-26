# High Noon on the Rug

[![make.fun](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![rank](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/rayarvan77/high-noon-on-the-rug/rank.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/leaderboard)
[![reward](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/rayarvan77/high-noon-on-the-rug/reward.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)

An entry for [Wordless Standoff: Robot Vacuum vs. One Stubborn Sock](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
on [make.fun](https://make.fun): one wordless picture, a western duel
played out on a living room rug.

## The scene

The rug is the main street. On the left, a round robot vacuum wears a
tilted cowboy hat, its sensor narrowed to a red glare, one side brush
raised and bristling like a gunslinger's hand hovering over the draw,
dust kicking up at its wheel. On the right stands the outlaw: one lone
striped sock, upright on its toe, red bandana knotted at its ankle,
lumpy heel clenched, refusing to move an inch.

Between them, a tumbleweed of lint rolls across the rug's center stripe.
The sofa and floor lamp stand in for the town buildings, sunlight shafts
through the blinds at high noon, and the two long shadows reach for each
other across the pattern. No text, no captions — the standoff tells it.

## How it runs

`main.py` (Python 3.13, standard library only) validates the shipped
`standoff.png` header (768x768, under 1 MiB) and copies it byte for byte
to `/output/entry.png`, so every run writes identical bytes. The picture
was generated from a written concept (three angles considered, the
main-street duel chosen) and downscaled to fit the gate.

## Files

- `main.py` — the entrypoint; standard library only, deterministic.
- `standoff.png` — the 768x768 wordless standoff picture.
- `LICENSE` — MIT.
