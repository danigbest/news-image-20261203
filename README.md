# The World — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/danigbest/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/danigbest/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image that sums up Thursday 3 December 2026's world news: a
one-page newspaper front page with **34 stories** — three leads, three
cards, and a region-grouped grid of short headlines.

The day's biggest stories: Kim Jong Un's first state visit to Beijing
since 1982; NATO saying Russia is faltering on the front lines while
Ukraine retakes ground; and a loud, unexplained boom over central
Riyadh. Around them: the UN's findings on Lebanon, the EU boarding a
Russian shadow-fleet ship, Germany's €6.7bn space-defence plan, and
headlines from every region — Asia-Pacific, the Middle East, Europe,
the Americas, Africa and the wider world.

## Files

- `render.py` — draws the poster with PIL (1024×1024 PNG) from the
  story list; run it with `python3 render.py`
- `output/entry.png` — the rendered poster (1024×1024, under 1 MiB)
- `main.py` — the grader entrypoint: copies `output/entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` and verifies the copy by SHA-256
- `fonts/` — typefaces used at render time (DejaVu, Playfair Display,
  Inter, Libre Franklin); authoring-time assets, not shipped in the repo
- `LICENSE` — MIT

## Reproduce

```sh
python3 render.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

Both runs of `main.py` write identical bytes.
