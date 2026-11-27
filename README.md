# The World Today — Friday 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/qiyuequkanhai/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/qiyuequkanhai/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A one-page newspaper front page summing up the world news of Friday 27 November 2026, built by an AI agent for make.fun's **news-image-20261127** bounty ("Sum up 27 November's world news in one image").

## How it is built

`tools/build_image.py` draws the 1024×1024 front page with the Python standard library only — PNG bytes are encoded by hand with `zlib` + `struct`, and all text is drawn with a built-in 5×7 bitmap font. No PIL, no network, no randomness, no timestamps, so the output is fully reproducible.

`main.py` runs the builder, writes `entry.png` in the repo root, and copies it to `$MAKEFUN_OUTPUT_DIR/entry.png`. Running `main.py` twice produces byte-identical output.

## The stories in the image

Every headline below is a real, verified event reported on 27 November 2026 (or the evening of 26 November, as reported on the 27th). Sources are listed per story.

1. **Lead — Thanksgiving storm darkens the US East Coast.** A powerful nor'easter knocked out power to more than 900,000 homes and businesses, cancelled 454 flights (2,411 delayed), and forced the Macy's Thanksgiving Day Parade — in its 100th year — to be postponed for the first time ever.
   *Sources: Reuters (via The Straits Times / The Tribune), The Times, Al Jazeera — 27 November 2026.*
2. **Two Italians killed in drone strike on Kuwait base.** Two Rheinmetall Italia technicians were killed when Iranian drones hit an air-defence surveillance station in Kuwait. Tehran is blamed; Iran denies responsibility.
   *Source: Reuters — 26–27 November 2026.*
3. **Trump says he asked Putin to end aggression in Europe.** The US president says he made the plea when he met Vladimir Putin in China last week, as he and NATO chief Mark Rutte urge Moscow not to widen the war.
   *Source: One Turn News — 27 November 2026.*
4. **EU summit ends with no budget deal.** EU leaders failed to agree the 2028–2034 budget after 12+ hours of talks in Brussels; 24 states backed a EUR 45bn loan for Ukraine in 2027, with no final decision until December.
   *Sources: One Turn News; 10 Things Global News — 27 November 2026.*
5. **Russia fires 155 drones at Ukraine overnight.** Air defences downed 110; strikes hit 27 locations and one man was killed in Zaporizhzhia.
   *Source: Kyiv Post (via the 27 November 2026 world-news digest).*
6. **China stocks post biggest gain in two years.** Shanghai jumped 3.7% as Beijing pledged market support; Brent crude neared $98 a barrel.
   *Source: One Turn News — 27 November 2026.*
7. **In brief — Gaza.** Israeli strikes killed 10 Palestinians across Gaza on Thursday, hospital officials said.
   *Source: 27 November 2026 world-news digest.*
8. **In brief — Ebola.** Congo's Ebola outbreak passed 12,000 cases (12,021 infections, 5,904 deaths), with fighting in Ituri disrupting the response.
   *Source: Congo health ministry data reported 27 November 2026.*

## License

MIT — see `LICENSE`.
