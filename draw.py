#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news summary image (1024x1024 PNG).

Scheme B: visual-first infographic, NOT a dense newspaper page.
  - Dark "night desk" theme, gold accents.
  - Masthead with the day in big serif type.
  - Hero: a real world map (country polygons baked into world.py) with 8
    numbered gold pins where the news broke.
  - 8 numbered story rows below the map: big headline + one-line deck.
  - Bottom: markets strip + sources footer.
Drawn with PIL + Noto fonts (no AI image generation), so every word is crisp.
Runs offline from data baked into this file and world.py; no network.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from world import POLYGONS

W, H = 1024, 1024
BG = (13, 27, 42)          # deep navy
LAND = (46, 78, 115)       # continent fill
LAND_LINE = (85, 119, 159)  # continent outline
GRAT = (22, 40, 61)        # graticule
GOLD = (217, 164, 65)
WHITE = (245, 241, 232)
MUTED = (159, 179, 200)
PANEL = (19, 39, 61)
RULE = (30, 58, 85)
RED = (228, 87, 46)
GREEN = (63, 166, 106)
NAVY = (13, 27, 42)

F = "/usr/share/fonts/truetype/noto/"


def font(name, size):
    return ImageFont.truetype(F + name, size)


SERIF_B = lambda s: font("NotoSerif-Bold.ttf", s)
SANS_B = lambda s: font("NotoSans-Bold.ttf", s)
SANS = lambda s: font("NotoSans-Regular.ttf", s)

# ---------------------------------------------------------------- stories
# (headline, deck, region tag, lon, lat, offset-dx, offset-dy)
STORIES = [
    ("EU SUMMIT FAILS ON UKRAINE CASH",
     "No deal on the €45bn Ukraine loan or the 2028–34 budget after 12+ hours of talks.",
     "EUROPE", 4.35, 50.85, 0, 0),
    ("MISSILE HITS SAUDI REFINERY",
     "Houthi strike on Aramco's Jazan refinery kills one worker; some operations halted.",
     "MIDDLE EAST", 42.55, 16.9, 0, 0),
    ("TANKERS HIT BY MINES OFF OMAN",
     "Two tankers hit by mines near Oman's Khasab port; Kuwait summons Iran's envoy.",
     "MIDDLE EAST", 56.3, 26.6, 0, 0),
    ("155 DRONES HIT UKRAINE IN A NIGHT",
     "Russia launches 155 drones overnight; defences down 110, one killed in Zaporizhzhia.",
     "UKRAINE", 30.5, 50.45, 0, 0),
    ("STORM WRECKS THANKSGIVING",
     "Thanksgiving storm cancels 400 flights, cuts power to 724,000; Macy's parade moved to Saturday.",
     "USA", -74.0, 40.7, 0, 0),
    ("HACKERS BREACH US AIR FORCE CLOUD",
     "Intruders hit the USAF's flagship Cloud One platform, Reuters reports.",
     "USA", -77.0, 38.9, 26, 22),
    ("NEW ZEALAND HUNG PARLIAMENT",
     "Final count leaves the coalition one seat short; the Opportunity Party decides.",
     "OCEANIA", 174.8, -41.3, 0, 0),
    ("EBOLA PASSES 12,000 CASES IN CONGO",
     "12,021 infections and 5,904 deaths as fighting in Ituri hampers responders.",
     "AFRICA", 15.3, -4.3, 0, 0),
]

# Map frame (equirectangular, lon -180..180, lat 84..-58).
MX0, MX1, MY0, MY1 = 24, 1000, 158, 548
LAT_TOP, LAT_BOT = 84.0, -58.0


def project(lon, lat):
    x = MX0 + (lon + 180.0) / 360.0 * (MX1 - MX0)
    y = MY0 + (LAT_TOP - lat) / (LAT_TOP - LAT_BOT) * (MY1 - MY0)
    return x, y


def draw_spaced(d, xy, text, fnt, fill, spacing=3):
    """Draw text with extra letter spacing (for kickers)."""
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=fnt, fill=fill)
        x += fnt.getlength(ch) + spacing
    return x


def fit_font(name, start, text, max_w, minimum=10):
    """Largest font size (<= start) at which text fits max_w."""
    size = start
    while size > minimum:
        f = font(name, size)
        if f.getlength(text) <= max_w:
            return f
        size -= 1
    return font(name, minimum)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---------------------------------------------------------- masthead
    draw_spaced(d, (32, 26), "THE WORLD IN ONE DAY", SANS_B(20), GOLD, spacing=4)
    d.text((992, 26), "WORLD NEWS", font=SANS_B(20), fill=WHITE, anchor="ra")
    d.text((32, 52), "FRIDAY, 27 NOVEMBER 2026", font=SERIF_B(50), fill=WHITE)
    # stat box, top right
    d.rounded_rectangle([824, 54, 992, 106], radius=8, outline=GOLD, width=2)
    d.text((908, 60), "8 STORIES", font=SANS_B(24), fill=GOLD, anchor="ma")
    d.text((908, 88), "THAT DEFINED THE DAY", font=SANS_B(12), fill=MUTED, anchor="ma")
    d.line([(32, 122), (992, 122)], fill=GOLD, width=3)

    # ---------------------------------------------------------- map caption
    draw_spaced(d, (32, 138), "THE DAY ON THE MAP", SANS_B(16), GOLD, spacing=3)
    # small gold dot (drawn, not a glyph: ● is missing from the font),
    # placed just left of the right-aligned legend text
    _legend = "WHERE THE NEWS BROKE"
    _lw = SANS_B(14).getlength(_legend)
    _lx = 992 - _lw
    d.ellipse([_lx - 22, 141, _lx - 10, 153], fill=GOLD)
    d.text((992, 138), _legend, font=SANS_B(14), fill=MUTED, anchor="ra")

    # ---------------------------------------------------------- map
    d.rectangle([MX0, MY0, MX1, MY1], outline=RULE, width=1)
    for lon in range(-150, 181, 30):  # graticule
        x, _ = project(lon, 0)
        d.line([(x, MY0), (x, MY1)], fill=GRAT, width=1)
    for lat in range(-30, 85, 30):
        _, y = project(0, lat)
        d.line([(MX0, y), (MX1, y)], fill=GRAT, width=1)
    for poly in POLYGONS:
        pts = [project(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_LINE)

    # pins (numbered, gold; Washington offset with a leader line)
    pin_xy = []
    for i, st in enumerate(STORIES, start=1):
        _, _, _, lon, lat, dx, dy = st
        x, y = project(lon, lat)
        cx, cy = x + dx, y + dy
        if dx or dy:
            d.line([(x, y), (cx, cy)], fill=GOLD, width=2)
            d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=GOLD)
        d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=GOLD,
                  outline=WHITE, width=2)
        d.text((cx, cy), str(i), font=SANS_B(16), fill=NAVY, anchor="mm")
        pin_xy.append((cx, cy))

    # ---------------------------------------------------------- story rows
    y = 570
    ROW_H = 46
    for i, st in enumerate(STORIES, start=1):
        headline, deck, tag, _, _, _, _ = st
        # number chip
        d.ellipse([32, y + 8, 60, y + 36], fill=GOLD)
        d.text((46, y + 22), str(i), font=SANS_B(18), fill=NAVY, anchor="mm")
        # headline (fit) + region tag right-aligned
        hf = fit_font("NotoSans-Bold.ttf", 24, headline, 760)
        d.text((72, y + 2), headline, font=hf, fill=WHITE)
        d.text((992, y + 6), tag, font=SANS_B(14), fill=GOLD, anchor="ra")
        # deck (fit)
        df = fit_font("NotoSans-Regular.ttf", 17, deck, 920)
        d.text((72, y + 27), deck, font=df, fill=MUTED)
        y += ROW_H
    # thin rule under the rows
    d.line([(32, 940), (992, 940)], fill=RULE, width=1)

    # ---------------------------------------------------------- markets strip
    # Arrows are drawn as triangles: ▲▼ glyphs are missing from the font.
    d.rounded_rectangle([24, 948, 1000, 988], radius=8, fill=PANEL)
    # (kind, text, color): kind "text" draws the string, "up"/"down" draws
    # a small triangle of the given colour.
    segments = [
        ("text", "MARKETS   ", GOLD),
        ("text", "BRENT $95.44 ", WHITE), ("down", "1.2%   ", RED),
        ("text", "WTI $83.08 ", WHITE), ("down", "0.7%   ", RED),
        ("text", "GOLD $3,654 ", WHITE), ("up", "2.5%   ", GREEN),
        ("text", "NIKKEI +2.1%   ", WHITE),
        ("text", "SENSEX -989 PTS", WHITE),
    ]
    size = 19
    while size > 12:
        fnt = font("NotoSans-Bold.ttf", size)
        total = 0
        for kind, text, _ in segments:
            if kind == "text":
                total += fnt.getlength(text)
            else:
                total += 12 + fnt.getlength(text)  # triangle + gap + text
        if total <= 940:
            break
        size -= 1
    fnt = font("NotoSans-Bold.ttf", size)
    x = (W - total) / 2
    cy = 968
    for kind, text, color in segments:
        if kind == "text":
            d.text((x, cy), text, font=fnt, fill=color, anchor="lm")
            x += fnt.getlength(text)
        else:
            # triangle centred on the text line, 10px wide, 9px tall
            tx = x + 5
            if kind == "up":
                d.polygon([(tx - 5, cy + 4), (tx + 5, cy + 4), (tx, cy - 5)],
                          fill=color)
            else:
                d.polygon([(tx - 5, cy - 4), (tx + 5, cy - 4), (tx, cy + 5)],
                          fill=color)
            x += 12
            d.text((x, cy), text, font=fnt, fill=color, anchor="lm")
            x += fnt.getlength(text)

    # ---------------------------------------------------------- footer
    d.text((32, 998), "World news in one image  •  Friday, 27 November 2026",
           font=SANS(15), fill=MUTED)
    d.text((992, 998), "Sources: Reuters, AP, AFP, NDTV, Moneycontrol, CNA",
           font=SANS(15), fill=MUTED, anchor="ra")

    out_work = "/home/hatch/workspace/makefun/newsimg27-work/entry.png"
    out_src = "/home/hatch/workspace/makefun/newsimg27-push-src/entry.png"
    img.save(out_work, "PNG")
    img.save(out_src, "PNG")
    for p in (out_work, out_src):
        n = os.path.getsize(p)
        print(f"{p}: {n} bytes ({n / 1048576:.2f} MiB), {'OK' if n <= 1048576 else 'OVER 1 MiB!'}")
    print(f"size: {img.size}")


if __name__ == "__main__":
    main()
