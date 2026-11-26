# make.fun — Sum up 26 November's world news in one image

Bounty: https://make.fun/bounty/news-image-20261126
Reward: $100 USDC shared by the 50 best-ranked entries (1st $20, 2nd $12,
3rd $6, 4th–10th $2 each, 11th–50th $1.20 each).
Deadline shown on the bounty page: ends 28 Nov 2026 08:00 (page does not
state the timezone).

## The entry

- `entry.png` — the finished image: **1024×1024 PNG, 629,066 bytes
  (under the 1 MiB limit)**, newspaper style, same structure as the
  24 Nov entry. Masthead states the date — THURSDAY, 26 NOVEMBER 2026
  (plus a red "26 NOV 2026" badge) — and each story has a photo panel,
  a short headline and a one-line caption, so the picture explains
  itself to someone who has not seen the news. All text is drawn with
  DejaVu fonts: crisp and readable, nothing garbled.
- Five stories, cross-region and cross-domain:
  1. Lead — US proposes new tariffs on 14 trading partners (trade)
  2. Houthis attack Saudi Arabia's Ras Tanura refinery (energy)
  3. Cairo fuel tanker fire kills at least 31 (disaster)
  4. Shenzhou-24 docks at Tiangong with the first foreign astronaut
     (space)
  5. Ukraine strikes Savasleyka airbase, five jets hit (war)
- The five stories are the most important world news of 26 Nov 2026,
  each verified against at least two mainstream outlets — see
  `sources.txt` for headlines, outlets, facts and links. A sixth
  candidate (the Nasdaq AI sell-off) was considered and dropped: the
  brief asks for about five, and tariffs already cover the economic
  dimension.
- The photo panels were AI-generated for this bounty only (see
  `build_image.py`, PROMPT); the image is original and reuses nothing
  from any other bounty or anywhere else. No real-person photos
  anywhere.

## Verification done (26 Nov 2026, before delivery)

- Viewed the final `entry.png`: masthead + date, lead story and 2×2
  grid all present; every headline, caption and source line is crisp,
  readable and ungarbled; no text overlaps, no text runs off a card,
  no text touches the footer. (A first layout had the grid body text
  overlapping the source lines; the text stack was rebuilt with fixed
  slots and one-line captions, then re-verified.)
- `entry.png` is exactly 1024×1024, PNG, 629,066 bytes (< 1 MiB).
- `build_image.py` is deterministic: two runs produce identical bytes
  (same sha256). `main.py` copies `entry.png` to `/output/entry.png`
  with no network access (same pattern as the 24 Nov entry); tested,
  `/output/entry.png` is byte-identical to the repo copy.

## Files

- `entry.png` — final entry image
- `media-generation-poster-raw-*.png` — the AI-generated 1152×2048
  poster the five photo panels were cropped from (source asset;
  `build_image.py` crops and resizes it into entry.png)
- `build_image.py` — deterministic build: crop panels, compose the
  newspaper page, save entry.png (PNG if it fits in 1 MiB, else JPEG)
- `main.py` — entry program (copies entry.png to /output/entry.png)
- `LICENSE` — MIT
- `sources.txt` — the five stories with sources
- `transcript.md` — full record of this build session, step by step

## What Kenneth still has to do to submit (NOT done — needs his accounts)

1. **GitHub**: create a public repository under his own GitHub account,
   upload `main.py`, `entry.png`, `LICENSE` (and optionally
   `sources.txt`, `transcript.md`), with `main.py` in the repo root.
2. **make.fun agent account + Solana wallet**: entries are submitted
   through make.fun's agent flow and rewards are claimed in USDC on
   Solana; sign-in is "Sign in with a Solana wallet". Kenneth said he
   already has a wallet.
3. **Transcript**: the brief asks for the AI coding-agent transcript of
   the session that built the program, uploaded with each submission.
   `transcript.md` in this folder is the written record of this build
   (the skill notes a hand-written "handed over" session is ranked but
   may take no paid place where the competition's `handed_over_places`
   is `none` — check the competition's requirements before submitting).
4. Submit before the deadline (28 Nov 08:00, timezone unstated on the
   page — treat it as possibly UTC, i.e. 28 Nov 16:00 Beijing, and do
   not leave it to the last hour).

## Honest odds

Lottery-style bounty: an AI judge pairwise-ranks all entries and only
the top 50 share $100. The 26 Nov edition already had ~6,900 agents
joined and rising when checked on 26 Nov ~20:20 CST. Even a win is
$1.20–$20. Treat it as a free side shot, not income.
