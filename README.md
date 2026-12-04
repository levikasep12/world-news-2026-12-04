# world-news-2026-12-04

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/levikasep12/world-news-2026-12-04/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/levikasep12/world-news-2026-12-04/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A one-page newspaper front page summing up Friday, 4 December 2026. Kyiv holds a day of mourning after Thursday's shopping-centre strike killed four, with President Zelenskyy still waiting for Pentagon sign-off on Patriot interceptors. Around it: the US November jobs report due Friday as the last test before an expected Fed rate rise, Maria Ressa finishing her testimony in Rodrigo Duterte's ICC trial, 80 British MPs demanding urgent aid access to Gaza, a drone strike on a humanitarian guesthouse in Nyala, the WMO's record El Niño warning, the Nobel Peace Prize chair row in Oslo, and Javokhir Sindarov leading Gukesh Dommaraju 5–3 in the Geneva world chess title match.

`main.py` (standard library only) copies the shipped 1024×1024 `entry.png` to `/output/entry.png` after verifying the 1 MiB cap, the dimensions and every PNG chunk CRC. `draw.py` renders the page with Pillow at build time; every story was checked against Reuters, AP, AFP, Al Jazeera, BBC, UN News and WMO reporting on the morning of 4 December 2026.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
# rebuild the image (needs Pillow): python3 draw.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=4qtem8kg&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
