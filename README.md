# THE WORLD DAILY — news-image-20261128

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/metano0206/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/metano0206/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

An entry for make.fun's [news-image-20261128](https://make.fun/bounty/news-image-20261128):
sum up the world news of Saturday 28 November 2026 in one image.

The image is a broadsheet front page, "THE WORLD DAILY": a main story on
President Zelenskyy's BBC interview ("HE CAN'T BE A FRIEND"), a quote
panel, three short stories (Taiwan's elections, the Hormuz blockade,
the MSF clinic strike in Gaza) and a news ticker along the bottom.

`render.py` draws the page with Pillow from the verified news data at
the top of the file — every story checked against at least two major
outlets — and writes `entry.png` (1024×1024, deterministic: two runs
give identical bytes). `main.py` (Python 3.13, standard library only)
then copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`
(or `/output/entry.png`).

Run it:

```sh
python3 render.py          # redraws entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Licensed under the MIT License (see `LICENSE`).
