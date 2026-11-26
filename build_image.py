#!/usr/bin/env python3
"""Build entry.png for the make.fun bounty 'Sum up 26 November's world news
in one image' (news-image-20261126).

Layout: a newspaper front page, 1024x1024. The masthead names the day
(THURSDAY, 26 NOVEMBER 2026), a lead story on the US tariff proposal
sits above a 2x2 grid of four more stories. Every photo panel is cropped
from one AI-generated poster (POSTER) made for this entry: a 1152x2048
contact sheet, 2 columns x 3 rows, no text, no faces, no logos.

Deterministic: fixed fonts, fixed text, fixed crop boxes, no timestamps
and no randomness, so repeated runs write identical bytes. The output is
PNG when it fits in 1 MiB, otherwise JPEG quality 85 (still named
entry.png, as the rules allow either format under that name).

Poster grid measured from the generated file (white gutters):
  columns x: 31..568 and 583..1121
  rows    y: 29..688, 703..1352 and 1367..2018
Panels used, in reading order:
  (0,0) container port      -> lead: US tariffs
  (1,0) refinery smoke      -> Houthis hit Ras Tanura
  (0,1) burning tanker      -> Cairo tanker fire
  (1,1) rocket + station    -> Shenzhou-24 docks
  (0,2) fighter jets        -> Ukraine hits Savasleyka airbase
  (1,2) city skyline        -> spare, not used
"""
import hashlib
import io
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "entry.png"


def find_poster():
    """Locate the AI poster: beside this script, else in the sibling folder."""
    for folder in (ROOT, ROOT.parent / (ROOT.name + "-poster")):
        hits = sorted(folder.glob("media-generation-*.png"))
        if hits:
            return hits[0]
    raise FileNotFoundError("AI poster not found next to build_image.py")

W, H = 1024, 1024
MARGIN = 28
CONTENT = W - 2 * MARGIN
PAPER = (248, 244, 232)
INK = (17, 17, 17)
RED = (179, 32, 44)
MUTED = (90, 83, 72)
RULE = (17, 17, 17)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(str(Path(FONT_DIR) / name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)  # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)  # noqa: E731
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)  # noqa: E731

# Crop boxes inside the poster (6 px inset clear of the white gutters).
PANELS = {
    "port": (37, 35, 562, 682),
    "refinery": (589, 35, 1115, 682),
    "tanker": (37, 709, 562, 1346),
    "rocket": (589, 709, 1115, 1346),
    "jets": (37, 1373, 562, 2012),
}


def crop_to(poster, box, tw, th, focus_y=0.5):
    """Centre-crop a poster panel to the target aspect, then resize."""
    x0, y0, x1, y1 = box
    pw, ph = x1 - x0, y1 - y0
    want = tw / th
    if pw / ph > want:  # panel wider than target: trim sides
        cw = int(ph * want)
        cx0 = x0 + (pw - cw) // 2
        crop = (cx0, y0, cx0 + cw, y1)
    else:  # panel taller than target: trim top/bottom around focus
        ch = int(pw / want)
        cy0 = y0 + int((ph - ch) * focus_y)
        crop = (x0, cy0, x1, cy0 + ch)
    return poster.crop(crop).resize((tw, th), Image.LANCZOS)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap measured with the real font; returns lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def main():
    poster = Image.open(find_poster()).convert("RGB")
    page = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(page)

    # ---- Masthead -----------------------------------------------------
    title = "THE DAILY WORLD"
    tf = SERIF_B(56)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 16), title, font=tf, fill=INK)
    d.line([(MARGIN, 88), (W - MARGIN, 88)], fill=RULE, width=2)

    date = "THURSDAY, 26 NOVEMBER 2026"
    df = SANS_B(20)
    d.text((MARGIN, 98), date, font=df, fill=INK)
    badge = "26 NOV 2026"
    bf = SANS_B(18)
    bw = int(d.textlength(badge, font=bf)) + 24
    bx = W - MARGIN - bw
    d.rounded_rectangle([(bx, 96), (bx + bw, 126)], radius=4, fill=RED)
    d.text((bx + 12, 101), badge, font=bf, fill=(255, 255, 255))
    d.line([(MARGIN, 134), (W - MARGIN, 134)], fill=RULE, width=3)
    d.line([(MARGIN, 140), (W - MARGIN, 140)], fill=RULE, width=1)

    # ---- Lead story ---------------------------------------------------
    ly = 152
    lead_photo = crop_to(poster, PANELS["port"], 470, 240, focus_y=0.58)
    page.paste(lead_photo, (MARGIN, ly))
    d.rectangle([(MARGIN, ly), (MARGIN + 470, ly + 240)], outline=INK, width=1)

    tx = MARGIN + 494
    tw_ = W - MARGIN - tx
    y = ly + 2
    d.text((tx, y), "TRADE  •  LEAD STORY", font=SANS_B(15), fill=RED)
    y += 26
    head = "US proposes new tariffs on 14 trading partners"
    y = draw_lines(d, tx, y, wrap(d, head, SERIF_B(32), tw_), SERIF_B(32), INK, 38)
    y += 6
    body = (
        "Washington unveiled new duties under Section 301, aimed at "
        "excess capacity. China faces 20%, rising to 40% if the truce "
        "breaks; the EU, Japan and South Korea face 15%. "
        "Public comment runs to Jan 5."
    )
    y = draw_lines(d, tx, y, wrap(d, body, SANS(16), tw_), SANS(16), INK, 21)
    y += 8
    d.text((tx, y), "Source: Reuters, NPR, CNBC  •  25 Nov 2026",
           font=SANS(12), fill=MUTED)

    d.line([(MARGIN, 406), (W - MARGIN, 406)], fill=RULE, width=2)

    # ---- 2x2 grid -----------------------------------------------------
    stories = [
        ("refinery", "ENERGY", "Houthis hit Saudi refinery",
         "An attack on Ras Tanura, the kingdom's largest refinery, "
         "sent smoke over 600 sq km. Brent crude rose 3.5%.",
         "Source: Reuters", 0.25),
        ("tanker", "DISASTER", "Cairo tanker fire kills at least 31",
         "A fuel tanker overturned on the Ring Road and burst into "
         "flames. At least 31 people died and 21 were hurt.",
         "Source: AP, Al Jazeera", 0.5),
        ("rocket", "SPACE", "Shenzhou-24 reaches Tiangong",
         "China's crew docked with Tiangong, carrying Pakistan's "
         "Muhammad Zeeshan Ali, the first foreign astronaut aboard.",
         "Source: Xinhua", 0.68),
        ("jets", "WAR", "Ukraine hits airbase, five jets damaged",
         "Strikes on Savasleyka damaged three MiG-31s and two Su-34s, "
         "leaving them unable to fly for some time.",
         "Source: Reuters", 0.55),
    ]
    cell_w = (CONTENT - 16) // 2
    cell_h = 272
    gx, gy = MARGIN, 420
    for i, (panel, kicker, headline, caption, source, focus) in enumerate(stories):
        cx = gx + (i % 2) * (cell_w + 16)
        cy = gy + (i // 2) * (cell_h + 12)
        photo = crop_to(poster, PANELS[panel], 190, 200, focus_y=focus)
        page.paste(photo, (cx, cy))
        d.rectangle([(cx, cy), (cx + 190, cy + 200)], outline=INK, width=1)
        tx2 = cx + 202
        tw2 = cx + cell_w - tx2
        y = cy + 2
        d.text((tx2, y), kicker, font=SANS_B(13), fill=RED)
        y += 22
        y = draw_lines(d, tx2, y, wrap(d, headline, SERIF_B(18), tw2),
                       SERIF_B(18), INK, 22)
        y += 4
        y = draw_lines(d, tx2, y, wrap(d, caption, SANS(13), tw2),
                       SANS(13), INK, 17)
        d.text((tx2, cy + 200 - 14), source, font=SANS(11), fill=MUTED)

    # ---- Footer -------------------------------------------------------
    fy = 986
    d.line([(MARGIN, fy), (W - MARGIN, fy)], fill=RULE, width=1)
    foot = "All photos are AI-generated illustrations. No real-person photos."
    ff = SANS(12)
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, fy + 7), foot, font=ff, fill=MUTED)

    # ---- Save: PNG if it fits, else JPEG q85 -------------------------
    buf = io.BytesIO()
    page.save(buf, format="PNG")
    data = buf.getvalue()
    if len(data) > 1048576:
        buf = io.BytesIO()
        page.save(buf, format="JPEG", quality=85)
        data = buf.getvalue()
    with open(OUT, "wb") as fh:
        fh.write(data)
    print("wrote", OUT, len(data), "bytes",
          hashlib.sha256(data).hexdigest())


def _run():
    main()


if __name__ == "__main__":
    _run()
