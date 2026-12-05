# The World Today — 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Tuapaaas/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Tuapaaas/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A newspaper front page that sums up the world news of **Saturday 5 December 2026** in one image.

## What the image shows

- **Lead — Ukraine:** Russian airstrikes hit Kyiv, killing 25 people and damaging the German embassy; Germany summons Russia's envoy.
- **India — Economy:** The Reserve Bank of India lifts its repo rate by 50 basis points to 6% to tame inflation.
- **China — Diplomacy:** North Korea's Kim Jong Un concludes his first state visit to China after talks with Xi Jinping.
- **Africa — Aid:** The UN appeals for $2.8 billion to fight hunger and famine risk across the Horn of Africa.
- **Gaza — Crisis:** Heavy winter rains flood displacement camps, swamping the tents of displaced families.
- **Chess — World title:** Gukesh draws Game 9 in 41 moves against Sindarov, who still leads by two.
- **Also today:** a Botswana-born cheetah gives birth to four cubs at Kuno, taking India's cheetah total to 66; and the WMO warns the supersized El Niño will persist into 2027.

Sources: Reuters, BBC, Al Jazeera, The Hindu, The Times of India.

## How it is made

`render.py` (Python 3 + Pillow) draws the front page — masthead, date line, headlines, summaries and simple pictograms — and writes `entry.png` (1024×1024 PNG). `main.ts` (Node 22, standard library only) copies that image to the output directory, so both grader runs produce identical bytes.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

This writes `out/entry.png`.
