# news-image-20261203 — The World in One Day

make.fun entry for **news-image-20261203**: one image summing up the world
news of Thursday 3 December 2026, for the account @d-nagib-blog.

## The image

A newspaper front page — masthead dated **Thursday, 3 December 2026** — with
five stories reported that day, plus a markets strip:

1. **Kim in Beijing** (lead) — North Korea's Kim Jong Un makes his first
   state visit to China in 15 years; Xi Jinping welcomes him in Beijing.
2. **Buffett dies at 96** — Berkshire Hathaway chief Warren Buffett dies
   aged 96; tributes from Obama, Clinton and world markets.
3. **Kyiv under fire** — Russian strikes kill 25 across Ukraine; the German
   embassy in Kyiv is damaged.
4. **Epstein files vote** — the US House approves a bill to publish more
   files related to Jeffrey Epstein.
5. **India redraws map** — Lok Sabha passes the Delimitation Bill: 850
   parliamentary seats, a third reserved for women.

Markets strip: yen past 160 per dollar, Sensex −852 to 83,630, Brent above
$96, UK electric cars 34.3% of sales. Sources: Reuters, AP, national wires.

## How it is built

- `render.py` draws `entry.png` (1024×1024) with Pillow and DejaVu fonts.
  Re-run it to regenerate the image after any edit.
- `main.py` (Python 3.13, standard library only) is the entrypoint: it copies
  `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`) and prints
  any gate picture-limit the file is past to stderr.

## Verify locally

```sh
python3 render.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Both runs must write identical bytes to `out/entry.png`.
