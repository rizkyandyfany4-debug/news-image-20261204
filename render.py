#!/usr/bin/env python3
"""Render entry.png for news-image-20261204.

Newspaper front page summing up the world's news of Friday 4 December 2026.
Deterministic: no randomness, no timestamps, fixed layout and text, so two
runs produce byte-identical PNG output.

Stories (all verified against wire reporting of 4 Dec 2026):
- LEAD: Blast kills five at Russia's Sarov nuclear arms centre (AP, Reuters)
- Iran says three oil tankers hit mines in the Strait of Hormuz (Reuters)
- Papua unrest death toll rises to 62 (AP)
- Kremlin's purported Macron-Burnham transcript denounced as fake (AP)
- ALSO: UN weapons/AI conference, Putin skips G20, Philippine VP testifies,
  Houthi strike on a Saudi base (AP / Reuters reporting, 4 Dec 2026).
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 244, 236)
INK = (18, 18, 18)
RED = (178, 34, 34)
GREY = (96, 94, 88)
WHITE = (247, 244, 236)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def centered(d, cx, y, text, f, fill):
    w = d.textlength(text, font=f)
    d.text((cx - w / 2, y), text, font=f, fill=fill)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    cx = W // 2

    # Outer frame
    d.rectangle([16, 16, W - 17, H - 17], outline=INK, width=3)
    d.rectangle([24, 24, W - 25, H - 25], outline=INK, width=1)

    # Masthead
    centered(d, cx, 42, "THE WORLD IN ONE IMAGE", font(SERIF_B, 58), INK)
    centered(d, cx, 118, "FRIDAY, 4 DECEMBER 2026", font(SANS_B, 25), GREY)
    d.line([(48, 160), (W - 48, 160)], fill=INK, width=3)
    d.line([(48, 166), (W - 48, 166)], fill=INK, width=1)

    # ---- LEAD ----
    centered(d, cx, 184, "RUSSIA  ·  NUCLEAR CENTRE BLAST", font(SANS_B, 21), RED)
    lead_head = ["BLAST KILLS FIVE AT RUSSIA'S",
                 "NUCLEAR ARMS CENTRE"]
    y = 214
    for line in lead_head:
        centered(d, cx, y, line, font(SERIF_B, 52), INK)
        y += 62
    lead_body = ("An explosion and fire killed five people at Russia's main "
                 "nuclear weapons research centre in the closed city of "
                 "Sarov. Officials said the blast, at a shop making "
                 "conventional munitions, released no radiation.")
    y += 8
    for line in wrap(d, lead_body, font(SANS, 23), 880):
        centered(d, cx, y, line, font(SANS, 23), INK)
        y += 30
    y += 6
    centered(d, cx, y, "— The Associated Press · Reuters", font(SERIF, 20), GREY)

    # Thick red rule under the lead
    d.line([(48, 522), (W - 48, 522)], fill=RED, width=5)
    d.line([(48, 530), (W - 48, 530)], fill=INK, width=1)

    # ---- THREE SECONDARY STORIES ----
    cols = [
        {
            "kicker": "MIDDLE EAST",
            "head": "Iran says three tankers hit mines in Hormuz",
            "body": ("Iran's Revolutionary Guards said three oil tankers "
                     "struck naval mines in the Strait of Hormuz overnight, "
                     "exploding and catching fire. Reuters could not verify "
                     "the claim."),
            "source": "— Reuters",
        },
        {
            "kicker": "INDONESIA",
            "head": "Papua unrest toll rises to 62",
            "body": ("Police said 62 people have been killed in days of "
                     "unrest across Papua, 39 of them in Wamena. Another 69 "
                     "were injured and more than 11,000 people displaced."),
            "source": "— The Associated Press",
        },
        {
            "kicker": "EUROPE",
            "head": "Kremlin's 'fake' transcript denounced",
            "body": ("Russia read out a purported call between Britain's "
                     "prime minister and France's president. London and "
                     "Paris denounced the transcript as a fabrication."),
            "source": "— The Associated Press",
        },
    ]
    col_x = [48, 360, 672]
    col_w = 304
    y0 = 548
    for x, col in zip(col_x, cols):
        d.text((x, y0), col["kicker"], font=font(SANS_B, 18), fill=RED)
        y = y0 + 28
        for line in wrap(d, col["head"], font(SERIF_B, 25), col_w):
            d.text((x, y), line, font=font(SERIF_B, 25), fill=INK)
            y += 31
        y += 6
        for line in wrap(d, col["body"], font(SANS, 18), col_w):
            d.text((x, y), line, font=font(SANS, 18), fill=INK)
            y += 24
        y += 4
        d.text((x, y), col["source"], font=font(SERIF, 16), fill=GREY)
    # Vertical dividers between columns
    for vx in (344, 656):
        d.line([(vx, 548), (vx, 828)], fill=(200, 196, 186), width=1)

    d.line([(48, 846), (W - 48, 846)], fill=INK, width=1)

    # ---- ALSO STRIP ----
    d.rectangle([48, 862, W - 48, 982], fill=INK)
    d.text((68, 876), "ALSO", font=font(SANS_B, 20), fill=(232, 90, 90))
    also = ("UN conference urges human control of all weapons as AI spreads  ·  "
            "Putin skips G20 summit  ·  Philippine VP testifies in impeachment "
            "trial  ·  Houthis strike Saudi base, Syria navy chief killed")
    y = 906
    for line in wrap(d, also, font(SANS, 18), 888):
        d.text((68, y), line, font=font(SANS, 18), fill=WHITE)
        y += 24

    return img


if __name__ == "__main__":
    render().save("entry.png", format="PNG")
    print("wrote entry.png")
