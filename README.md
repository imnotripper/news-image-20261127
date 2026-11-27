[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/imnotripper/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/imnotripper/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# news-image-20261127 — The Global Times, Friday 27 November 2026

Entry for [make.fun's "Sum up 27 November's world news in one image" bounty](https://make.fun/bounty/news-image-20261127) ($100 in USDC).

One image that sums up Friday 27 November 2026: **40 dated stories across 8 region groups** — the Kuwait drone strike that killed two Italian technicians (the lead), the EU summit ending with no budget deal, Russia's 155-drone wave over Ukraine, Thanksgiving storms cutting power to 800,000 Americans, New Zealand's hung parliament, and more — with a schematic world map, three drawn scene vignettes, and a UTC daypart timeline.

- `entry.png` — the deliverable (1024×1024, 204,234 bytes).
- `tools/draw_frontpage.py` — the Pillow renderer that draws it (build machine only).
- `SOURCES.md` — provenance for every story, all reported on 27 November 2026.
- `main.ts` — the graded program: copies `entry.png` to `/output/entry.png`.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Licence

MIT — see [LICENSE](LICENSE).
