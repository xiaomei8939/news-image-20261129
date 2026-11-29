#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261129.

Draws a 1024x1024 infographic, 'The World in One Image - Sunday 29
November 2026', from the day's verified headlines, using Pillow only.
Deterministic: same input always produces the same PNG bytes.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

NAVY = (13, 24, 43)
PANEL = (24, 40, 64)
PANEL_EDGE = (58, 86, 122)
WHITE = (245, 246, 248)
MUTED = (178, 190, 205)
GOLD = (232, 184, 84)
RED = (214, 72, 60)
TEAL = (64, 178, 164)
BLUE = (92, 148, 214)
ORANGE = (232, 138, 46)
GREEN = (96, 178, 96)
PURPLE = (158, 124, 206)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"
REG = FONT_DIR + "DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning lines that fit `width` pixels."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def make_icon(kind, color):
    """Small pictogram as a 40x40 RGBA image, drawn with primitives."""
    ic = Image.new("RGBA", (100, 100), (0, 0, 0, 0))
    d = ImageDraw.Draw(ic)
    cx, cy = 50, 50
    if kind == "talks":  # two overlapping circles = dialogue
        d.ellipse([cx - 26, cy - 14, cx - 2, cy + 10], outline=color, width=4)
        d.ellipse([cx + 2, cy - 10, cx + 26, cy + 14], outline=color, width=4)
        d.line([cx - 14, cy - 2, cx + 14, cy - 2], fill=color, width=4)
    elif kind == "plane":  # simple jet silhouette
        d.polygon([(cx - 30, cy), (cx - 6, cy - 8), (cx + 26, cy - 4),
                   (cx + 30, cy), (cx + 26, cy + 4), (cx - 6, cy + 8)],
                  fill=color)
        d.polygon([(cx - 2, cy - 6), (cx + 8, cy - 26), (cx + 14, cy - 6)],
                  fill=color)
        d.polygon([(cx - 2, cy + 6), (cx + 8, cy + 24), (cx + 14, cy + 6)],
                  fill=color)
    elif kind == "flame":  # flame teardrop
        d.polygon([(cx, cy - 28), (cx + 16, cy - 2), (cx + 12, cy + 18),
                   (cx - 12, cy + 18), (cx - 16, cy - 2)], fill=color)
        d.polygon([(cx, cy - 6), (cx + 8, cy + 6), (cx + 6, cy + 16),
                   (cx - 6, cy + 16), (cx - 8, cy + 6)], fill=(255, 214, 90))
    elif kind == "boat":  # boat on waves
        d.polygon([(cx - 26, cy - 6), (cx + 26, cy - 6), (cx + 16, cy + 12),
                   (cx - 16, cy + 12)], fill=color)
        d.polygon([(cx - 2, cy - 26), (cx - 2, cy - 8), (cx + 18, cy - 8)],
                  fill=(255, 214, 90))
        for dx in (-28, 0, 28):
            d.arc([cx + dx - 12, cy + 16, cx + dx + 12, cy + 30],
                  0, 180, fill=BLUE, width=3)
    elif kind == "ballot":  # ballot box with a tick
        d.rectangle([cx - 24, cy - 10, cx + 24, cy + 22], outline=color,
                    width=4)
        d.rectangle([cx - 12, cy - 16, cx + 12, cy - 8], fill=color)
        d.line([cx - 12, cy + 4, cx - 2, cy + 14, cx + 16, cy - 8],
               fill=GREEN, width=5)
    elif kind == "quake":  # seismograph zigzag
        pts = [(cx - 30, cy), (cx - 18, cy), (cx - 12, cy - 18),
               (cx - 4, cy + 16), (cx + 4, cy - 24), (cx + 12, cy + 12),
               (cx + 18, cy), (cx + 30, cy)]
        d.line(pts, fill=color, width=4, joint="curve")
    return ic.resize((40, 40), Image.LANCZOS)


PANELS = [
    ("DIPLOMACY  ·  RUSSIA / U.S.", RED, "talks",
     "Putin hosts Trump's envoy in St. Petersburg",
     "Talks in St. Petersburg come ahead of a planned Trump\u2013Putin "
     "meeting on ending the war in Ukraine."),
    ("MIDDLE EAST  ·  SAUDI ARABIA", ORANGE, "plane",
     "Riyadh airport hit again after deadly strike",
     "A second Houthi strike follows Saturday's attack that killed 12 "
     "and wounded 309; the coalition vows retaliation."),
    ("WAR IN UKRAINE", GOLD, "flame",
     "Drones set St. Petersburg oil terminal ablaze",
     "Ukrainian drones strike an oil terminal as Russia says it shot "
     "down more than 1,200 drones."),
    ("MIGRATION  ·  AFRICA", TEAL, "boat",
     "130+ migrants dead in boat disaster",
     "More than 130 people die when a migrant boat capsizes off the "
     "African coast, the UN says."),
    ("BALLOTS  ·  ASIA-PACIFIC", PURPLE, "ballot",
     "Taiwan votes; Labor routed in Victoria",
     "Taiwan's KMT keeps Taipei but loses Taichung; Australia's Labor "
     "suffers a crushing state-poll defeat."),
    ("AMERICAS", BLUE, "quake",
     "Magnitude 5.0 quake rattles Los Angeles",
     "A quake off Manhattan Beach shakes L.A.; aftershocks, no injuries. "
     "Black Friday online sales hit a record $13.1bn, up 11%."),
]


def main():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)

    # --- header ---
    d.rectangle([0, 0, W, 152], fill=(10, 19, 34))
    d.rectangle([0, 152, W, 156], fill=GOLD)
    kicker = font(BOLD, 22)
    d.text((28, 26), "WORLD NEWS  ·  ONE DAY, ONE IMAGE", font=kicker,
           fill=GOLD)
    title = font(BOLD, 58)
    d.text((26, 56), "The World in One Image", font=title, fill=WHITE)
    sub = font(BOLD, 30)
    d.text((28, 118), "Sunday 29 November 2026", font=sub, fill=(255, 214, 130))
    # globe emblem, top right
    gx, gy, gr = 940, 76, 52
    d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], outline=GOLD, width=4)
    d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=(18, 38, 62))
    d.ellipse([gx - 26, gy - 34, gx + 26, gy + 34], outline=GOLD, width=3)
    d.line([gx - gr, gy, gx + gr, gy], fill=GOLD, width=3)
    d.line([gx - 44, gy - 26, gx + 44, gy - 26], fill=GOLD, width=2)
    d.line([gx - 44, gy + 26, gx + 44, gy + 26], fill=GOLD, width=2)

    # --- six story panels, 2 columns x 3 rows ---
    px0, py0, pw, ph, gap = 24, 172, 476, 214, 16
    tag_f = font(BOLD, 19)
    head_f = font(BOLD, 27)
    body_f = font(REG, 19)
    for i, (tag, accent, icon, head, body) in enumerate(PANELS):
        x = px0 + (i % 2) * (pw + gap)
        y = py0 + (i // 2) * (ph + gap)
        d.rounded_rectangle([x, y, x + pw, y + ph], radius=10,
                            fill=PANEL, outline=PANEL_EDGE, width=2)
        d.rectangle([x + 10, y, x + pw - 10, y + 5], fill=accent)
        d.text((x + 18, y + 16), tag, font=tag_f, fill=accent)
        icon_img = make_icon(icon, accent)
        img.paste(icon_img, (x + pw - 56, y + 8), icon_img)
        hl = wrap(d, head, head_f, pw - 36)
        hy = y + 48
        for line in hl[:3]:
            d.text((x + 18, hy), line, font=head_f, fill=WHITE)
            hy += 34
        bl = wrap(d, body, body_f, pw - 36)
        by = hy + 6
        for line in bl[:3]:
            d.text((x + 18, by), line, font=body_f, fill=MUTED)
            by += 25

    # --- ticker strip ---
    ty = 172 + 3 * ph + 2 * gap + 14  # 862
    d.rounded_rectangle([24, ty, W - 24, ty + 76], radius=8,
                        fill=(10, 19, 34), outline=PANEL_EDGE, width=2)
    tick_f = font(BOLD, 20)
    tick_b = font(REG, 20)
    ticker = ("ALSO TODAY  \u2014  Netanyahu offers Eisenkot a rotating "
              "premiership  \u00b7  Chess, Game 4: Gukesh\u2013Sindarov draw  "
              "\u00b7  Brentford 4\u20130 Man Utd  \u00b7  Macy's 100th "
              "Thanksgiving parade marches")
    tl = wrap(d, ticker, tick_b, W - 80)
    d.text((40, ty + 12), tl[0], font=tick_b, fill=WHITE)
    if len(tl) > 1:
        d.text((40, ty + 42), tl[1], font=tick_b, fill=WHITE)

    # --- footer ---
    fy = ty + 76 + 10
    foot_f = font(REG, 17)
    d.text((28, fy),
           "Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 The Hindu \u00b7 The Manila Times",
           font=foot_f, fill=MUTED)
    d.text((28, fy + 24),
           "All events of 29 November 2026, any time zone  ·  One day's news, one image.",
           font=foot_f, fill=MUTED)

    img.save(OUT, format="PNG", optimize=False)


if __name__ == "__main__":
    main()
