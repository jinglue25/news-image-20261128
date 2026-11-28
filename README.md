# THE DAILY SIGNAL — 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/jinglue25/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/jinglue25/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A classic broadsheet front page covering five stories from Saturday, 28 November 2026: Trump’s renewed Section 301 tariffs and Republican signals of cooperation with Democrats to return tariff authority to Congress; Judge Loren AliKhan’s preliminary injunction blocking early FCC review of eight Disney-owned ABC station licences; a New York state court’s decision upholding Mayor Mamdani’s rent freeze; the sharp October widening of the US goods trade deficit as AI infrastructure imports reached a record; and tonight’s SpaceX Falcon 9 launch window for the classified USSF-380 payload, alongside Sunday’s NASA Cygnus CRS-25 supply mission. The lead graphic labels proposed rates of China 20%, South Korea up to 15%, EU 15%, and Japan 15%; the copy treats China’s possible increase to 40% as conditional. All news copy uses the supplied verified facts.

## Run it

With Node 22, copy the repository’s finished PNG to an output directory:

```sh
MAKEFUN_OUTPUT_DIR=out-test node main.ts
```

Without that environment variable, the destination is `/output/entry.png`. The program creates the destination directory, rejects a missing source or one larger than 1 MiB, and uses `node:fs` `copyFileSync` to copy `entry.png` beside `main.ts`. It requires no network, Python, Pillow, fonts, or drawing subprocess at runtime.

`draw.py` is the original, documented build-time image source. To rebuild locally, install Pillow and provide the system DejaVu Serif and DejaVu Sans fonts under `/usr/share/fonts/truetype/dejavu`, then run:

```sh
python3 draw.py
```

The renderer uses only Pillow and Python’s standard library, fixed text and coordinates, and no randomness or timestamps. Two consecutive renders were byte-identical. The whole RGB PNG is 1024 × 1024 pixels and 155,394 bytes, below the 1,048,576-byte cap. Its SHA-256 is `56e7fc0ce1e44c779b373aafc23c852beb5c2f69242a72a95e7e752df7743459`.

The newspaper uses warm paper, black ink, a muted red accent, and drawn rules and tariff bars without photographs. `main.ts` never invokes `draw.py`.
