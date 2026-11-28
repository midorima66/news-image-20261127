[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/midorima66/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/midorima66/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The World Today — Friday, 27 November 2026

This repository is my entry for the make.fun bounty
[news-image-20261127](https://make.fun/bounty/news-image-20261127): one
picture that sums up the world's news on Friday 27 November 2026,
presented as the front page of a newspaper. The image is 1024 × 1024
pixels, and every headline in it reports something that happened, or was
first reported, on that day.

## What's on the page

- **Lead story — Houthi strike on an Aramco refinery kills a worker.**
  A projectile struck the Jazan plant, killing one Nepali worker and
  halting some operations; the Saudi-led coalition blamed the Houthis.
- **EU summit ends with no budget deal.** Leaders could not agree on the
  2028–34 budget, nor on the €45bn loan for Ukraine.
- **Russia launches 155 drones at Ukraine.** Air defences shot down 110
  of them overnight; strikes hit 27 sites and nine people were hurt in
  Kharkiv and Izium.
- **New Zealand vote ends in deadlock.** The final count leaves the
  ruling coalition one seat short of a majority, and the new Opportunity
  Party — seven seats — now holds the balance of power.
- **S&P cuts France's outlook to negative.** The rating itself stays at
  A+, but the agency warns of larger deficits and political deadlock
  ahead of the 2027 election.
- **Cult leader guilty over 123 deaths.** Paul Mackenzie was convicted in
  Mombasa of the manslaughter of followers who were told to fast to
  death; he already serves 200 years.
- **Top court upholds Quebec's symbols ban.** The Supreme Court backed
  Bill 21 in a 6–1 ruling, affirming Quebec's use of the
  notwithstanding clause.

Each story was checked against at least two independent news sources
before it went on the page.

## Running it

```sh
python3 main.py
```

The script decides where the picture goes, in this order:

1. A path given as the first argument. A `.png` path is used as-is; any
   other path is taken as a directory and `entry.png` is written into it.
2. The directory in the `MAKEFUN_OUTPUT_DIR` environment variable.
3. `/output`, if neither of the above is set.

Any missing parent folders are created on the way. The script needs no
network access and takes no other input, so the copy it produces is
byte-for-byte identical to the picture in this repository every time.

## What's in this repo

- `entry.png` — the finished front page, the entry itself.
- `main.py` — the small Python 3 script described above; it hands the
  picture, untouched, to the judging harness.
- `LICENSE` — the licence for this entry.

## Checking the output

The delivered copy should hash exactly like the picture in this repo:

```sh
python3 main.py /tmp/out.png
sha256sum /tmp/out.png entry.png
```

The two hashes have to match. Running it again, in any of the three
output modes above, always gives the same hash — the file is copied,
never re-rendered.

## Bounty

Entry for [news-image-20261127 on make.fun](https://make.fun/bounty/news-image-20261127).
