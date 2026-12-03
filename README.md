# The World Today — 3 December 2026

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/aldisahreva28-tech/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/aldisahreva28-tech/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

A one-page newspaper front page summing up the world news of
**Thursday, 3 December 2026** in a single 1024x1024 image.

Bounty: https://make.fun/bounty/news-image-20261203

## The six stories

1. **Warren Buffett, the world's most famous investor, dies at 96** —
   the Berkshire Hathaway chairman's death was reported on 3 December 2026;
   former presidents Barack Obama and Bill Clinton led the tributes.
   Sources: Reuters / AP / BBC round-ups, 3 Dec 2026.
2. **Russian strikes kill at least 17 across Ukraine; German embassy in Kyiv damaged** —
   strikes hit a bus station in Kharkiv and the German embassy in Kyiv;
   US Secretary of State Marco Rubio warned of spillover at NATO talks.
   Sources: Reuters world news summary, 3 Dec 2026.
3. **Kim Jong Un meets Xi Jinping in Beijing on his first state visit to China** —
   the two leaders pledged closer ties and cooperation on sovereignty and security.
   Sources: Reuters / AP, 3 Dec 2026.
4. **LNG carrier hit by a projectile in the Strait of Hormuz; Trump says the US no longer seeks an Iran deal** —
   Saudi Arabia and Qatar sealed a defence pact the same day.
   Sources: IBC Global Times / Reuters, 3 Dec 2026.
5. **Gadi Eisenkot seals coalition deals, moves closer to replacing Netanyahu; Israel demolishes six West Bank settler outposts** —
   after arson attacks on churches drew the Pope's condemnation.
   Sources: IBC Global Times / Reuters, 3 Dec 2026.
6. **At least 224 dead as a migrant boat capsizes off Mauritania** —
   a boat carrying about 300 migrants capsized off the Mauritanian coast.
   Sources: Reuters / AP round-ups, 3 Dec 2026.

## How it is made

`draw.py` renders the front page with Pillow and the DejaVu fonts into
`entry.png` (1024x1024, deterministic — no clock, no unseeded random).
`main.py` (Python 3.13, standard library only) copies `entry.png` into
`$MAKEFUN_OUTPUT_DIR/entry.png`.

## Reproduce

```sh
python3 draw.py            # regenerates entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Run `main.py` twice into two directories and compare with `sha256sum`:
both runs write byte-identical files.

## License

MIT — see `LICENSE`.
