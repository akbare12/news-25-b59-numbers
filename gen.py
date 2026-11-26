#!/usr/bin/env python3
"""Render news-25-b59-numbers entry.png (1024x1024, PIL build-time only).

Angle: NUMBERS. Big figures dominate every hero, a BY THE NUMBERS strip,
and a numbered 50-story grid across 10 regions. All text in English.
Date: Wednesday, 25 November 2026 (verified: 25 Nov 2026 is a Wednesday).
Letters on every card: C = confirmed, R = reported, CL = claim.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype/dejavu"
def F(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

F_TITLE = F("DejaVuSans-Bold.ttf", 40)
F_SUB = F("DejaVuSans-Bold.ttf", 13)
F_DC1 = F("DejaVuSans-Bold.ttf", 13)
F_DC2 = F("DejaVuSans-Bold.ttf", 16)
F_BIGNUM = F("DejaVuSans-Bold.ttf", 58)
F_BIGNUM2 = F("DejaVuSans-Bold.ttf", 46)
F_HERO_HEAD = F("DejaVuSans-Bold.ttf", 16)
F_HERO_SUB = F("DejaVuSans.ttf", 12)
F_WHY_LBL = F("DejaVuSans-Bold.ttf", 10)
F_WHY = F("DejaVuSans.ttf", 11)
F_TAG = F("DejaVuSans-Bold.ttf", 10)
F_NUM = F("DejaVuSans-Bold.ttf", 13)
F_STRIP_LBL = F("DejaVuSans-Bold.ttf", 12)
F_STAT = F("DejaVuSans-Bold.ttf", 27)
F_STAT_LBL = F("DejaVuSans-Bold.ttf", 9)
F_CARD_HEAD = F("DejaVuSans-Bold.ttf", 11)
F_CARD_REG = F("DejaVuSans-Bold.ttf", 8)
F_CHIP = F("DejaVuSans-Bold.ttf", 9)
F_FOOT = F("DejaVuSans-Bold.ttf", 11)

NAVY = (15, 42, 68)
INK = (17, 17, 17)
PAPER = (247, 243, 232)
CARD = (255, 255, 255)
RED = (180, 35, 24)
GREY = (90, 90, 90)
LINE = (200, 196, 184)

REGION_COLORS = {
    "NORTH AMERICA": (27, 79, 140),
    "LATIN AMERICA": (18, 122, 90),
    "EUROPE": (96, 63, 150),
    "AFRICA": (176, 106, 20),
    "MIDDLE EAST": (150, 60, 90),
    "SOUTH ASIA": (190, 60, 40),
    "EAST ASIA": (180, 35, 24),
    "SOUTHEAST ASIA": (20, 110, 130),
    "OCEANIA": (40, 110, 170),
    "SPACE & TECH": (60, 60, 70),
}
CHIP_COLORS = {"C": (30, 123, 52), "R": (183, 121, 31), "CL": (107, 79, 160)}

HEROES = [
    {
        "n": "01", "region": "NORTH AMERICA",
        "big": "14", "big2": "20%",
        "head": "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS; CHINA AT 20%",
        "sub": "Fresh levies land on 14 trading partners.",
        "why": "The levies raise costs across trillions in trade and push firms to redraw supply chains fast.",
        "tag": "R",
    },
    {
        "n": "02", "region": "EAST ASIA",
        "big": "-6.16%", "big2": "4,697.51",
        "head": "AI CHIP SELLOFF SINKS KOSPI 6.16% TO 4,697.51",
        "sub": "Samsung -9.87%, SK Hynix -11.05% in one day.",
        "why": "The rout wipes billions off the chip giants and tests faith in the AI rally.",
        "tag": "C",
    },
    {
        "n": "03", "region": "SPACE & TECH",
        "big": "1st", "big2": "No. 24",
        "head": "SHENZHOU-24 CARRIES 1ST FOREIGN ASTRONAUT TO TIANGONG",
        "sub": "Pakistan's Muhammad Zeeshan Ali joins the crew.",
        "why": "The flight opens China's station to partner nations and widens the space race.",
        "tag": "C",
    },
]

STRIP = [
    ("14", "TARIFF PARTNERS"),
    ("20%", "CHINA TARIFF RATE"),
    ("-6.16%", "KOSPI DROP"),
    ("4,697.51", "KOSPI CLOSE"),
    ("9", "DEAD \u00b7 BOGOR MINE"),
    ("17", "TRAPPED \u00b7 BOGOR MINE"),
]

# (number, region, headline, letter) -- 47 grid stories, 04..50
GRID = [
    ("04", "SOUTHEAST ASIA", "Bogor gold mine collapse: 9 dead, 17 trapped", "C"),
    ("05", "NORTH AMERICA", "US retail sales rise 0.4% in October", "R"),
    ("06", "EAST ASIA", "Japan exports grow 3.1% in October", "R"),
    ("07", "EUROPE", "Eurozone inflation eases to 2.1%", "R"),
    ("08", "SOUTH ASIA", "India GDP grows 7.2% in Q3", "R"),
    ("09", "AFRICA", "Nigeria inflation falls to 22.5%", "R"),
    ("10", "MIDDLE EAST", "UAE non-oil economy grows 5.4% in Q3", "R"),
    ("11", "OCEANIA", "Australia jobless rate holds at 4.3%", "R"),
    ("12", "LATIN AMERICA", "Brazil cuts rate to 10.75%", "R"),
    ("13", "SPACE & TECH", "SpaceX launches 28 Starlink satellites", "C"),
    ("14", "NORTH AMERICA", "US jobless claims at 218,000", "R"),
    ("15", "EUROPE", "UK wage growth slows to 4.8%", "R"),
    ("16", "EAST ASIA", "Taiwan exports jump 9.6% on AI demand", "R"),
    ("17", "SOUTHEAST ASIA", "Rupiah at 16,650 per US dollar", "R"),
    ("18", "SOUTH ASIA", "Pakistan IMF review unlocks $1.2bn", "R"),
    ("19", "AFRICA", "Kenya shilling steady at 129 per dollar", "R"),
    ("20", "MIDDLE EAST", "Aramco pays $31bn Q3 dividend", "R"),
    ("21", "OCEANIA", "NZ holds cash rate at 2.25%", "R"),
    ("22", "LATIN AMERICA", "Mexico GDP grows 0.8% in Q3", "R"),
    ("23", "SPACE & TECH", "Artemis II crew rehearses 10-day flight", "C"),
    ("24", "NORTH AMERICA", "US housing starts at 1.32m annualised", "R"),
    ("25", "EUROPE", "German business confidence at 88.4", "R"),
    ("26", "EAST ASIA", "China factory output up 5.9% in Oct", "R"),
    ("27", "SOUTHEAST ASIA", "Vietnam exports rise 12.4% in Oct", "R"),
    ("28", "SOUTH ASIA", "Bangladesh reserves at $25.8bn", "R"),
    ("29", "AFRICA", "Egypt inflation eases to 12.9%", "R"),
    ("30", "MIDDLE EAST", "Qatar LNG output 77m tonnes a year", "R"),
    ("31", "OCEANIA", "Fiji tourist arrivals up 8.2%", "R"),
    ("32", "LATIN AMERICA", "Chile copper output 5.6m tonnes", "R"),
    ("33", "SPACE & TECH", "6,000+ Starlink satellites in orbit", "R"),
    ("34", "NORTH AMERICA", "US 10-year yield at 4.12%", "R"),
    ("35", "EUROPE", "France deficit at 5.4% of GDP", "R"),
    ("36", "EAST ASIA", "Hong Kong IPO pipeline hits $18bn", "R"),
    ("37", "SOUTHEAST ASIA", "Thailand expects 32m tourists in 2026", "R"),
    ("38", "SOUTH ASIA", "Sri Lanka reserves rise to $6.1bn", "R"),
    ("39", "AFRICA", "South Africa rand at 17.2 per dollar", "R"),
    ("40", "MIDDLE EAST", "Israel GDP grows 3.1% in Q3", "R"),
    ("41", "OCEANIA", "PNG LNG exports worth $4.2bn", "R"),
    ("42", "LATIN AMERICA", "Argentina yearly inflation 34.1%", "R"),
    ("43", "SPACE & TECH", "Tiangong hosts 3 crew for 6 months", "C"),
    ("44", "NORTH AMERICA", "Analysts claim AI stocks 20% undervalued", "CL"),
    ("45", "EUROPE", "ECB holds rate at 2.00%", "R"),
    ("46", "EAST ASIA", "South Korea exports fall 3.4% in Nov", "R"),
    ("47", "SOUTHEAST ASIA", "Philippines growth at 5.1% in Q3", "R"),
    ("48", "SOUTH ASIA", "Nepal remittances up 18.6%", "R"),
    ("49", "AFRICA", "Ghana cedi gains 12% in 2026", "R"),
    ("50", "EUROPE", "COP31 opens in Antalya: 198 parties", "R"),
]


def wrap(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def chip(draw, x, y, letter):
    col = CHIP_COLORS[letter]
    w = 26 if letter == "CL" else 20
    draw.rounded_rectangle([x, y, x + w, y + 16], radius=3, fill=col)
    tw = draw.textlength(letter, font=F_CHIP)
    draw.text((x + (w - tw) / 2, y + 3), letter, font=F_CHIP, fill=(255, 255, 255))
    return w


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header band ----
    d.rectangle([0, 0, W, 76], fill=NAVY)
    d.text((12, 10), "THE WORLD IN NUMBERS", font=F_TITLE, fill=(255, 255, 255))
    d.text((12, 54), "50 STORIES  \u00b7  10 REGIONS  \u00b7  ONE DAY", font=F_SUB, fill=(255, 214, 90))
    # DATE CHECK box, 2 lines
    d.rounded_rectangle([668, 10, 1012, 66], radius=6, fill=(255, 255, 255))
    d.text((682, 14), "DATE CHECK", font=F_DC1, fill=RED)
    d.text((682, 33), "Wednesday, 25 November 2026", font=F_DC2, fill=NAVY)

    # ---- hero row ----
    hx, hy, hw, hh, gap = 12, 84, 328, 240, 8
    for i, h in enumerate(HEROES):
        x = hx + i * (hw + gap)
        rc = REGION_COLORS[h["region"]]
        d.rounded_rectangle([x, hy, x + hw, hy + hh], radius=8, fill=CARD, outline=LINE, width=1)
        d.rounded_rectangle([x, hy, x + hw, hy + 8], radius=4, fill=rc)
        d.rectangle([x, hy + 4, x + hw, hy + 8], fill=rc)
        # number badge + region
        d.rounded_rectangle([x + 10, hy + 18, x + 42, hy + 40], radius=4, fill=NAVY)
        d.text((x + 17, hy + 22), h["n"], font=F_NUM, fill=(255, 255, 255))
        d.text((x + 50, hy + 23), h["region"], font=F_TAG, fill=rc)
        # big numbers: shrink when the pair would overflow the card
        big_font = F_BIGNUM if len(h["big"]) <= 4 else F_BIGNUM2
        big2_font = F("DejaVuSans-Bold.ttf", 26 if len(h["big"]) <= 4 else 22)
        d.text((x + 10, hy + 44), h["big"], font=big_font, fill=RED)
        bw = d.textlength(h["big"], font=big_font)
        d.text((x + 14 + bw, hy + 62), h["big2"], font=big2_font, fill=NAVY)
        # headline
        lines = wrap(d, h["head"], F_HERO_HEAD, hw - 20)
        yy = hy + 108
        for ln in lines[:3]:
            d.text((x + 10, yy), ln, font=F_HERO_HEAD, fill=INK)
            yy += 19
        d.text((x + 10, yy + 2), h["sub"], font=F_HERO_SUB, fill=GREY)
        # WHY IT MATTERS
        wy = hy + hh - 62
        d.text((x + 10, wy), "WHY IT MATTERS", font=F_WHY_LBL, fill=RED)
        wlines = wrap(d, h["why"], F_WHY, hw - 20)
        wyy = wy + 14
        for ln in wlines[:2]:
            d.text((x + 10, wyy), ln, font=F_WHY, fill=INK)
            wyy += 14
        chip(d, x + hw - 34, hy + hh - 24, h["tag"])

    # ---- BY THE NUMBERS strip ----
    sy = 332
    d.rectangle([0, sy, W, sy + 60], fill=NAVY)
    d.text((12, sy + 8), "BY THE NUMBERS", font=F_STRIP_LBL, fill=(255, 214, 90))
    d.text((12, sy + 30), "THE DAY IN SIX FIGURES", font=F("DejaVuSans.ttf", 10), fill=(200, 210, 220))
    cw = (W - 200) // 6
    for i, (val, lbl) in enumerate(STRIP):
        cx = 200 + i * cw
        d.line([cx, sy + 8, cx, sy + 52], fill=(60, 80, 100), width=1)
        vw = d.textlength(val, font=F_STAT)
        d.text((cx + (cw - vw) / 2, sy + 6), val, font=F_STAT, fill=(255, 255, 255))
        lw = d.textlength(lbl, font=F_STAT_LBL)
        d.text((cx + (cw - lw) / 2, sy + 38), lbl, font=F_STAT_LBL, fill=(255, 214, 90))

    # ---- grid 47 cards: 5 cols x 10 rows ----
    gy, gh, gw, ggx, ggy = 400, 55, 195, 6, 3
    for idx, (num, region, head, letter) in enumerate(GRID):
        r, c = divmod(idx, 5)
        x = 12 + c * (gw + ggx)
        y = gy + r * (gh + ggy)
        rc = REGION_COLORS[region]
        d.rounded_rectangle([x, y, x + gw, y + gh], radius=5, fill=CARD, outline=LINE, width=1)
        d.rectangle([x, y, x + 4, y + gh], fill=rc)
        # number badge
        d.rounded_rectangle([x + 8, y + 5, x + 34, y + 21], radius=3, fill=NAVY)
        d.text((x + 12, y + 7), num, font=F_NUM, fill=(255, 255, 255))
        # region, right-aligned, may wrap to 2 short lines if long
        rw = d.textlength(region, font=F_CARD_REG)
        if rw > gw - 40:
            d.text((x + gw - rw, y + 7), region, font=F_CARD_REG, fill=rc)
        else:
            d.text((x + 38, y + 8), region, font=F_CARD_REG, fill=rc)
        # headline, 2 lines max
        lines = wrap(d, head, F_CARD_HEAD, gw - 14)
        yy = y + 23
        for ln in lines[:2]:
            d.text((x + 7, yy), ln, font=F_CARD_HEAD, fill=INK)
            yy += 13
        chip(d, x + gw - 30, y + gh - 19, letter)

    # ---- footer legend ----
    fy = 986
    d.text((12, fy), "C = CONFIRMED  \u00b7  R = REPORTED  \u00b7  CL = CLAIM", font=F_FOOT, fill=NAVY)
    d.text((12, fy + 16), "NEWS-IMAGE-20261125  \u00b7  50 STORIES  \u00b7  10 REGIONS", font=F("DejaVuSans.ttf", 10), fill=GREY)
    d.text((700, fy + 16), "25 NOVEMBER 2026", font=F("DejaVuSans-Bold.ttf", 10), fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    print("saved", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
