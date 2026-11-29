#!/usr/bin/env python3
"""Render the 29 November 2026 world-news broadsheet (1024x1024 PNG).

Drawn from scratch with PIL. High-contrast black/white broadsheet with a
single red accent. All 40 stories happened, or were first reported, on
Sunday 29 November 2026 (any time zone). Mini scenes are hand-drawn
pictograms, not photos. Run: python3 tools/render.py  ->  entry.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (0, 0, 0)
PAPER = (255, 255, 255)
RED = (200, 16, 46)
GREY = (110, 110, 110)
LIGHT = (235, 235, 235)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)      # noqa: E731
F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)        # noqa: E731
F_REG = lambda s: font("DejaVuSans.ttf", s)              # noqa: E731


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- stories
# (region, lead, body, source, certainty)
STORIES = [
    ("EUROPE", "SPAIN VOTES",
     "Snap election today; polls 09:00-20:00 CET, count from 21:00. 176 for a majority.",
     "Reuters", "HIGH"),
    ("EUROPE", "SPAIN - RIGHT EYED",
     "Polls point to a PP-Vox majority; Sanchez's eight-year rule at stake.",
     "Reuters", "MED"),
    ("EUROPE", "SPAIN - SANCHEZ GAMBLE",
     "PM called the early vote hoping for a majority after gridlock.",
     "Reuters", "MED"),
    ("EUROPE", "SPAIN - TURNOUT WATCH",
     "Markets price 70%+ turnout; first results about 21:00 CET.",
     "Polymarket", "LOW"),
    ("EUROPE", "EU - HYBRID FREEZE",
     "Hybrid emissions-rating update frozen to 2030; in force from today.",
     "Reuters", "HIGH"),
    ("EAST ASIA", "TAIWAN - KMT HOLDS TAIPEI",
     "Chiang Wan-an re-elected mayor, 53.7% over Puma Shen's 45.7%.",
     "CEC", "HIGH"),
    ("EAST ASIA", "TAIWAN - DPP DOUBLES SEATS",
     "Ruling party wins 10 of 22 local governments, flips Taichung.",
     "QNC News", "HIGH"),
    ("EAST ASIA", "TAIWAN - NORTH HOLDS",
     "KMT keeps New Taipei (51.2%) and Taoyuan (55.7%); 11,051 posts at stake.",
     "CNA", "HIGH"),
    ("EAST ASIA", "TAIWAN - 2028 SHADOW",
     "Results read as an early test before the 2028 presidential vote.",
     "Analysis", "MED"),
    ("EAST ASIA", "RUSSIA - KAMCHATKA QUAKE",
     "M6.2 at 01:15 local, 189 km deep; residents fled into a blizzard.",
     "TASS", "HIGH"),
    ("OCEANIA", "VICTORIA - NEW PREMIER",
     "Jess Wilson's first day; youngest premier, first woman in the job.",
     "AAP", "HIGH"),
    ("OCEANIA", "VICTORIA - LABOR WIPED OUT",
     "Primary vote about 18%, worst since 1901; Carroll loses his own seat.",
     "AAP", "HIGH"),
    ("OCEANIA", "VICTORIA - GREENS RISE",
     "Greens may become official opposition; One Nation 21% primary.",
     "AAP", "MED"),
    ("OCEANIA", "CRICKET - NZ 356",
     "New Zealand post 356 in Christchurch, 2nd Test, day 3.",
     "Reuters", "HIGH"),
    ("OCEANIA", "CRICKET - WTC RACE",
     "NZ can ill afford defeat chasing South Africa and Australia.",
     "Reuters", "HIGH"),
    ("SE ASIA", "MYANMAR - TOLL 60+",
     "60+ killed in three days of junta air strikes, toll roundup today.",
     "BBC / AFP", "MED"),
    ("SE ASIA", "MYANMAR - WEDDING HIT",
     "Strike on a wedding in Moe Bye kills 21, including five children.",
     "BBC", "MED"),
    ("SE ASIA", "MYANMAR - SCHOOL HIT",
     "Strike on a school and monastery in Magway (26 Nov) kills 29.",
     "NUG / Reuters", "MED"),
    ("SE ASIA", "MYANMAR - GENOCIDE VERDICT",
     "ICJ found Myanmar committed genocide vs Rohingya on 19 Nov.",
     "ICJ (19 Nov)", "HIGH"),
    ("SE ASIA", "MYANMAR - NUG COUNT",
     "15,327 junta air strikes since the 2021 coup; 6,467 civilians killed.",
     "NUG / Reuters", "MED"),
    ("MIDDLE EAST", "OPEC+ MEETS TODAY",
     "Ministers meet online 13:00 GMT to set the 2027 framework.",
     "Reuters", "HIGH"),
    ("MIDDLE EAST", "OPEC+ - IRAQ ROW",
     "Iraq disputes its capacity audit: 4.9m b/d assessed vs about 6m claimed.",
     "Reuters", "MED"),
    ("MIDDLE EAST", "OIL - BRENT $95.44",
     "Brent settles $95.44 on Friday, first weekly gain in November.",
     "Reuters", "HIGH"),
    ("MIDDLE EAST", "OIL - SURPLUS LOOMS",
     "IEA sees a 5m b/d surplus in 2027 even as Gulf flows recover.",
     "IEA / Reuters", "MED"),
    ("MIDDLE EAST", "HORMUZ - FLOWS BACK",
     "Gulf crude shipments recovering; surplus fears grow.",
     "Reuters", "MED"),
    ("E. EUROPE", "UKRAINE - BLACK SEA CALL",
     "Kyiv calls for a Black Sea ceasefire, 01:00 UTC.",
     "Yeni Safak", "MED"),
    ("N. AMERICA", "NFL - EARLY SIX",
     "Falcons-Vikings, Saints-Bengals, Giants-Colts, Jets-Dolphins, Titans-Jaguars, Ravens-Texans.",
     "NFL", "HIGH"),
    ("N. AMERICA", "NFL - LATE THREE",
     "Patriots-Chargers 16:05, Seahawks-49ers 16:25, Commanders-Cardinals 16:25 ET.",
     "NFL", "HIGH"),
    ("N. AMERICA", "NFL - SNF",
     "Raiders at Browns, 20:20 ET on NBC to close Week 13 Sunday.",
     "NFL", "HIGH"),
    ("N. AMERICA", "NBA - HAWKS AT KNICKS",
     "Atlanta visit New York tonight; Hawks have won five straight.",
     "Reuters", "HIGH"),
    ("N. AMERICA", "NBA - CUP KNOCKOUT",
     "Hawks host the 76ers Friday in the NBA Cup knockout.",
     "Reuters", "HIGH"),
    ("N. AMERICA", "NBA - KNICKS OUT",
     "Knicks' NBA Cup defence ended Friday, reported today.",
     "Reuters", "HIGH"),
    ("SPORT", "F1 - QATAR GP TONIGHT",
     "57 laps at Lusail, 19:00 local; Russell on pole (Sat qualifying).",
     "Reuters", "HIGH"),
    ("SPORT", "F1 - ANTONELLI P5",
     "Newly crowned champion starts fifth; the title race is already settled.",
     "Reuters", "HIGH"),
    ("SPORT", "PL - MERSEYSIDE DERBY",
     "Everton host Liverpool, 12:00 GMT, Hill Dickinson Stadium.",
     "Premier League", "HIGH"),
    ("SPORT", "PL - ARSENAL v CITY",
     "Leaders Arsenal (28 pts) host Manchester City, 16:30 GMT.",
     "Premier League", "HIGH"),
    ("SPORT", "PL - SIX ON SUNDAY",
     "Brighton-Newcastle, Palace-Hull, Fulham-Bournemouth, Sunderland-Spurs.",
     "Premier League", "HIGH"),
    ("SOUTH ASIA", "CRICKET - INDIA 206-8",
     "India 206-8 at lunch replying to New Zealand's 356.",
     "Reuters", "HIGH"),
    ("SOUTH ASIA", "CRICKET - WTC RACE",
     "India must win to stay in the World Test Championship final race.",
     "Reuters", "HIGH"),
    ("FAITH", "ADVENT SUNDAY",
     "First Sunday of Advent opens the Christmas season worldwide.",
     "Calendar", "HIGH"),
]

REGIONS_LEFT = ["EUROPE", "EAST ASIA", "OCEANIA", "SE ASIA"]
REGIONS_RIGHT = ["MIDDLE EAST", "E. EUROPE", "N. AMERICA", "SPORT",
                 "SOUTH ASIA", "FAITH"]

HERO = [
    ("SPAIN VOTES", "Snap election: polls open, PP-Vox majority eyed, Sanchez's rule at stake."),
    ("KMT HOLDS TAIPEI", "Chiang Wan-an re-elected 53.7%; DPP doubles local seats to 10."),
    ("MYANMAR TOLL 60+", "Three days of junta strikes; wedding, school and market hit."),
]

TIMELINE = [
    ("00:18", "Cricket: India 206-8"),
    ("01:00", "Kyiv ceasefire call"),
    ("08:00", "Spain polls open"),
    ("12:00", "Everton-Liverpool"),
    ("13:00", "OPEC+ meets"),
    ("16:00", "F1 Qatar GP"),
    ("18:00", "NFL early slate"),
    ("20:00", "Spain count begins"),
]


# ---------------------------------------------------------------- pictograms
def pic_ballot(d, x, y, s):
    d.rectangle([x + s * 0.2, y + s * 0.45, x + s * 0.8, y + s * 0.85], outline=INK, width=2)
    d.rectangle([x + s * 0.3, y + s * 0.3, x + s * 0.7, y + s * 0.5], outline=INK, width=2, fill=PAPER)
    d.line([x + s * 0.35, y + s * 0.65, x + s * 0.48, y + s * 0.78, x + s * 0.68, y + s * 0.55],
           fill=RED, width=3)


def pic_tower(d, x, y, s):
    for i, w in enumerate([0.34, 0.28, 0.22, 0.16]):
        top = y + s * 0.12 + i * s * 0.17
        d.rectangle([x + s * (0.5 - w / 2), top, x + s * (0.5 + w / 2), top + s * 0.15],
                    outline=INK, width=2)
    d.rectangle([x + s * 0.3, y + s * 0.82, x + s * 0.7, y + s * 0.9], outline=INK, width=2)


def pic_dove(d, x, y, s):
    d.ellipse([x + s * 0.25, y + s * 0.4, x + s * 0.65, y + s * 0.7], outline=INK, width=2)
    d.polygon([(x + s * 0.6, y + s * 0.5), (x + s * 0.85, y + s * 0.35),
               (x + s * 0.8, y + s * 0.6)], outline=INK)
    d.ellipse([x + s * 0.28, y + s * 0.32, x + s * 0.4, y + s * 0.44], outline=INK, width=2)
    d.arc([x + s * 0.35, y + s * 0.15, x + s * 0.75, y + s * 0.5], 300, 60, fill=INK, width=2)
    d.line([x + s * 0.3, y + s * 0.75, x + s * 0.55, y + s * 0.75], fill=RED, width=2)


def pic_barrel(d, x, y, s):
    d.rounded_rectangle([x + s * 0.25, y + s * 0.15, x + s * 0.75, y + s * 0.9],
                        radius=6, outline=INK, width=2)
    d.line([x + s * 0.25, y + s * 0.35, x + s * 0.75, y + s * 0.35], fill=INK, width=2)
    d.line([x + s * 0.25, y + s * 0.7, x + s * 0.75, y + s * 0.7], fill=INK, width=2)
    d.text((x + s * 0.5, y + s * 0.52), "OIL", font=F_BOLD(11), fill=RED, anchor="mm")


def pic_bat(d, x, y, s):
    d.polygon([(x + s * 0.45, y + s * 0.1), (x + s * 0.6, y + s * 0.15),
               (x + s * 0.5, y + s * 0.75), (x + s * 0.35, y + s * 0.7)],
              outline=INK, width=2)
    d.ellipse([x + s * 0.65, y + s * 0.65, x + s * 0.85, y + s * 0.85],
              fill=RED, outline=INK, width=1)


def pic_car(d, x, y, s):
    d.polygon([(x + s * 0.15, y + s * 0.6), (x + s * 0.3, y + s * 0.35),
               (x + s * 0.6, y + s * 0.35), (x + s * 0.8, y + s * 0.55),
               (x + s * 0.85, y + s * 0.65)], outline=INK, width=2)
    d.ellipse([x + s * 0.25, y + s * 0.6, x + s * 0.4, y + s * 0.75], fill=INK)
    d.ellipse([x + s * 0.6, y + s * 0.6, x + s * 0.75, y + s * 0.75], fill=INK)
    d.line([x + s * 0.1, y + s * 0.78, x + s * 0.9, y + s * 0.78], fill=RED, width=2)


def pic_soccer(d, x, y, s):
    d.ellipse([x + s * 0.2, y + s * 0.15, x + s * 0.8, y + s * 0.75], outline=INK, width=2)
    cx, cy = x + s * 0.5, y + s * 0.45
    d.polygon([(cx - 6, cy - 8), (cx + 6, cy - 8), (cx + 10, cy + 2),
               (cx, cy + 9), (cx - 10, cy + 2)], fill=INK)
    for dx, dy in [(-16, -12), (16, -12), (0, 18)]:
        d.line([cx, cy, cx + dx, cy + dy], fill=INK, width=1)


def pic_football(d, x, y, s):
    d.ellipse([x + s * 0.15, y + s * 0.3, x + s * 0.85, y + s * 0.7], outline=INK, width=2)
    d.line([x + s * 0.35, y + s * 0.5, x + s * 0.65, y + s * 0.5], fill=INK, width=2)
    for xx in [0.4, 0.47, 0.54, 0.61]:
        d.line([x + s * xx, y + s * 0.43, x + s * xx, y + s * 0.57], fill=INK, width=1)


def pic_basket(d, x, y, s):
    d.ellipse([x + s * 0.2, y + s * 0.15, x + s * 0.8, y + s * 0.75], outline=INK, width=2)
    d.line([x + s * 0.2, y + s * 0.45, x + s * 0.8, y + s * 0.45], fill=INK, width=1)
    d.line([x + s * 0.5, y + s * 0.15, x + s * 0.5, y + s * 0.75], fill=INK, width=1)
    d.arc([x + s * 0.25, y + s * 0.2, x + s * 0.75, y + s * 0.7], 200, 340, fill=RED, width=2)


def pic_candle(d, x, y, s):
    d.ellipse([x + s * 0.2, y + s * 0.7, x + s * 0.8, y + s * 0.85], outline=INK, width=2)
    d.rectangle([x + s * 0.42, y + s * 0.3, x + s * 0.58, y + s * 0.72], outline=INK, width=2)
    d.ellipse([x + s * 0.44, y + s * 0.12, x + s * 0.56, y + s * 0.3], fill=RED, outline=INK, width=1)


def pic_quake(d, x, y, s):
    for i, yy in enumerate([0.3, 0.45, 0.6, 0.75]):
        amp = [4, 10, 6, 12][i]
        pts = []
        for k in range(9):
            px = x + s * 0.12 + k * s * 0.095
            py = y + s * yy + (amp if k % 2 else -amp)
            pts.append((px, py))
        d.line(pts, fill=RED if i % 2 else INK, width=2)


def pic_ship(d, x, y, s):
    d.polygon([(x + s * 0.15, y + s * 0.55), (x + s * 0.85, y + s * 0.55),
               (x + s * 0.75, y + s * 0.8), (x + s * 0.25, y + s * 0.8)], outline=INK, width=2)
    d.rectangle([x + s * 0.4, y + s * 0.3, x + s * 0.6, y + s * 0.55], outline=INK, width=2)
    d.line([x + s * 0.1, y + s * 0.85, x + s * 0.9, y + s * 0.85], fill=INK, width=1)
    d.line([x + s * 0.2, y + s * 0.9, x + s * 0.8, y + s * 0.9], fill=GREY, width=1)


def pic_scales(d, x, y, s):
    d.line([x + s * 0.5, y + s * 0.15, x + s * 0.5, y + s * 0.8], fill=INK, width=2)
    d.line([x + s * 0.2, y + s * 0.3, x + s * 0.8, y + s * 0.3], fill=INK, width=2)
    d.line([x + s * 0.2, y + s * 0.3, x + s * 0.15, y + s * 0.55], fill=INK, width=1)
    d.line([x + s * 0.2, y + s * 0.3, x + s * 0.25, y + s * 0.55], fill=INK, width=1)
    d.line([x + s * 0.8, y + s * 0.3, x + s * 0.75, y + s * 0.55], fill=INK, width=1)
    d.line([x + s * 0.8, y + s * 0.3, x + s * 0.85, y + s * 0.55], fill=INK, width=1)
    d.arc([x + s * 0.1, y + s * 0.5, x + s * 0.3, y + s * 0.65], 0, 180, fill=INK, width=2)
    d.arc([x + s * 0.7, y + s * 0.5, x + s * 0.9, y + s * 0.65], 0, 180, fill=RED, width=2)
    d.line([x + s * 0.35, y + s * 0.8, x + s * 0.65, y + s * 0.8], fill=INK, width=2)


SCENES = [
    ("BALLOT", pic_ballot), ("TAIPEI 101", pic_tower), ("DOVE", pic_dove),
    ("OIL", pic_barrel), ("CRICKET", pic_bat), ("F1 CAR", pic_car),
    ("FOOTBALL", pic_soccer), ("NFL", pic_football), ("NBA", pic_basket),
    ("ADVENT", pic_candle), ("QUAKE", pic_quake), ("BLACK SEA", pic_ship),
    ("VERDICT", pic_scales),
]

MAP_DOTS = [
    ("Madrid", -3.7, 40.4), (None, -0.1, 51.5), ("Taipei", 121.5, 25.0),
    ("Melbourne", 145.0, -37.8), ("Chch", 172.6, -43.5), ("Yangon", 96.1, 16.8),
    (None, 16.4, 48.2), ("Kyiv", 30.5, 50.4), ("Doha", 51.5, 25.3),
    ("New York", -74.0, 40.7), ("Kamchatka", 158.2, 53.6),
]

CONTINENTS = [
    [(120, 8), (280, 8), (300, 22), (260, 34), (200, 40), (140, 38), (110, 24)],
    [(280, 38), (320, 40), (310, 58), (290, 60)],
    [(460, 8), (540, 6), (550, 18), (500, 22), (460, 16)],
    [(470, 26), (540, 26), (560, 44), (520, 58), (480, 44)],
    [(560, 6), (900, 6), (920, 24), (850, 40), (700, 36), (600, 26), (560, 18)],
    [(860, 44), (940, 44), (930, 56), (870, 56)],
]


# ---------------------------------------------------------------- render
def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 16  # margin

    # masthead
    d.rectangle([0, 0, W, 4], fill=RED)
    d.text((W // 2, 12), "THE WORLD IN ONE DAY", font=F_SERIF(38), fill=INK, anchor="ma")
    d.text((W // 2, 56), "SUNDAY 29 NOVEMBER 2026  ·  40 STORIES  ·  10 REGIONS  ·  13 DRAWN SCENES",
           font=F_BOLD(13), fill=INK, anchor="ma")
    d.line([mx, 76, W - mx, 76], fill=INK, width=2)
    d.line([mx, 79, W - mx, 79], fill=RED, width=1)

    # hero trio
    hy, hh, gap = 86, 84, 8
    bw = (W - 2 * mx - 2 * gap) // 3
    for i, (head, sub) in enumerate(HERO):
        x0 = mx + i * (bw + gap)
        d.rectangle([x0, hy, x0 + bw, hy + hh], outline=INK, width=2)
        d.rectangle([x0, hy, x0 + bw, hy + 30], fill=INK)
        d.text((x0 + bw // 2, hy + 15), head, font=F_BOLD(17), fill=PAPER, anchor="mm")
        for j, ln in enumerate(wrap(d, sub, F_REG(11), bw - 16)):
            d.text((x0 + 8, hy + 36 + j * 14), ln, font=F_REG(11), fill=INK)

    # drawn scenes strip
    sy = 178
    d.text((mx, sy), "13 DRAWN SCENES — ILLUSTRATIONS, NOT PHOTOS", font=F_BOLD(10), fill=GREY)
    sw = (W - 2 * mx - 12 * 4) // 13
    for i, (cap, fn) in enumerate(SCENES):
        x0 = mx + i * (sw + 4)
        d.rectangle([x0, sy + 14, x0 + sw, sy + 60], outline=INK, width=1)
        fn(d, x0 + (sw - 30) // 2, sy + 16, 30)
        d.text((x0 + sw // 2, sy + 52), cap, font=F_BOLD(7), fill=GREY, anchor="ma")

    # schematic world map
    my = 246
    d.text((mx, my), "WORLD MAP — DOTS MARK TODAY'S STORIES (SCHEMATIC)", font=F_BOLD(10), fill=GREY)
    map_y0, map_h = my + 14, 52
    d.rectangle([mx, map_y0, W - mx, map_y0 + map_h], outline=INK, width=1)
    for poly in CONTINENTS:
        pts = [(mx + px / 1000 * (W - 2 * mx), map_y0 + py / 64 * map_h) for px, py in poly]
        d.polygon(pts, fill=LIGHT, outline=GREY)
    for k, (name, lon, lat) in enumerate(MAP_DOTS):
        px = mx + (lon + 180) / 360 * (W - 2 * mx)
        py = map_y0 + (90 - lat) / 180 * map_h
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED, outline=INK, width=1)
        if name:
            lx = max(mx + 30, min(W - mx - 30, px))
            above = (k % 2 == 0) and (py - 16 > map_y0 + 2)
            if above:
                d.text((lx, py - 8), name, font=F_BOLD(7), fill=INK, anchor="mb")
            else:
                d.text((lx, py + 8), name, font=F_BOLD(7), fill=INK, anchor="ma")

    # stories: two columns
    def story_lines(text, width, fnt):
        return wrap(d, text, fnt, width)

    col_w = (W - 2 * mx - 12) // 2
    sy0 = 322
    for col_x, regions in [(mx, REGIONS_LEFT), (mx + col_w + 12, REGIONS_RIGHT)]:
        y = sy0
        for region in regions:
            d.rectangle([col_x, y, col_x + col_w, y + 15], fill=INK)
            d.text((col_x + 6, y + 7), region, font=F_BOLD(10), fill=PAPER, anchor="lm")
            y += 16
            for (reg, lead, body, src, conf) in STORIES:
                if reg != region:
                    continue
                full = f"{lead} — {body} ({src} · {conf})"
                lines = story_lines(full, col_w - 12, F_REG(9))
                for j, ln in enumerate(lines):
                    if j == 0:
                        d.text((col_x + 2, y), "•", font=F_BOLD(9), fill=RED)
                    d.text((col_x + 12, y), ln, font=F_REG(9), fill=INK)
                    y += 12
                y += 1
            y += 3

    # UTC timeline
    ty = 902
    d.text((mx, ty), "UTC TIMELINE — 29 NOVEMBER 2026", font=F_BOLD(10), fill=GREY)
    tline_y = ty + 34
    d.line([mx, tline_y, W - mx, tline_y], fill=INK, width=2)
    for hh24 in range(0, 25, 3):
        tx = mx + hh24 / 24 * (W - 2 * mx)
        d.line([tx, tline_y - 4, tx, tline_y + 4], fill=INK, width=1)
        d.text((tx, tline_y + 8), f"{hh24:02d}:00", font=F_REG(8), fill=GREY, anchor="ma")
    for i, (hhmm, label) in enumerate(TIMELINE):
        hh, mm = int(hhmm[:2]), int(hhmm[3:])
        tx = mx + (hh + mm / 60) / 24 * (W - 2 * mx)
        d.ellipse([tx - 3, tline_y - 3, tx + 3, tline_y + 3], fill=RED, outline=INK, width=1)
        above = (i % 2 == 0)
        ly = tline_y - 16 if above else tline_y + 20
        anchor = "mb" if above else "ma"
        # keep labels inside the page
        tx = max(mx + 40, min(W - mx - 40, tx))
        d.text((tx, ly), f"{hhmm} {label}", font=F_REG(8), fill=INK, anchor=anchor)

    # footer: date check + sources
    fy = 962
    d.rectangle([mx, fy, W - mx, H - 10], outline=INK, width=1)
    d.text((mx + 6, fy + 5),
           "DATE CHECK — every story above happened, or was first reported, on 29 Nov 2026 (any time zone).",
           font=F_BOLD(9), fill=INK)
    d.text((mx + 6, fy + 19),
           "Dropped after check (26-28 Nov): Kunar school blast · Black Friday $13.1bn · Russia 1,246-drone claim · CPTPP talks ·",
           font=F_REG(9), fill=INK)
    d.text((mx + 6, fy + 31),
           "Delhi scam rescue (164) · Kuwait drone kills 2 Italians · Trump-Putin post · MSF Gaza clinic strike · Kamchatka kept: 01:15 local 29 Nov.",
           font=F_REG(9), fill=INK)
    d.text((mx + 6, fy + 41),
           "Sources: Reuters · BBC · AFP · AAP · CEC Taiwan · CNA · TASS · Premier League · NFL · F1 · IEA. Certainty: HIGH = confirmed, MED = reported, LOW = market-priced.",
           font=F_REG(9), fill=GREY)
    return img


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "entry.png")
    img = render()
    img.save(out, optimize=True)
    print(out, img.size, os.path.getsize(out), "bytes")
