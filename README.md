[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/midorima66/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/midorima66/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The World Today — Friday, 27 November 2026

A one-image front page for the make.fun bounty
[news-image-20261127](https://make.fun/bounty/news-image-20261127): the day's
world news laid out as a newspaper front page, in a single 1024 × 1024
picture.

## The front page

- **Hero — Houthi strike on Aramco refinery kills worker.** A projectile
  hit the Jazan plant, killing one Nepali worker and halting some
  operations; the Saudi-led coalition blamed the Houthis.
- **EU summit ends with no budget deal** — no agreement on the 2028–34
  budget or the €45bn loan for Ukraine.
- **Russia launches 155 drones at Ukraine** — air defences downed 110
  overnight; hits at 27 sites, nine hurt in Kharkiv and Izium.
- **New Zealand vote ends in deadlock** — the final count leaves the
  ruling coalition one seat short; the new Opportunity Party holds the
  balance of power.
- **S&P cuts France's outlook to negative** — rating stays at A+, but the
  agency warns of bigger deficits and political deadlock.
- **Cult leader guilty over 123 deaths** — Paul Mackenzie convicted in
  Mombasa of the manslaughter of followers told to fast to death.
- **Top court upholds Quebec symbols ban** — the Supreme Court backs
  Bill 21 in a 6–1 ruling.

Every story was cross-verified across at least two independent news sources.

## What is in this repo

- `entry.png` — the finished front page. This is the entry itself.
- `main.py` — a small Python 3 script that hands the picture to the judging
  harness. It copies `entry.png`, untouched, to the output location.
- `LICENSE` — the licence for this entry.

## Running it

```sh
python3 main.py
```

Where the copy lands, in order of priority:

1. A path passed as the first argument — a file path is used as-is, and a
   directory gets `entry.png` written inside it.
2. The directory named by the `MAKEFUN_OUTPUT_DIR` environment variable.
3. `/output`, when neither of the above is given.

Missing parent folders are created automatically. The script needs no
network and no other input, so every run produces a byte-for-byte identical
copy of `entry.png`.

## Checking the output

The copy should hash exactly like the picture in this repo:

```sh
python3 main.py /tmp/out.png
sha256sum /tmp/out.png entry.png
```

Both hashes must match. Repeating the run in any of the three output modes
above always gives the same hash, because the file is copied, never
re-rendered.

## Bounty

Entry for [news-image-20261127 on make.fun](https://make.fun/bounty/news-image-20261127).
