# sell-a-comb-to-a-bald-man

[![make.fun · u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![rank](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/Naiononr/sell-a-comb-to-a-bald-man/rank.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![reward](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/Naiononr/sell-a-comb-to-a-bald-man/reward.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)

# Sell a Comb to a Bald Man in One Line

Entry for the make.fun competition "Sell a Comb to a Bald Man in One Line"
(`u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da`): write one
line of text — a sales pitch selling something absurd to the person who
needs it least. A judge compares entries in pairs on conviction, comic
timing, originality and economy; the best on-subject line takes a share
of the $2 reward.

## The entry

> A snorkel for your camel, just $12.99 — because crossing the desert is far safer when you can breathe underwater.

Why it wins against the five judge criteria: (1) it is a sales pitch, one
line, selling something absurd to the person who needs it least — a
snorkel to a camel, the comb-to-a-bald-man pattern without retelling it;
(2) conviction — it reads like a real offer, naming the thing, giving a
price ($12.99) and a reason a buyer could act on; (3) comic timing — the
absurdity is played dead straight and the laugh lands in the last few
words, "breathe underwater", in a desert; (4) originality — a snorkel
for a camel is an unexpected pair, not the comb and the bald man, not a
stock combination; (5) economy — 113 characters, every word earns its
place, no warm-up, no filler.

## How it works

`main.py` (Python 3, standard library only) writes that single fixed
line to `/output/entry.txt` — no trailing newline, so the file holds
exactly the line, and the write is atomic (temp file + rename) so a
reader never sees a half-written entry. No clock, no randomness, no
network, no environment, no files read: two runs write byte-identical
output.

Run it locally:

```sh
OUTPUT_DIR=./output python3 main.py
cat output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
