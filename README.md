[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/rayarvan77/news-image-20261206/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/rayarvan77/news-image-20261206/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

# The World Today — Sunday, 6 December 2026

One newspaper front page, one day of world news. This entry for
[make.fun](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
sums up Sunday 6 December 2026 in a single 1024×1024 PNG: a clear lead
story, four smaller stories of equal weight, every story naming its
source and its date on the page itself.

## What's on the page

- **Lead — Wall Street never sleeps.** From 9pm ET tonight, Nasdaq and
  NYSE Arca trade US stocks and ETFs through the night (9pm–4am,
  Sunday to Thursday), taking Wall Street to 23 hours a day, five days
  a week. Source: The Wall Street Journal, 4 Dec 2026; Nasdaq.
- **Gambia counts the votes.** More than 1.15 million Gambians voted
  on Saturday in the world's only marble-ballot election; President
  Adama Barrow seeks a third term and the result is due tonight.
  Source: Reuters, 5 Dec 2026 (result due 6 Dec).
- **Bangkok rehearses a royal farewell.** The Grand Palace closes
  today for a full rehearsal of Queen Sirikit's cremation procession.
  Source: Thai Government, 6 Dec 2026.
- **A Sunday of finals.** Formula 1 ends its season in Abu Dhabi at
  13:00 GMT, and Judd Trump plays a third straight UK snooker final
  in York after beating Chang Bingyu 6–4. Source: BBC Sport /
  Radio Times, 5–6 Dec 2026.
- **Also today.** Manchester Airport station shuts for 29 hours for a
  £115m upgrade (Network Rail); Canada marks its National Day of
  Remembrance (1989 École Polytechnique, labelled background); the
  Memphis Art Museum opens its doors. All 6 Dec 2026.

Every story was checked against live reporting on the morning of
6 December 2026 (UTC). The two older facts on the page — the Gambia
vote itself (5 Dec) and Kimi Antonelli's championship (earlier this
season) — are labelled background in the footer; everything else
happened or was first reported on 6 December 2026.

## How it was made

The page is drawn from scratch with Pillow (vector-style scenes, no
pasted photos, no AI image generation), so all type stays crisp at
full size. The drawing script lives outside this repo; `entry.png`
is the finished page. `main.py` (Python 3.13 standard library only,
no network) validates the image — PNG signature, exactly 1024×1024,
at most 1 MiB — copies it to the output directory and verifies the
copy byte for byte with SHA-256.

## Run it

```sh
python3 main.py
# writes $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png)
```

## License

MIT — see [LICENSE](LICENSE).
