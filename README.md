# Sofia's 27 November News Front Page

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/bilowoabill-spec/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/bilowoabill-spec/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A one-page newspaper front page — **"THE WORLD TODAY"** — summing up
Friday, 27 November 2026 in six stories, from Brussels to the Congo.
Every pixel of `entry.png` is drawn by `render.py` (Python 3 with Pillow
and the DejaVu fonts: masthead, headlines, summaries and six hand-drawn
pictograms). No photos, no downloaded images. `main.ts` (Node 22, stdlib
only) validates the PNG and copies it to the harness output directory.

## The six stories (all verified as 27 November 2026)

1. **EU summit fails to agree €45bn Ukraine loan** — EU leaders ended
   12+ hours of talks in Brussels with no deal on the 2028–2034 budget
   or the €45bn loan for Ukraine in 2027; 24 states backed the loan,
   with no final decision until December. Source: Associated Press.
2. **US disables tanker in Iran blockade standoff** — US forces disabled
   the Palau-flagged tanker Pacific Archer in the Gulf of Oman as it
   tried to breach the blockade of Iranian ports; Brent crude neared
   $98 a barrel. Source: US Central Command / Reuters.
3. **Russia fires 155 drones at Ukraine overnight** — Russia launched
   155 drones, including 83 jet-powered Shaheds; air defences downed
   110, one man was killed in Zaporizhzhia, and Estonia scrambled NATO
   jets. Source: Kyiv Post.
4. **Thanksgiving storm leaves 900,000 in the dark** — A Thanksgiving
   storm left more than 900,000 customers without power across the US;
   New York postponed the Macy's parade for the first time.
   Source: Associated Press.
5. **Hackers breach US Air Force cloud system** — Intruders broke into
   Cloud One, the Air Force platform holding personnel data, in a
   breach disclosed on Friday. Source: 27 November morning briefs
   (Augerton Digest, Open Chronicle).
6. **Congo Ebola outbreak passes 12,000 cases** — Confirmed infections
   reached 12,021 with 5,904 deaths, the second-largest Ebola outbreak
   on record, health officials said. Source: DRC health ministry.

## Files

- `render.py` — draws `entry.png` (1024x1024, under 1 MiB).
- `entry.png` — the front page.
- `main.ts` — entrypoint: validates the PNG and copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png`.
- `LICENSE` — MIT.
