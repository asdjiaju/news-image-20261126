#!/usr/bin/env python3
"""Build the make.fun news-image entry: 'The World in One Picture - 26 Nov 2026'.

1024x1024, newspaper style (same structure as the 24 Nov entry): masthead
with the date, one lead story, a 2x2 grid of four more stories. Each story
has an AI-generated photo panel plus a short, clearly readable headline and
one-to-two-line caption, so the picture explains itself to someone who has
not seen the news. The date (26 November 2026) is stated in the masthead.

Photo panels are cropped from the AI-generated poster
(media-generation-poster-raw-*.png, 1152x2048, generated for this bounty
only from the prompt in PROMPT below). This script only crops/resizes
(LANCZOS) and draws text (DejaVu fonts) deterministically.

Output: entry.png, 1024x1024, <= 1 MiB. PNG is tried first; if the PNG is
over 1 MiB the entry is saved as JPEG quality 85 under the same name
entry.png (the brief allows PNG or JPEG named entry.png). Re-running this
script on the same poster-raw file always writes identical bytes.
"""
import os

from PIL import Image, ImageDraw, ImageFont

POSTER = "media-generation-poster-raw-0-bc0c88ee-20a5-4ba4-b701-f52654e1d525.png"
DST = "entry.png"
W, H = 1024, 1024
LIMIT = 1_048_576  # 1 MiB

PAPER = (247, 243, 236)
INK = (20, 24, 32)
NAVY = (18, 33, 62)
RED = (178, 34, 34)
GREY = (92, 96, 104)
CARD = (255, 255, 255)
RULE = (210, 203, 190)

PROMPT = """A vertical 9:16 photorealistic news poster divided into a clean
2-column by 3-row grid of six equal panels with thin dark gaps between them,
each panel a separate dramatic news scene. Absolutely no text, no letters,
no numbers, no digits, no captions, no logos, no watermarks anywhere in the
image. No identifiable real people, no faces in close-up.
Top-left: container port at dusk, cargo ship with colorful containers
stopped before a tall concrete barrier wall across the harbor (US tariffs).
Top-right: oil refinery at night, thick black smoke column, flames
(Ras Tanura attack). Middle-left: ring road highway at night, overturned
fuel tanker engulfed in flames, charred cars, fire truck (Cairo fire).
Middle-right: space station above Earth at sunrise, rocket launching
(Shenzhou-24 / Tiangong). Bottom-left: military airfield at dawn, fighter
jets, one damaged jet smoking, explosion glow (Savasleyka strike).
Bottom-right: trading floor screen, steep red line chart plunging, computer
microchip in foreground (Nasdaq AI sell-off). Cinematic photojournalistic
style, sharp detail, rich color."""

# Panel bounds inside the poster (2 cols x 3 rows, thin dark gaps).
PANELS = {
    "tariffs": (6, 6, 570, 677),
    "refinery": (582, 6, 1146, 677),
    "cairo": (6, 689, 570, 1359),
    "space": (582, 689, 1146, 1359),
    "jets": (6, 1371, 570, 2042),
}

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


F_TITLE = font("DejaVuSerif-Bold.ttf", 40)
F_DATE = font("DejaVuSans.ttf", 22)
F_BADGE = font("DejaVuSans-Bold.ttf", 28)
F_BADGE_SM = font("DejaVuSans-Bold.ttf", 22)
F_TAG = font("DejaVuSans-Bold.ttf", 18)
F_HEAD = font("DejaVuSans-Bold.ttf", 32)
F_HEAD_SM = font("DejaVuSans-Bold.ttf", 23)
F_BODY = font("DejaVuSans.ttf", 21)
F_BODY_SM = font("DejaVuSans.ttf", 18)
F_SRC = font("DejaVuSans.ttf", 16)
F_FOOT = font("DejaVuSans.ttf", 17)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def crop_to_aspect(im, aspect, fy=0.5):
    """Crop im to the given w/h aspect, window centred at vertical
    fraction fy of the image (0 = top, 1 = bottom)."""
    w, h = im.size
    if w / h > aspect:  # too wide: crop width
        nw = int(h * aspect)
        x0 = (w - nw) // 2
        return im.crop((x0, 0, x0 + nw, h))
    nh = int(w / aspect)
    y0 = int((h - nh) * fy)
    return im.crop((0, y0, w, y0 + nh))


def main() -> None:
    poster = Image.open(POSTER).convert("RGB")
    panels = {}
    for key, box in PANELS.items():
        panels[key] = poster.crop(box)

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead (date is stated here, as the brief requires) ----
    d.rectangle([0, 0, W, 100], fill=NAVY)
    d.text((36, 22), "THE WORLD IN ONE PICTURE", font=F_TITLE,
           fill=(255, 255, 255))
    d.text((36, 68), "THURSDAY, 26 NOVEMBER 2026", font=F_DATE,
           fill=(200, 205, 215))
    d.rectangle([W - 168, 0, W, 100], fill=RED)
    d.text((W - 150, 18), "26 NOV", font=F_BADGE, fill=(255, 255, 255))
    d.text((W - 150, 56), "2026", font=F_BADGE_SM, fill=(255, 235, 235))

    # ---- Lead story: US tariffs ----
    lx, ly, lw, lh = 36, 112, 952, 244
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=CARD, outline=RULE, width=2)
    d.rectangle([lx, ly, lx + 10, ly + lh], fill=RED)
    lead_img = crop_to_aspect(panels["tariffs"], 360 / 244, fy=0.55)
    lead_img = lead_img.resize((360, 244), Image.LANCZOS)
    img.paste(lead_img, (lx + 10, ly))
    tx = lx + 390
    d.text((tx, ly + 14), "TRADE  \u00b7  TOP STORY", font=F_TAG, fill=RED)
    d.text((tx, ly + 40), "US HITS 14 PARTNERS", font=F_HEAD, fill=INK)
    d.text((tx, ly + 78), "WITH NEW TARIFFS", font=F_HEAD, fill=INK)
    lead_body = ("Trump proposes levies up to 40% on China in a new "
                 "Section 301 fight over excess factory capacity. Public "
                 "comment runs to Jan 5.")
    y = ly + 124
    for ln in wrap(d, lead_body, F_BODY, lw - 390 - 20)[:3]:
        d.text((tx, y), ln, font=F_BODY, fill=(48, 52, 62))
        y += 27
    d.text((tx, ly + lh - 30), "Sources: Reuters \u00b7 NPR \u00b7 CNBC",
           font=F_SRC, fill=GREY)

    # ---- 2x2 grid ----
    cards = [
        ("refinery", "ENERGY", "HOUTHIS HIT SAUDI'S BIGGEST REFINERY",
         "Ras Tanura hit; smoke over 600 sq km.",
         "Source: Reuters", 0.45),
        ("cairo", "DISASTER", "CAIRO TANKER FIRE KILLS 31",
         "Tanker overturns on Ring Road; 31 killed.",
         "Sources: AP \u00b7 Al Jazeera", 0.5),
        ("space", "SPACE", "FIRST FOREIGN ASTRONAUT REACHES TIANGONG",
         "Shenzhou-24 docks; first foreign guest aboard.",
         "Sources: Xinhua \u00b7 SpacePolicyOnline", 0.45),
        ("jets", "WAR", "UKRAINE HITS FIVE JETS AT RUSSIAN AIRBASE",
         "Five jets hit at Savasleyka airbase.",
         "Source: Reuters", 0.55),
    ]
    gx, gy = 36, 368
    cw, ch, gap = 468, 298, 16
    for i, (key, tag, head, body, src, fy) in enumerate(cards):
        x = gx + (i % 2) * (cw + gap)
        yy = gy + (i // 2) * (ch + gap)
        d.rectangle([x, yy, x + cw, yy + ch], fill=CARD, outline=RULE, width=2)
        d.rectangle([x, yy, x + cw, yy + 6], fill=NAVY)
        pic = crop_to_aspect(panels[key], cw / 148, fy=fy)
        pic = pic.resize((cw, 148), Image.LANCZOS)
        img.paste(pic, (x, yy + 6))
        # Fixed text stack: tag / headline (<=2 lines) / one-line body / source.
        # Slots are sized so nothing can run into the next line or the card edge.
        d.text((x + 18, yy + 160), tag, font=F_TAG, fill=RED)
        hy = yy + 184
        for ln in wrap(d, head, F_HEAD_SM, cw - 36)[:2]:
            d.text((x + 18, hy), ln, font=F_HEAD_SM, fill=INK)
            hy += 27
        d.text((x + 18, yy + 242), body, font=F_BODY_SM, fill=(48, 52, 62))
        d.text((x + 18, yy + 268), src, font=F_SRC, fill=GREY)

    # ---- Footer ----
    fy = gy + 2 * ch + gap + 10
    d.line([36, fy, W - 36, fy], fill=RULE, width=2)
    d.text((36, fy + 8),
           "Sources: Reuters \u00b7 AP \u00b7 NPR \u00b7 CNBC \u00b7 Al Jazeera \u00b7 "
           "Xinhua \u00b7 SpacePolicyOnline \u00b7 Irish Times",
           font=F_FOOT, fill=GREY)

    # ---- Save: PNG if it fits in 1 MiB, else JPEG (brief allows either) ----
    img.save(DST, "PNG", optimize=True)
    size = os.path.getsize(DST)
    fmt = "PNG"
    if size > LIMIT:
        img.save(DST, "JPEG", quality=85, optimize=True)
        size = os.path.getsize(DST)
        fmt = "JPEG q85"
    if size > LIMIT:
        img.save(DST, "JPEG", quality=75, optimize=True)
        size = os.path.getsize(DST)
        fmt = "JPEG q75"
    print("saved", DST, img.size, fmt, size, "bytes")


if __name__ == "__main__":
    main()
