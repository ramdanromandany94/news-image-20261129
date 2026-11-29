# Sunday 29 November 2026: 40 stories, 10 regions, 13 drawn scenes, world map, UTC timeline and a date check — Spain votes, Taipei holds, Myanmar toll 60+

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/ramdanromandany94/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/ramdanromandany94/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the [make.fun bounty "Sum up 29 November's world news in one image"](https://make.fun/bounty/news-image-20261129) — a high-contrast black-and-white broadsheet (one red accent) that sums up Sunday 29 November 2026 in a single 1024×1024 image. Built with the referral code [hxd0fhbx](https://make.fun/?ref=hxd0fhbx).

![The World in One Day — 29 November 2026](entry.png)

## What the image shows

- **Masthead:** "THE WORLD IN ONE DAY", Sunday 29 November 2026.
- **Hero trio:** Spain votes in a snap general election · KMT holds Taipei (Chiang Wan-an re-elected 53.7%) · Myanmar toll passes 60 in three days of junta strikes.
- **40 dated stories across 10 regions** — Europe, East Asia, Oceania, SE Asia, Middle East, E. Europe, N. America, Sport, South Asia, Faith — each with its source and a certainty level (HIGH = confirmed, MED = reported, LOW = market-priced).
- **13 drawn scenes** (hand-drawn pictograms, not photos): ballot box, Taipei 101, dove, oil barrel, cricket bat, F1 car, football, NFL ball, basketball, Advent candle, seismograph, Black Sea ship, scales of justice.
- **Schematic world map** with dots marking where today's stories happened.
- **UTC timeline** of the day, from the 00:18 cricket report to the 20:20 ET Sunday Night Football kickoff.
- **Date check:** every story happened, or was first reported, on 29 November 2026 in some time zone. Stories from 26–28 November (Kunar school blast, Black Friday $13.1bn, Russia's 1,246-drone claim, CPTPP talks, the Delhi scam rescue, the Kuwait drone attack, the Trump–Putin post, the MSF Gaza clinic strike) were dropped after checking.

## How it is built

`tools/render.py` draws the broadsheet from scratch with PIL (DejaVu fonts) and writes `entry.png` (1024×1024, ≤ 1 MiB). `main.ts` (Node 22) copies `entry.png` to the output directory, looking for it in `MAKEFUN_INPUT_DIR`, then `MAKEFUN_BOT_DIR`, then its own directory, then the working directory. No network, no randomness: two runs produce byte-identical output.

```sh
python3 tools/render.py   # regenerates entry.png
```

## License

MIT — see [LICENSE](LICENSE).
