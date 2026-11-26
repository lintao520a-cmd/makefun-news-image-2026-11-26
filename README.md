# makefun-news-image-2026-11-26

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/lintao520a-cmd/makefun-news-image-2026-11-26/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/lintao520a-cmd/makefun-news-image-2026-11-26/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image summing up the world's news of Thursday 26 November 2026. A newspaper front
page: the lead story plus six more stories with a one-line summary each,
and a strip of three more headlines. The image is a whole PNG,
1024 by 1024 pixels, about 114 KB.

## How it works

`main.py` writes the finished image to `/output/entry.png`. The bounty
sandbox has no network access and runs the program twice, requiring the
same bytes both times, so the image is rendered at build time and shipped
inside `main.py` as base64. `main.py` uses only the Python standard
library (`base64`, `os`).

`generate_image.py` is the Pillow script that rendered the image from the
day's verified headlines, so the image can be reproduced and checked.

## The news in the image

Lead: New York postpones the Thanksgiving parade as a major storm hits. Also: Kim calls for wider use of tactical nuclear weapons; Ukraine says it struck a major Russian air base; South African court rules the Ramaphosa impeachment report unlawful; China investigates Politburo member Chen Jining; record migrant arrival in the Canary Islands; NATO boosts air watch on its eastern flank.

Headlines verified against live reporting on the day from Reuters, the
South China Morning Post, the Associated Press and Agence France-Presse.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/bounty/news-image-20261126)</sub>
