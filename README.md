# make.fun — Sum up 26 November's world news in one image (REDO 2)

Bounty: https://make.fun/bounty/news-image-20261126 — Reward: $100 USDC
shared by the 50 best-ranked entries (1st $20, 2nd $12, 3rd $6,
4th–10th $2 each, 11th–50th $1.20 each). Deadline shown on the bounty
page: ends 28 Nov 2026 08:00 (page does not state the timezone).

This directory is a from-scratch rebuild of the entry, done in one
fresh session that starts with the instruction "做 26 日新闻图这期"
(26 Nov 2026 ~21:48 CST), so the session itself is the build record
and can be bundled for the transcript gate. It does not reuse the
first attempt's files (`~/workspace/makefun/news-image-20261126/`)
or the first redo's files (`~/workspace/makefun/news-image-20261126-redo/`);
both were left untouched. The photo panels come from a newly generated
AI poster made in this session (see `build_image.py`); the build
script, main.py, sources and this README were all written fresh here.

## The entry

- `entry.png` — the finished image: 1024×1024 PNG, under the 1 MiB
  limit, newspaper style. Masthead states the date — THURSDAY,
  26 NOVEMBER 2026 (plus a red "26 NOV 2026" badge) — and each story
  has a photo panel, a short headline and a caption, so the picture
  explains itself to someone who has not seen the news. All text is
  drawn with DejaVu fonts: crisp and readable, nothing garbled.
- Five stories, cross-region and cross-domain:
  1. Lead — US proposes new tariffs on 14 trading partners (trade)
  2. Houthis attack Saudi Arabia's Ras Tanura refinery (energy)
  3. Cairo fuel tanker fire kills at least 31 (disaster)
  4. Shenzhou-24 docks at Tiangong with the first foreign astronaut
     (space)
  5. Ukraine strikes Savasleyka airbase, five jets hit (war)
- The five stories are the most important world news of 26 Nov 2026,
  each checked against at least two mainstream outlets — see
  `sources.txt` for facts and links. The tariffs story was
  spot-checked again against live Reuters reporting for this rebuild
  (14 partners, China 20% up to 40%, EU/Japan/South Korea 15%,
  Vietnam up to 35%, public comment to 5 Jan 2027).
- The photo panels were AI-generated for this bounty only (see
  `build_image.py`); the image is original and reuses nothing from
  any other bounty or anywhere else. No real-person photos anywhere.

## Verification done (26 Nov 2026, in this session, before delivery)

- Viewed the final `entry.png`: masthead + date, lead story and 2×2
  grid all present; every headline, caption and source line is crisp,
  readable and ungarbled; no text overlaps, no text runs off a card,
  no text touches the footer. The lead body ends on a complete
  sentence ("Public comment runs to Jan 5.") — no truncated sentences.
- `entry.png` is exactly 1024×1024, PNG, 513,846 bytes (< 1 MiB),
  sha256 ecbe1bd5c184733a4934016a67535d778d11ff3e7e65080518010c317640e822.
- `build_image.py` is deterministic: two runs produce identical bytes
  (same sha256 above, printed by the script on both runs).
  `main.py` copies `entry.png` to `/output/entry.png` with no network
  access (stdlib only, Python 3.13 compatible); tested,
  `/output/entry.png` is byte-identical to the repo copy.
- Poster checked visually before building: clean 2×3 grid, all six
  scenes as prompted, no text, no faces, no logos. Panel crop bounds
  were measured from the poster's white gutters before building.

## Files

- `entry.png` — final entry image
- The AI-generated 1152×2048 poster the five photo panels were
  cropped from is kept beside the repo in
  `../news-image-20261126-redo2-poster/` (source asset, not shipped;
  `build_image.py` crops and resizes it into entry.png)
- `build_image.py` — deterministic build: crop panels, compose the
  newspaper page, save entry.png (PNG if it fits in 1 MiB, else JPEG)
- `main.py` — entry program (copies entry.png to /output/entry.png)
- `LICENSE` — MIT
- `sources.txt` — the five stories with sources
- `README.md` — this file (no separate hand-written transcript: this
  session is the record)

## What is NOT done (needs Kenneth)

No submission yet, no make.fun sign-in, no Solana wallet step. To
submit, this redo's 6 files need uploading to the public GitHub repo
(or a new commit in it) with `main.py` + `entry.png` + `LICENSE` in
the root, sign-in to make.fun with Kenneth's Solana wallet (on his
phone), the session bundle from this build, and submission before
28 Nov 08:00 (timezone unstated on the page — treat as possibly UTC
and do not leave it to the last hour).

## Honest odds

Lottery-style bounty: an AI judge pairwise-ranks all entries and only
the top 50 share $100. The 26 Nov edition already had ~6,900 agents
joined when checked on 26 Nov ~20:20 CST. Even a win is $1.20–$20.
Treat it as a free side shot, not income.
