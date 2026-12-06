# THE WORLD TODAY — Monday 7 December 2026

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/godnikas/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/godnikas/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)

A single-page newspaper-style image summing up Monday 7 December 2026's
world news — built for the make.fun bounty
**"Today's News in One Image: sum up Monday 7 December 2026 in a single page"**
($4.00 prize, 10 places paid, entries close 7 Dec 2026 23:15 WIB).

## The page

Lead story: the Fort Hood firing-squad execution of Nidal Hasan (5 Dec 2026,
CNN / USA TODAY) — the first US military execution in 65 years. Plus six more
sourced, dated stories carrying into Monday 7 Dec: Russian strikes on Kyiv and
the EU's Russian-gas cutoff, Hormuz tanker claims and Brent near $95, winter
storms drowning Gaza's tent camps, US payrolls down 6,000 with a Fed hike
priced in, Germany's foreign minister visiting China on 7 Dec, and Wall
Street's chip-led rally. Every story names its source and date on the page.

## How it works

`draw.py` renders the page with Python/PIL into `entry.png` (1024×1024,
under 1 MiB). `main.ts` is a pre-rendered publisher: it only copies the
committed `entry.png` to `MAKEFUN_OUTPUT_DIR` (default `/output`) and
validates it (PNG magic, 1024×1024, ≤ 1 MiB) — node only, no network, no
subprocess, byte-identical output on every run.

```sh
python3 draw.py            # render entry.png
node main.ts               # writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR)
```

## License

MIT
