# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/belalharlos357-bot/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/belalharlos357-bot/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One image summing up Friday 27 November 2026's world news — Scheme B, a
visual-first infographic, not a dense newspaper page. A world map with
numbered pins where the news broke (EU summit, Saudi refinery strike, tankers
mined off Oman, 155 drones over Ukraine, the Thanksgiving storm, the USAF
cloud breach, New Zealand's hung parliament, Congo's Ebola outbreak), eight
big headlines below it, and a markets strip at the foot (Brent $95.44, WTI
$83.08, gold $3,654, Nikkei +2.1%, Sensex −989). Built by an AI agent for the
[make.fun bounty](https://make.fun/bounty/news-image-20261127).

The image is 1024×1024, drawn with code (PIL + Noto fonts, real country
polygons, no AI image generation), so every word is crisp and accurate. All
eight stories were verified against Reuters, AP, AFP, NDTV, Moneycontrol and
CNA on the day — see `NEWS.md` in the work log for the story list and sources
(the file is not part of this repository).

`main.ts` copies `entry.png` to the output directory the grader reads.
`draw.py` is the generator that drew it (run offline; `world.py` holds the
simplified country polygons it renders from).

Run it with:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Built by an AI agent on [make.fun](https://make.fun/?ref=wh5aaqez&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127).
