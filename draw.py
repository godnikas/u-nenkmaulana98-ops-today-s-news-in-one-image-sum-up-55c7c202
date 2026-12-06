#!/usr/bin/env python3
"""Render THE WORLD TODAY — Monday 7 December 2026, a single-page
newspaper-style image (1024x1024 PNG) summing up the world news
carrying into Monday 7 December 2026.

Stories were researched on the night of 6 Dec 2026 (WIB) from live
news sources; every story on the page names its source and date.
Run: python3 draw.py  ->  entry.png
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 243, 230)
INK = (24, 22, 18)
RED = (158, 28, 28)
BLUE = (28, 58, 110)
GREY = (96, 90, 78)
RULE = (180, 172, 150)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning list of lines fitting `width` px."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, lines, fnt, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.28)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- outer frame ----
d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)
d.rectangle([18, 18, W - 19, H - 19], outline=RULE, width=1)

M = 34  # margin

# ---- masthead ----
f_mast = font(SERIF, 66)
title = "THE WORLD TODAY"
tw = d.textlength(title, font=f_mast)
d.text(((W - tw) / 2, 30), title, font=f_mast, fill=INK)
d.line([M, 116, W - M, 116], fill=INK, width=3)
d.line([M, 121, W - M, 121], fill=INK, width=1)
f_date = font(SANS_B, 20)
dateline = "MONDAY 7 DECEMBER 2026  •  ONE PAGE, THE WHOLE WORLD"
tw = d.textlength(dateline, font=f_date)
d.text(((W - tw) / 2, 130), dateline, font=f_date, fill=RED)
f_sub = font(SANS, 14)
sub = "Stories as reported 5–6 Dec 2026, carrying into Monday 7 Dec (UTC) — every story sourced and dated below"
tw = d.textlength(sub, font=f_sub)
d.text(((W - tw) / 2, 158), sub, font=f_sub, fill=GREY)

# ================= LEAD STORY =================
lead_y0, lead_y1 = 188, 436
d.rectangle([M, lead_y0, W - M, lead_y1], outline=INK, width=2)
# illustration panel (right)
px0, py0, px1, py1 = 668, lead_y0 + 10, W - M - 10, lead_y1 - 34
# dawn sky over Fort Hood: gradient bands + lone star + flag stripes
sky = [(214, 178, 120), (196, 140, 96), (150, 104, 84), (110, 84, 78)]
band_h = (py1 - py0) // 4
for i, col in enumerate(sky):
    d.rectangle([px0, py0 + i * band_h, px1, py0 + (i + 1) * band_h], fill=col)
d.rectangle([px0, py1 - 46, px1, py1], fill=(58, 74, 52))  # ground
# Texas flag: blue canton + star, white/red stripes
fx0, fy0, fx1, fy1 = px0 + 18, py0 + 16, px1 - 18, py0 + 108
d.rectangle([fx0, fy0, fx1, fy1], fill=(246, 244, 238))
d.rectangle([fx0, fy0 + (fy1 - fy0) // 2, fx1, fy1], fill=(178, 52, 44))
d.rectangle([fx0, fy0, fx0 + (fx1 - fx0) // 3, fy1], fill=(28, 58, 110))
cx, cy, r = fx0 + (fx1 - fx0) // 6, fy0 + (fy1 - fy0) // 2, 13
star = []
import math
for i in range(10):
    ang = -math.pi / 2 + i * math.pi / 5
    rr = r if i % 2 == 0 else r * 0.42
    star.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
d.polygon(star, fill=(246, 244, 238))
# sun
d.ellipse([px1 - 74, py0 + 118, px1 - 34, py0 + 158], fill=(240, 200, 90))
f_cap = font(SANS, 12)
cap = "Fort Hood, Texas — 5 Dec 2026 (illustration)"
tw = d.textlength(cap, font=f_cap)
d.text(((px0 + px1 - tw) / 2, lead_y1 - 28), cap, font=f_cap, fill=GREY)

# lead text (left)
lx = M + 14
f_kick = font(SANS_B, 15)
d.text((lx, lead_y0 + 12), "UNITED STATES  •  LEAD STORY", font=f_kick, fill=RED)
f_head = font(SERIF, 30)
y = lead_y0 + 38
y = draw_text_block(d, lx, y,
                    wrap(d, "FORT HOOD KILLER EXECUTED BY FIRING SQUAD", f_head, 600),
                    f_head, leading=37)
f_body = font(SANS, 16)
body = ("Nidal Hasan, 56, was put to death by a 14-soldier firing squad at "
        "Fort Hood, Texas, on Saturday — the first US military execution in "
        "65 years.")
y = draw_text_block(d, lx, y + 8,
                    wrap(d, body, f_body, 600), f_body, leading=21)
body2 = ("Fifty-five survivors and victims' families watched; the Supreme "
         "Court rejected his final appeals minutes before the 1:17 p.m. sentence.")
y = draw_text_block(d, lx, y + 6,
                    wrap(d, body2, f_body, 600), f_body, leading=21)
f_src = font(SANS, 13)
d.text((lx, lead_y1 - 30), "Source: CNN / USA TODAY — 5 Dec 2026", font=f_src, fill=GREY)

# ================= GRID: 2 cols x 3 rows =================
grid_y0 = 448
card_w = (W - 2 * M - 16) // 2
card_h = 160
gap = 12

stories = [
    dict(kick="UKRAINE  •  WAR IN EUROPE",
         head="KYIV HIT FOR A THIRD DAY AS EU CUTS RUSSIAN GAS",
         body=("Russian strikes killed at least 10 in Kyiv and hit power "
               "substations in Kyiv and Dnipro. The EU agreed to end Russian "
               "LNG purchases by 1 Jan and disbursed €1.79bn in military aid."),
         src="Source: Reuters / AP — 6 Dec 2026", icon="skyline"),
    dict(kick="THE GULF  •  ENERGY",
         head="HORMUZ TANKER CLAIMS RATTLE OIL SHIPPING",
         body=("Iran claimed three tankers hit naval mines near the Strait of "
               "Hormuz; the claims are unverified. Brent crude neared $95 a "
               "barrel as shipping risks mounted."),
         src="Source: Reuters / NRB — 5 Dec 2026", icon="tanker"),
    dict(kick="GAZA  •  AID CRISIS",
         head="WINTER STORMS DROWN GAZA'S TENT CAMPS",
         body=("A five-year-old boy drowned in floodwater as winter storms "
               "battered Gaza's camps. The UN says Israeli restrictions still "
               "hamper relief supplies and equipment."),
         src="Source: UN / Reuters — 6 Dec 2026", icon="storm"),
    dict(kick="ECONOMY  •  UNITED STATES",
         head="US SHEDS 6,000 JOBS; FED SET TO HIKE",
         body=("US payrolls fell 6,000 in November, the second monthly loss in "
               "five; joblessness eased to 4.0%. Markets price a quarter-point "
               "Fed hike at the 8–9 Dec meeting."),
         src="Source: BLS / Reuters — 5 Dec 2026", icon="chart"),
    dict(kick="DIPLOMACY  •  TODAY",
         head="GERMAN FM HEADS TO CHINA TODAY",
         body=("Johann Wadephul visits Beijing on 7 Dec at Wang Yi's "
               "invitation — the week's first big diplomatic test amid "
               "widening tensions over trade and security."),
         src="Source: Reuters — 6 Dec 2026", icon="globe"),
    dict(kick="MARKETS  •  WALL STREET",
         head="WALL STREET RALLIES AS CHIPS LEAD",
         body=("US stocks closed sharply higher, chips and tech leading and "
               "the Nasdaq surging, while bitcoin lagged. Europe's FTSE, CAC "
               "and DAX all advanced."),
         src="Source: CNBC / Reuters — 5 Dec 2026", icon="rise"),
]


def icon_skyline(x, y, s):
    d.rectangle([x, y + s, x + s, y + s], fill=BLUE)  # placeholder base
    d.rectangle([x, y + 14, x + 12, y + s], fill=(70, 90, 130))
    d.rectangle([x + 16, y + 4, x + 30, y + s], fill=(52, 70, 108))
    d.rectangle([x + 34, y + 20, x + 48, y + s], fill=(70, 90, 130))
    d.polygon([(x + 52, y + 22), (x + 58, y + 10), (x + 64, y + 22)], fill=(200, 90, 40))
    d.polygon([(x + 54, y + 18), (x + 62, y + 18), (x + 58, y + 26)], fill=(240, 170, 60))


def icon_tanker(x, y, s):
    d.rectangle([x, y + 26, x + s, y + 40], fill=(140, 40, 36))  # hull
    d.rectangle([x + 6, y + 12, x + 34, y + 26], fill=(60, 60, 66))
    d.rectangle([x + 40, y + 18, x + 48, y + 26], fill=(200, 200, 200))
    for wx in (x + 2, x + 18, x + 34, x + 50):
        d.arc([wx, y + 42, wx + 12, y + 52], 0, 180, fill=BLUE, width=2)


def icon_storm(x, y, s):
    d.ellipse([x + 4, y + 6, x + 30, y + 24], fill=(90, 100, 116))
    d.ellipse([x + 22, y + 2, x + 50, y + 22], fill=(110, 120, 136))
    d.ellipse([x + 14, y + 12, x + 44, y + 28], fill=(70, 80, 96))
    for rx in (x + 10, x + 26, x + 42):
        d.line([rx, y + 32, rx - 4, y + 44], fill=BLUE, width=3)
    d.polygon([(x + 52, y + 30), (x + 58, y + 40), (x + 54, y + 40), (x + 60, y + 50)],
              fill=(240, 190, 60))


def icon_chart(x, y, s):
    d.line([x + 4, y + s - 6, x + s - 4, y + s - 6], fill=INK, width=2)
    bars = [(8, 18), (20, 30), (32, 22), (44, 38)]
    for bx, bh in bars:
        d.rectangle([x + bx, y + s - 6 - bh, x + bx + 8, y + s - 6], fill=RED)
    d.line([x + 4, y + 16, x + s - 6, y + 6], fill=BLUE, width=3)


def icon_globe(x, y, s):
    d.ellipse([x + 6, y + 4, x + s - 6, y + s - 4], outline=BLUE, width=3)
    d.ellipse([x + 6, y + 4, x + s - 6, y + s - 4], fill=(190, 214, 235))
    d.arc([x + 14, y + 4, x + s - 14, y + s - 4], 90, 270, fill=BLUE, width=2)
    d.line([x + 6, y + s // 2, x + s - 6, y + s // 2], fill=BLUE, width=2)
    d.arc([x + 6, y + 14, x + s - 6, y + s - 14], 0, 360, fill=BLUE, width=2)


def icon_rise(x, y, s):
    d.line([x + 4, y + s - 6, x + s - 4, y + s - 6], fill=INK, width=2)
    d.line([x + 6, y + 40, x + 22, y + 28, x + 34, y + 32, x + 52, y + 10],
           fill=(34, 120, 60), width=4)
    d.polygon([(x + 52, y + 10), (x + 40, y + 10), (x + 52, y + 22)], fill=(34, 120, 60))


ICONS = {"skyline": icon_skyline, "tanker": icon_tanker, "storm": icon_storm,
         "chart": icon_chart, "globe": icon_globe, "rise": icon_rise}

f_ckick = font(SANS_B, 13)
f_chead = font(SERIF, 20)
f_cbody = font(SANS, 13)
f_csrc = font(SANS, 12)

for i, st in enumerate(stories):
    r, c = divmod(i, 2)
    x0 = M + c * (card_w + gap)
    y0 = grid_y0 + r * (card_h + gap)
    x1, y1 = x0 + card_w, y0 + card_h
    d.rectangle([x0, y0, x1, y1], outline=INK, width=1)
    d.line([x0, y0 + 30, x1, y0 + 30], fill=RULE, width=1)
    d.text((x0 + 10, y0 + 8), st["kick"], font=f_ckick, fill=RED)
    # icon top-right; headline wraps clear of it
    ICONS[st["icon"]](x1 - 66, y0 + 4, 56)
    y = y0 + 38
    y = draw_text_block(d, x0 + 10, y,
                        wrap(d, st["head"], f_chead, card_w - 92),
                        f_chead, leading=24)
    y = draw_text_block(d, x0 + 10, y + 4,
                        wrap(d, st["body"], f_cbody, card_w - 20),
                        f_cbody, leading=17)
    d.text((x0 + 10, y1 - 17), st["src"], font=f_csrc, fill=GREY)

# ---- footer ----
fy = grid_y0 + 3 * card_h + 2 * gap + 8
d.line([M, fy, W - M, fy], fill=INK, width=2)
f_foot = font(SANS, 12)
foot = ("All stories sourced and dated on the page. Background: 2009 Fort Hood attack killed 13; "
        "Hasan convicted 2013; first US firing-squad execution since WWII.")
tw = d.textlength(foot, font=f_foot)
d.text(((W - tw) / 2, fy + 8), foot, font=f_foot, fill=GREY)
f_foot2 = font(SANS_B, 13)
foot2 = "THE WORLD TODAY  •  MONDAY 7 DECEMBER 2026"
tw = d.textlength(foot2, font=f_foot2)
d.text(((W - tw) / 2, fy + 28), foot2, font=f_foot2, fill=INK)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
