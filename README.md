# THE WORLD — Sunday 6 December 2026

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/phothan26/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/phothan26/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

A newspaper front page summing up 6 December 2026's world news in one
1024x1024 image, built for the
[make.fun news-image-20261206 bounty](https://make.fun/c/news-image-20261206).

## The six stories

1. **Gaza** — Hamas military chief killed: Israel says it killed Nafez Sbeih,
   head of the armed wing, in an overnight strike.
2. **MH370** — Search resumes: the hunt for the missing Malaysia Airlines
   jet restarts after more than 12 years, victims' families say.
3. **Rome** — Meloni meets Le Pen: the Italian PM and the French far-right
   leader talk in Rome after years of strained relations.
4. **Wellington** — Labour wins recount: a second recount hands New Zealand's
   Labour Party a win, a setback for caretaker PM Christopher Luxon's bid to
   form a government.
5. **Beirut** — Aoun urges calm: Lebanon's president calls for de-escalation
   after protests by Hezbollah supporters injure 80-plus soldiers and
   security personnel.
6. **Sydney** — Under-16 social ban bites: Australia's ban on social media
   for under-16s has affected 1.5 million accounts.

Plus an "IN BRIEF" strip with eight more one-liners from the day's news.

## How it runs

`draw.py` (build time only, Pillow) draws `entry.png`. `main.py` (standard
library only) copies that pre-made image to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`), verifies the
PNG header, size and dimensions, and exits 0. No network, no browser, no
randomness, no timestamps — every run produces byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
