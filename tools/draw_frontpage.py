#!/usr/bin/env python3
"""Draw the news-image-20261127 front page: "The Global Times" for Friday
27 November 2026. 40 dated stories across 8 region groups, drawn with
Pillow on the build machine only. Writes entry.png next to this script
(or to $MAKEFUN_OUTPUT_DIR).

Layout (1024x1024): masthead, a lead box, three columns of briefs,
then a visual band (schematic world map with story markers, three drawn
scene vignettes, a date-check box) and a UTC daypart timeline strip.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 247, 240)
INK = (22, 22, 22)
RULE = (120, 110, 95)
ACCENT = (158, 32, 24)
OCEAN = (214, 228, 235)
LAND = (232, 222, 196)
MUTED = (90, 84, 72)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)          # noqa: E731
F_SANS = lambda s: font("DejaVuSans.ttf", s)                 # noqa: E731
F_SANSB = lambda s: font("DejaVuSans-Bold.ttf", s)           # noqa: E731
F_SERIFIT = lambda s: font("DejaVuSerif-Italic.ttf", s)      # noqa: E731

# (group, headline, summary) — every story reported on 27 November 2026.
STORIES = [
    ("MIDDLE EAST", "Two Italians killed in Kuwait strike",
     "A drone hits a Kuwaiti military site; Rome and Kuwait blame Iran, Tehran denies it. Von der Leyen: Gulf security is Europe's security - the first European civilians killed in the Iran war."),
    ("MIDDLE EAST", "Houthis target Riyadh again",
     "Two ballistic missiles intercepted over the capital around midnight; the coalition hits 50 Houthi targets."),
    ("MIDDLE EAST", "Israeli strikes kill 10 in Gaza",
     "Senior Hamas official Khaled Abu Nada is among the dead in Deir al-Balah; Hamas will consult factions on a reply."),
    ("MIDDLE EAST", "Airstrike kills 11 in Taiz",
     "Houthi authorities say the strike hit the Yemeni city, the latest in a week of attacks across the country."),
    ("MIDDLE EAST", "Erdogan approves Mecca defence pact",
     "Turkey completes ratification of the pact with Pakistan and Saudi Arabia; the three meet in Islamabad on Friday."),
    ("MIDDLE EAST", "Judges urge dropping Netanyahu charges",
     "Judges in the prime minister's corruption trial press prosecutors to drop central charges."),
    ("MIDDLE EAST", "Iran rations power under US pressure",
     "Tehran is cutting electricity and bread and petrol subsidies under sanctions, the Washington Post reports."),
    ("EUROPE", "EU summit ends with no budget deal",
     "Leaders fail to agree the 2028-34 budget after 12+ hours; 24 states back a 45bn euro Ukraine loan for 2027."),
    ("EUROPE", "De Cos chosen as next ECB president",
     "Spain's Pablo Hernandez de Cos succeeds Christine Lagarde when she steps down on 7 February."),
    ("EUROPE", "Russia fires 155 drones at Ukraine",
     "83 jet-powered Shaheds in the overnight wave; defences down 110, strikes hit 27 sites, one killed in Zaporizhzhia."),
    ("EUROPE", "Zaporizhzhia loses power again",
     "The IAEA is arranging a ninth local ceasefire to repair the lines feeding Europe's largest nuclear plant."),
    ("EUROPE", "London Tube strike brings chaos",
     "A 24-hour strike halts Underground services as the capital's commuters face a day of disruption."),
    ("EUROPE", "Germany arrests two over synagogue plot",
     "Two Iraqi men are detained over an alleged pro-Iranian plot against synagogues, authorities say."),
    ("EUROPE", "US defers Europe troop review to 2027",
     "The Pentagon postpones its review of the American military presence in Europe, reports say."),
    ("AMERICAS", "Thanksgiving storms cut power to 800,000",
     "Storms on both coasts leave hundreds of thousands dark; Macy's parade postponed for the first time in a century."),
    ("AMERICAS", "Trump says he asked Putin to pull back",
     "Trump says he urged Putin to end aggression in Europe at their Shenzhen meeting; Zelensky objects."),
    ("AMERICAS", "Allies reject US tariff justification",
     "China, Japan and others dismiss Washington's case for new tariffs on 14 economies worth half of world output."),
    ("AMERICAS", "Venezuela to repeal opposition ban",
     "Caracas moves to scrap the law that kept opposition figures off the ballot."),
    ("AMERICAS", "Canada court weighs Quebec symbols ban",
     "The top court hears the challenge to Bill 21, which bars religious symbols in public jobs."),
    ("AMERICAS", "Ammonia leak kills four on Ecuador ship",
     "Four crew die after a suspected ammonia leak aboard an Ecuadorian vessel."),
    ("ASIA", "Bangladesh garment workers clash",
     "Workers reject a 36% minimum-wage rise as too little; street protests turn violent in Savar."),
    ("ASIA", "Bangkok oil blast injures nine",
     "An explosion at an oil facility in the Thai capital injures nine people."),
    ("ASIA", "Myanmar rejects full ICJ compliance",
     "Naypyidaw says it will not fully comply with the International Court of Justice ruling."),
    ("ASIA", "Laos leaves least-developed list",
     "The landlocked nation leaves the UN's least-developed category after years of growth."),
    ("ASIA", "Tokyo inflation backs BOJ rate rise",
     "Rising prices in the Japanese capital support the case for the Bank of Japan to lift rates."),
    ("PACIFIC", "New Zealand left with hung parliament",
     "The final count gives the coalition 65 of 130 seats, one short; the new Opportunity Party, with seven, decides."),
    ("PACIFIC", "Indonesia's panda Rio turns one",
     "The country's first homegrown giant panda celebrates its first birthday."),
    ("PACIFIC", "Australia warns of bushfires",
     "Fire warnings go out across the south-east as heat builds; Canberra sanctions two over Iran-directed arsons."),
    ("AFRICA", "Communal clashes kill 74 in Nigeria",
     "Fighting in Borgu, Niger State, leaves 74 people dead, officials say."),
    ("AFRICA", "UN: hunger to worsen in 16 hotspots",
     "Famine risk looms in Sudan and South Sudan from December to May, the UN warns."),
    ("AFRICA", "Egypt detains driver after tanker fire",
     "Prosecutors hold a 21-year-old driver over the Cairo Ring Road fire that killed 31."),
    ("AFRICA", "Twice-yearly HIV shot reaches Africa",
     "Lenacapavir, an injection given every six months, arrives on the continent."),
    ("MARKETS", "Chinese stocks post biggest gain in years",
     "Shanghai jumps 3.7% as Beijing pledges market support; the rally leads a global rebound."),
    ("MARKETS", "Brent nears $98 on Hormuz fears",
     "Oil rises to about $97.71 a barrel, on track for its first weekly gain in four weeks."),
    ("MARKETS", "Markets mixed: Bovespa +6%, S&P -0.25%",
     "Brazil surges while US stocks slip; the FTSE gains 0.81% and Brent crude rises 1.4%."),
    ("MARKETS", "UN sees zero growth in maritime trade",
     "Global seaborne trade, carrying over 80% of world goods, will not grow in 2026, UNCTAD says."),
    ("MARKETS", "Norse grounds flights; Poundland fails",
     "The airline halts operations and the discount chain fails in a bleak day for British business."),
    ("SCIENCE & TECH", "Trump threatens Iran's Pickaxe Mountain",
     "The president warns of strikes on the site; North Korea's Kim urges wider tactical-weapons deployment."),
    ("SCIENCE & TECH", "Strobe Talbott dies at 80",
     "The diplomat who built the India-US rapprochement after the Pokhran tests has died."),
    ("SCIENCE & TECH", "Teen held over AI bomb query",
     "A Pakistani teenager is arrested on an FBI tip after asking an AI chatbot how to make a bomb."),
]

LEAD = STORIES[0]
GROUPS = []
for _g, _h, _s in STORIES:
    if _g not in GROUPS:
        GROUPS.append(_g)


def wrap(draw, text, font_, width):
    """Greedy word wrap; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font_) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# --- geometry ---------------------------------------------------------------
MARGIN = 22
GUTTER = 14
COL_W = (W - 2 * MARGIN - 2 * GUTTER) // 3        # 318
MAST_H = 70
LEAD_H = 112
BAND_H = 118
TL_H = 48
FOOT_H = 18
HDR_H = 16
BRIEF_GAP = 3


def brief_height(draw, story):
    _, headline, summary = story
    hl = wrap(draw, headline, F_SANSB(12), COL_W - 4)
    sm = wrap(draw, summary, F_SANS(10), COL_W - 4)
    return len(hl) * 13 + len(sm) * 12


def column_plan(draw):
    """Split groups into 3 columns, balancing total height."""
    cols = [[], [], []]
    heights = [0, 0, 0]
    for g in GROUPS:
        items = [s for s in STORIES[1:] if s[0] == g]
        h = HDR_H + 2 + sum(brief_height(draw, s) + BRIEF_GAP for s in items)
        ci = heights.index(min(heights))
        cols[ci].append((g, items))
        heights[ci] += h
    return cols, max(heights)


def _masthead(d):
    d.rectangle([0, 0, W, MAST_H], fill=INK)
    d.text((MARGIN, 8), "THE GLOBAL TIMES", font=F_SERIF(34), fill=PAPER)
    d.text((W - MARGIN - 330, 14), "FRIDAY, 27 NOVEMBER 2026",
           font=F_SANSB(15), fill=(240, 200, 90))
    d.text((W - MARGIN - 330, 36), "40 STORIES  ·  8 REGIONS  ·  ONE DAY",
           font=F_SANS(11), fill=(200, 195, 185))
    d.text((MARGIN, MAST_H - 20), "THE WORLD IN ONE DAY — EVERY STORY REPORTED ON FRIDAY 27 NOVEMBER 2026",
           font=F_SANSB(10), fill=(180, 175, 165))
    d.line([0, MAST_H, W, MAST_H], fill=ACCENT, width=3)


def _lead(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], outline=ACCENT, width=2)
    d.rectangle([x, y, x + 64, y + 20], fill=ACCENT)
    d.text((x + 8, y + 3), "LEAD", font=F_SANSB(11), fill=PAPER)
    d.text((x + 74, y + 3), "KUWAIT  ·  THE IRAN WAR REACHES EUROPE",
           font=F_SANSB(11), fill=ACCENT)
    hl = wrap(d, LEAD[1], F_SERIF(25), w - 24)
    ly = y + 26
    for line in hl:
        d.text((x + 12, ly), line, font=F_SERIF(25), fill=INK)
        ly += 29
    sm = wrap(d, LEAD[2], F_SANS(12), w - 24)
    for line in sm:
        d.text((x + 12, ly), line, font=F_SANS(12), fill=MUTED)
        ly += 15


def _header(d, x, y, region):
    d.rectangle([x, y, x + COL_W, y + HDR_H], fill=INK)
    d.text((x + 6, y + 2), region, font=F_SANSB(11), fill=PAPER)


def _brief(d, x, y, story):
    _, headline, summary = story
    hl = wrap(d, headline, F_SANSB(12), COL_W - 4)
    yy = y
    for line in hl:
        d.text((x, yy), line, font=F_SANSB(12), fill=INK)
        yy += 13
    sm = wrap(d, summary, F_SANS(10), COL_W - 4)
    for line in sm:
        d.text((x, yy), line, font=F_SANS(10), fill=MUTED)
        yy += 12
    return yy


# Rough continent outlines (lon/lat, schematic, not to scale).
CONTINENTS = [
    [(-168, 66), (-158, 58), (-152, 60), (-140, 60), (-130, 54), (-125, 49),
     (-124, 42), (-120, 34), (-114, 29), (-110, 24), (-105, 20), (-97, 16),
     (-94, 17), (-90, 14), (-83, 9), (-79, 9), (-80, 13), (-87, 21),
     (-91, 19), (-97, 26), (-93, 30), (-84, 30), (-81, 26), (-80, 32),
     (-76, 35), (-74, 40), (-70, 42), (-68, 45), (-65, 44), (-60, 47),
     (-55, 47), (-60, 52), (-65, 58), (-75, 62), (-85, 66), (-95, 69),
     (-110, 68), (-125, 70), (-140, 70), (-155, 71), (-165, 68), (-168, 66)],
    [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -50),
     (-70, -54), (-66, -55), (-65, -50), (-62, -45), (-58, -38),
     (-52, -32), (-48, -27), (-41, -23), (-39, -17), (-35, -9),
     (-35, -6), (-40, -3), (-44, -2), (-50, 0), (-53, 4), (-58, 6),
     (-62, 9), (-68, 10), (-72, 11), (-76, 10), (-79, 9)],
    [(-17, 15), (-16, 20), (-11, 27), (-6, 35), (-1, 36), (10, 37),
     (11, 34), (20, 32), (30, 31), (32, 31), (34, 28), (37, 22), (39, 18),
     (43, 12), (48, 11), (51, 12), (48, 4), (42, -2), (40, -10),
     (36, -18), (33, -26), (28, -33), (20, -35), (17, -32), (15, -27),
     (12, -18), (13, -12), (12, -6), (9, -1), (9, 4), (-8, 5), (-13, 8),
     (-17, 12), (-17, 15)],
    [(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-1, 46), (-4, 48),
     (-2, 50), (0, 51), (3, 53), (5, 53), (8, 55), (8, 57), (10, 59),
     (6, 62), (5, 60), (12, 65), (18, 69), (25, 71), (30, 70), (25, 65),
     (21, 60), (18, 56), (21, 55), (24, 58), (28, 59), (30, 60),
     (28, 56), (24, 54), (21, 50), (19, 47), (16, 44), (14, 42),
     (12, 44), (8, 44), (3, 42), (0, 40), (-2, 37), (-6, 36), (-10, 36)],
    [(30, 70), (40, 68), (50, 69), (60, 69), (70, 72), (80, 73),
     (90, 75), (100, 76), (110, 74), (120, 73), (130, 72), (140, 72),
     (150, 70), (160, 66), (170, 66), (178, 65), (178, 62), (170, 60),
     (162, 58), (158, 52), (150, 59), (142, 50), (142, 45), (140, 40),
     (135, 35), (130, 33), (127, 35), (122, 38), (120, 32), (122, 28),
     (118, 25), (110, 20), (108, 12), (105, 9), (103, 8), (100, 8),
     (98, 10), (97, 16), (94, 17), (92, 21), (90, 22), (88, 22),
     (86, 20), (82, 17), (80, 13), (78, 8), (76, 10), (73, 16),
     (70, 20), (66, 25), (62, 25), (58, 26), (56, 27), (54, 26),
     (52, 26), (50, 29), (48, 30), (46, 30), (44, 29), (40, 31),
     (36, 36), (33, 36), (30, 36), (27, 40), (30, 41), (28, 45),
     (30, 46), (28, 50), (30, 55), (30, 60), (30, 70)],
    [(113, -22), (114, -30), (115, -35), (118, -35), (124, -33),
     (129, -32), (132, -32), (135, -35), (137, -35), (140, -38),
     (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
     (146, -19), (142, -15), (142, -11), (137, -12), (135, -12),
     (132, -11), (130, -13), (126, -14), (122, -17), (118, -20),
     (113, -22)],
]
MARKERS = [  # (lon, lat, label)
    (47, 29, "KUWAIT"), (45, 24, "RIYADH"), (34, 31, "GAZA"),
    (28, 50, "KYIV"), (2, 48, "BRUSSELS"), (-0.1, 51.5, "LONDON"),
    (-74, 40.7, "NEW YORK"), (174, -41, "WELLINGTON"),
    (77, 28, "DELHI"), (103, 1.3, "SINGAPORE"), (28, -26, "JOHANNESBURG"),
]


def _project(mx, my, mw, mh, lon, lat):
    px = mx + (lon + 180) / 360.0 * mw
    py = my + (90 - lat) / 180.0 * mh
    return px, py


def _world_map(img, d, x, y, w, h):
    layer = Image.new("RGB", (w, h), OCEAN)
    ld = ImageDraw.Draw(layer)
    for poly in CONTINENTS:
        pts = [_project(0, 0, w, h, lon, lat) for lon, lat in poly]
        ld.polygon(pts, fill=LAND, outline=(150, 140, 115))
    img.paste(layer, (x, y))
    d.rectangle([x, y, x + w, y + h], outline=RULE, width=1)
    d.text((x + 5, y + 3), "WHERE IT HAPPENED", font=F_SANSB(9), fill=INK)
    for lon, lat, label in MARKERS:
        px, py = _project(x, y, w, h, lon, lat)
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=ACCENT,
                  outline=PAPER, width=1)
        if label == "WELLINGTON":
            tw = d.textlength(label, font=F_SANSB(8))
            d.text((px - 5 - tw, py - 5), label, font=F_SANSB(8), fill=INK)
        elif label in ("KUWAIT", "KYIV", "NEW YORK"):
            d.text((px + 5, py - 5), label, font=F_SANSB(8), fill=INK)


def _vignette(d, x, y, w, h, kind, cap):
    d.rectangle([x, y, x + w, y + h], outline=RULE, width=1)
    if kind == "strike":
        d.rectangle([x, y, x + w, y + h], fill=(40, 36, 34))
        d.polygon([(x + 18, y + h - 12), (x + 34, y + 22), (x + 48, y + h - 12)],
                  fill=(120, 110, 100))
        d.polygon([(x + w - 52, y + h - 12), (x + w - 34, y + 30),
                   (x + w - 16, y + h - 12)], fill=(100, 92, 84))
        cx, cy = x + w // 2, y + 34
        for r, col in ((16, (255, 190, 60)), (10, (255, 120, 40)),
                       (5, (255, 240, 180))):
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
        d.text((x + 6, y + h - 16), cap, font=F_SANSB(9), fill=PAPER)
    elif kind == "storm":
        d.rectangle([x, y, x + w, y + h], fill=(52, 62, 78))
        for cx in (x + 22, x + 52, x + 82):
            d.ellipse([cx - 18, y + 14, cx + 18, y + 34], fill=(30, 36, 48))
        d.line([x + 48, y + 34, x + 40, y + 52, x + 50, y + 52, x + 42, y + 68],
               fill=(255, 230, 120), width=3)
        d.line([x + 14, y + h - 10, x + w - 14, y + h - 10], fill=(200, 200, 200),
               width=2)
        d.text((x + 6, y + h - 16), cap, font=F_SANSB(9), fill=PAPER)
    else:  # parliament
        d.rectangle([x, y, x + w, y + h], fill=(226, 220, 205))
        d.rectangle([x + 20, y + 44, x + w - 20, y + h - 14], fill=(180, 168, 140))
        d.polygon([(x + 14, y + 44), (x + w // 2, y + 18), (x + w - 14, y + 44)],
                  fill=(150, 138, 112))
        for i in range(5):
            cx = x + 28 + i * 16
            d.rectangle([cx, y + 52, cx + 8, y + h - 14], fill=(226, 220, 205))
        d.text((x + 6, y + h - 16), cap, font=F_SANSB(9), fill=INK)


def _timeline(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 234, 226))
    d.text((x + 6, y + 4), "THE DAY IN UTC", font=F_SANSB(10), fill=INK)
    slots = [
        ("OVERNIGHT", "Russia drones; Riyadh intercepts"),
        ("MORNING", "NZ count; EU summit ends"),
        ("MIDDAY", "De Cos ECB; Tube strike"),
        ("AFTERNOON", "Storms peak; Mecca pact"),
        ("EVENING", "Gaza toll; markets close"),
    ]
    sw = (w - 12) // len(slots)
    d.line([x + 6, y + 22, x + w - 6, y + 22], fill=RULE, width=1)
    for i, (when, what) in enumerate(slots):
        sx = x + 6 + i * sw
        d.ellipse([sx + sw // 2 - 3, y + 19, sx + sw // 2 + 3, y + 25],
                  fill=ACCENT)
        d.text((sx + 2, y + 27), when, font=F_SANSB(8), fill=ACCENT)
        d.text((sx + 2, y + 36), what, font=F_SANS(8), fill=MUTED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    _masthead(d)
    _lead(d, MARGIN, MAST_H + 8, W - 2 * MARGIN, LEAD_H)
    cols, col_h = column_plan(d)
    top = MAST_H + 8 + LEAD_H + 10
    for ci, groups in enumerate(cols):
        cx = MARGIN + ci * (COL_W + GUTTER)
        cy = top
        for g, items in groups:
            _header(d, cx, cy, g)
            cy += HDR_H + 2
            for s in items:
                cy = _brief(d, cx, cy, s)
                cy += BRIEF_GAP
            cy += 6
    band_y = top + col_h + 10
    if band_y + BAND_H + 8 + TL_H + 6 + FOOT_H > H:
        raise SystemExit(f"layout overflow: band_y {band_y}, columns {col_h}")
    map_w = 300
    _world_map(img, d, MARGIN, band_y, map_w, BAND_H)
    vx = MARGIN + map_w + GUTTER
    vw = (W - 2 * MARGIN - map_w - 2 * GUTTER) // 3
    _vignette(d, vx, band_y, vw, BAND_H, "strike", "KUWAIT: THE STRIKE")
    _vignette(d, vx + vw + 6, band_y, vw, BAND_H, "storm", "THANKSGIVING STORMS")
    _vignette(d, vx + 2 * (vw + 6), band_y, vw, BAND_H, "parliament",
              "WELLINGTON: HUNG PARLIAMENT")
    tl_y = band_y + BAND_H + 8
    _timeline(d, MARGIN, tl_y, W - 2 * MARGIN, TL_H)
    foot_y = tl_y + TL_H + 6
    d.text((MARGIN, foot_y), "THE GLOBAL TIMES  ·  FRIDAY 27 NOVEMBER 2026  ·  40 STORIES, 8 REGIONS",
           font=F_SANSB(10), fill=MUTED)
    d.text((W - MARGIN - 210, foot_y), "Sources listed in SOURCES.md",
           font=F_SANS(10), fill=MUTED)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.png")
    img.save(path, "PNG", optimize=True)
    print(f"wrote {path} {os.path.getsize(path)} bytes, "
          f"columns height {col_h}, band_y {band_y}, foot_y {foot_y}")


if __name__ == "__main__":
    main()

