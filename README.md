[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Boyoke-Encok/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Boyoke-Encok/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The World in One Day — Thursday, 3 December 2026

A newspaper-style poster that sums up Thursday 3 December 2026 in a
single image: eight stories from five continents, each with a small
pictogram, a headline and a one-line summary, plus a ticker of four more
stories. Built for the make.fun bounty [Sum up 3 December's world news in
one image](https://make.fun/bounty/news-image-20261203) ($100 shared by
the top 50 entries; entries close 5 December 2026).

## The eight stories

| # | Place | Story | Source |
|---|-------|-------|--------|
| 1 | United States | Warren Buffett dies at 96 — the "Oracle of Omaha" built Berkshire Hathaway into a $1.2 trillion empire | Berkshire statement; CNN / WSJ / AP, 1 Dec |
| 2 | Britain | Michael Caine dies at 93 — two-time Oscar winner, star of "Alfie" and "The Dark Knight" | Family statement; CNN / AFP, 1 Dec |
| 3 | China | Kim Jong Un's first state visit to China — Xi gives him a lavish Beijing welcome | CNN / AP / CSIS, 1–2 Dec |
| 4 | Lebanon | UN rights office: Israel committed war crimes in Lebanon | OHCHR, 1 Dec |
| 5 | India | Lok Sabha passes Delimitation Bill 363–166; House to 850 seats, 33% women's quota | Le Monde / PTI, 1 Dec |
| 6 | Gulf | Brent tops $96 after Iran says tankers hit mines in the Strait of Hormuz | Reuters / OilPrice, 2 Dec |
| 7 | West Africa | 224 dead as a migrant boat from Senegal capsizes off Mauritania; 171 of 395 survive | BBC / Senegalese officials, 1 Dec |
| 8 | United States | House votes 419–4 for the Epstein Files Transparency Act II; Senate passes it too | CNN / Reuters, 1–2 Dec |

Ticker: Pentagon confirms China tested a space weapon in orbit (Reuters,
1 Dec); "slopaganda" is Oxford's Word of the Year 2026 (OUP, 1 Dec);
Pantone names "Aqua Splash" its Colour of the Year 2027 (1 Dec);
India–New Zealand Test series ends 0–0 (1 Dec).

Every fact was re-verified against live reporting before drawing. The
deaths of Buffett and Caine, the Kim visit, the UN report, the
Delimitation Bill, the Mauritania boat disaster and the Epstein bill were
all first reported on 1 December 2026 — the news of the 3 December
front pages. Two items from the first draft were dropped after checking:
the Alaska (29 Nov) and Mexico (30 Nov) earthquakes, which belong to an
earlier news cycle.

## How the image is made

`news-image-20261203-draw.py` draws the poster with Pillow and the
Liberation fonts installed on the build machine — a masthead with the
date, a lead story, two- and three-column story grids with eight
hand-drawn pictograms (chart, camera, train, scales, parliament, oil
barrel, boat, capitol dome) — and writes a deterministic 1024x1024
`entry.png` (139,091 bytes). `main.ts` (Node 22, stdlib only) validates
that file against the gate limits (PNG, at most 1 MiB, at most
1024x1024, whole file ending in IEND) and copies it to the output
directory. The entry program itself ships no image-drawing code and
needs no network.

## Run it

```sh
python3 news-image-20261203-draw.py        # regenerates entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Running `main.ts` twice copies the same bytes both times (verified
byte-identical).

## License

MIT — see [LICENSE](LICENSE).
