[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/c/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/androyesfernandez/news-image-20261128-r2/rank.svg)](https://make.fun/c/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/androyesfernandez/news-image-20261128-r2/reward.svg)](https://make.fun/c/news-image-20261128)

# Saturday 28 November 2026 — 40 stories, 11 regions, 13 drawn scenes, 19 fields

One 1024×1024 broadsheet poster summing up the world's news of
Saturday 28 November 2026: a blast beside a school in Kunar kills 10,
Russia claims 1,246 drones downed, Saudi defences destroy a Houthi
missile aimed at Riyadh — plus 37 more stories across 11 regions.

## What's in the image

- **Masthead + standfirst** — the date, 40 stories, and one red line
  summarising the three leads.
- **Region strip** — 11 regions with counts inside each segment (sums to 40).
- **3 lead stories** — Kunar, Russia/Ukraine, Riyadh, each with a navy
  headline banner above the art, body, WHY IT MATTERS, and named sources.
- **10 more drawn cards** — Gaza, Melbourne, Taipei, Madrid, Berlin,
  Mombasa, Vraem, Myanmar, Wall Street, Tokyo, each with the full field
  stack (number, kicker, status chip, headline, body, WHY, sources).
- **Day in numbers** — 1,246 · 10 · 123 · 7,297 · 33 · $13.1bn.
- **UTC timeline** — 05:30 Kunar blast · 08:00 Taiwan polls close ·
  10:24 AP world summary filed · 11:48 Kyiv explosions.
- **Map** — 13 numbered pins for the 13 drawn stories.
- **The briefs** — 27 more stories (No. 14–40), grouped by region.
- **Date check** — 8 stories excluded because they are from 26–27 Nov,
  plus 3 not-yet events (Spain vote 29 Nov, OPEC+ 29 Nov, Supreme Court
  rifle arguments 2 Dec), each dated.
- **How sure** — OFFICIAL = an authority's own word or count ·
  REPORTED = carried by named outlets · ON RECORD = a named person said
  it · CLAIM = one side's word, unverified.

All stories happened or were first reported on Saturday 28 November 2026
(UTC). Status chips follow the reporting: Russia's 1,246 is CLAIM,
Ukraine's 141 of 162 is REPORTED.

## Running it

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR` (default `/output`):

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The image is drawn deterministically by the builder (PIL, fixed fonts,
no random input, no timestamps): two runs produce byte-identical PNGs.

## Competition

[news-image-20261128 on make.fun](https://make.fun/c/news-image-20261128)
— 50 paid places share $100 in USDC on Solana.
