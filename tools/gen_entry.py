#!/usr/bin/env python3
"""Build render.html for news-image-20261127 from the story data below.

Fresh for this edition. Story text is condensed from news.md (same
facts, same VERIFY pills, same stats — brief lines carry each figure
once, never twice). Reads tools/land.svg and the three woff2 fonts
(embedded base64, no network at render time), draws the 13 scenes
via tools/scenes.py, places numbered map badges with a greedy
>=15px collision check, and writes render.html.

Usage: python3 tools/gen_entry.py
"""
import base64
import html as htmlmod
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from scenes import SCENE_SVG  # noqa: E402

# ---------------------------------------------------------------- tokens
PAPER = "#f7f1de"
INK = "#141414"
BODY = "#262626"
ACCENT = "#a31621"
NAVY = "#14264d"
GOLD = "#d8b45a"
CARD = "#fffdf4"
FRAME = "#d8cfb0"
MUTED = "#5c5540"
LAND = "#c9bd93"
MAPBG = "#ece5cb"

REGION_COLOUR = {
    "Middle East": "#c96a1e",
    "Europe": "#1f5fa8",
    "Africa": "#c0392b",
    "Asia": "#1e8a4c",
    "N. America": "#6a4fa3",
    "S. America": "#b03a7d",
    "Oceania": "#0e7d8c",
    "World": "#14264d",
}

PILL_COLOUR = {
    "OFFICIAL": "#1e7a46",
    "CONFIRMED": "#1f5fa8",
    "REPORTED": "#a31621",
    "CLAIM": "#b7791f",
}

LEAD_H = 178
LEAD_SCENE_H = 78
FEAT_H = 148
FEAT_SCENE_H = 52

# ---------------------------------------------------------------- stories
# Fields: n, city, headline, body, num, label, verify, source, region,
# lat, lon. Leads + features carry a scene; briefs are one line each.
LEADS = [
    dict(n=1, city="GULF OF OMAN",
         headline="US disables second ship breaching Iran blockade",
         body="US forces fire on the Palau-flagged vessel's stern after "
              "repeated warnings; the crew is unharmed.",
         num="2", label="SHIPS DISABLED", verify="CONFIRMED",
         source="CBS", region="Middle East", lat=24.5000, lon=58.5000),
    dict(n=2, city="BRUSSELS",
         headline="EU summit ends with no budget or Ukraine loan deal",
         body="After 12+ hours of talks, 24 of 27 states back the "
              "\u20ac45bn loan; talks resume in December.",
         num="\u20ac45bn", label="LOAN STALLED", verify="CONFIRMED",
         source="AP", region="Europe", lat=50.8503, lon=4.3517),
    dict(n=3, city="WASHINGTON",
         headline="Hackers breach US Air Force's Cloud One platform",
         body="Reuters reports the breach reached the control plane, "
              "putting tactical and logistics data at risk.",
         num="200+", label="BASES AFFECTED", verify="REPORTED",
         source="REUTERS", region="N. America", lat=38.9072, lon=-77.0369),
]

FEATURES = [
    dict(n=4, city="GAZA",
         headline="Israeli strikes kill four in Gaza on Friday",
         body="A leader's son survives; MSF says two of its staff died "
              "in a clinic hit.",
         num="4", label="KILLED FRIDAY", verify="REPORTED",
         source="AL JAZEERA", region="Middle East",
         lat=31.5017, lon=34.4668),
    dict(n=5, city="KYIV",
         headline="Russia launches 155 drones at Ukraine overnight",
         body="110 downed, 27 sites hit; one killed in Zaporizhzhia as "
              "NATO jets scramble.",
         num="155", label="DRONES LAUNCHED", verify="REPORTED",
         source="KYIV POST", region="Europe", lat=50.4501, lon=30.5234),
    dict(n=6, city="ISLAMABAD",
         headline="Pakistan, Saudi Arabia and Turkey pledge Saudi defence",
         body="Pact trio condemns Houthi attacks; a Saudi strike kills "
              "11 in Taiz, Yemen.",
         num="3", label="STATES PLEDGE", verify="CONFIRMED",
         source="AL JAZEERA", region="Asia", lat=33.6844, lon=73.0479),
    dict(n=7, city="OTTAWA",
         headline="Canada's top court upholds Quebec symbols ban",
         body="The 2019 law bars public servants from wearing "
              "headscarves.",
         num="2019", label="LAW UPHELD", verify="CONFIRMED",
         source="BBC", region="N. America", lat=45.4215, lon=-75.6972),
    dict(n=8, city="WELLINGTON",
         headline="NZ coalition one seat short; Opportunity kingmaker",
         body="Luxon lands at 65 of 130; the seven-seat centrists hold "
              "the balance.",
         num="65/130", label="SEATS, 1 SHORT", verify="CONFIRMED",
         source="THE GUARDIAN", region="Oceania",
         lat=-41.2865, lon=174.7762),
    dict(n=9, city="JUBA",
         headline="South Sudan lifts emergency in four states",
         body="Kiir lifts the order before the first vote since "
              "independence, 11 Feb 2027.",
         num="4", label="STATES FREED", verify="REPORTED",
         source="AFRICANEWS", region="Africa", lat=4.8594, lon=31.5713),
    dict(n=10, city="MALINDI",
         headline="Cult leader Mackenzie guilty over 123 more deaths",
         body="Followers starved in Shakahola forest; he already serves "
              "200 years.",
         num="123", label="MORE DEATHS", verify="CONFIRMED",
         source="BBC", region="Africa", lat=-3.2194, lon=40.1169),
    dict(n=11, city="KARACHI",
         headline="Building collapse toll rises to eight",
         body="A worker is pulled alive after 54 hours; the building "
              "chief is sacked.",
         num="54 hrs", label="BURIED, ALIVE", verify="CONFIRMED",
         source="DAWN", region="Asia", lat=24.8607, lon=67.0011),
    dict(n=12, city="WASHINGTON",
         headline="FCC approves SpaceX plan for a million satellites",
         body="Space data centres run on sunlight; astronomers warn of "
              "debris.",
         num="1,000,000", label="SATELLITES OK'D", verify="CONFIRMED",
         source="AL JAZEERA", region="N. America",
         lat=38.9072, lon=-77.0369),
    dict(n=13, city="SHANGHAI",
         headline="Chinese stocks post biggest gain in two years",
         body="Shanghai up 3.74%, Hong Kong 3.32% on Beijing's pledge.",
         num="+3.74%", label="SHANGHAI GAIN", verify="CONFIRMED",
         source="CNBC", region="Asia", lat=31.2304, lon=121.4737),
]

# Briefs: n, city, one-line text (each figure appears once only),
# source, region, lat, lon.
BRIEFS = [
    dict(n=14, city="CHERNIHIV",
         text="Nine children returned from Russia Friday",
         source="AP", region="Europe", lat=51.4982, lon=31.2893),
    dict(n=15, city="EL HIERRO",
         text="Eight migrants dead on boat near Canaries",
         source="REUTERS", region="Europe", lat=27.8063, lon=-17.9158),
    dict(n=16, city="JOHANNESBURG",
         text="Mashaba elected mayor in ANC deal",
         source="REUTERS", region="Africa", lat=-26.2041, lon=28.0473),
    dict(n=17, city="SANAM",
         text="Gunmen kill 13 soldiers at Guard compound",
         source="AL JAZEERA", region="Africa", lat=13.8500, lon=3.6000),
    dict(n=18, city="BOGOR",
         text="Mine search ends; 13 dead, 14 still missing",
         source="AFP", region="Asia", lat=-6.5971, lon=106.8060),
    dict(n=19, city="NAIROBI",
         text="Twice-yearly HIV prevention shot reaches Africa",
         source="RFI", region="Africa", lat=-1.2921, lon=36.8219),
    dict(n=20, city="BUENOS AIRES",
         text="Congress bars money-printing",
         source="AL JAZEERA", region="S. America",
         lat=-34.6037, lon=-58.3816),
    dict(n=21, city="MEXICO CITY",
         text="Mexico complains over DEA tip lines",
         source="AL JAZEERA", region="N. America",
         lat=19.4326, lon=-99.1332),
    dict(n=22, city="CARACAS",
         text="Venezuela to repeal opposition ban",
         source="AL JAZEERA", region="S. America",
         lat=10.4806, lon=-66.9036),
    dict(n=23, city="TOKYO",
         text="Core inflation 2.9%, highest since July 2025",
         source="JAPAN TIMES", region="Asia", lat=35.6762, lon=139.6503),
    dict(n=24, city="BERLIN",
         text="Biggest defence rise since Cold War approved",
         source="CNBC", region="Europe", lat=52.5200, lon=13.4050),
    dict(n=25, city="TALLINN",
         text="Estonia shuts five Russia crossings 1 Dec",
         source="EURONEWS", region="Europe", lat=59.4370, lon=24.7536),
    dict(n=26, city="LONDON",
         text="Norse Atlantic grounds flights, files bankrupt",
         source="CNBC", region="Europe", lat=51.5074, lon=-0.1278),
    dict(n=27, city="TOKYO",
         text="Malinin sets short program record, 114.81",
         source="AFP", region="Asia", lat=35.6762, lon=139.6503),
    dict(n=28, city="NOTTINGHAM",
         text="Forest beat Chelsea 3-2 at home",
         source="BBC SPORT", region="Europe", lat=52.9548, lon=-1.1581),
    dict(n=29, city="BATUMI",
         text="Turkey summons envoy; 16 fans detained",
         source="FRANCE 24", region="Europe", lat=41.6367, lon=41.6368),
    dict(n=30, city="GLOBAL",
         text="Earth above 2\u00b0C for seven days, a first",
         source="PHYS.ORG", region="World", lat=0.0, lon=0.0),
    dict(n=31, city="MADRID",
         text="Spain ends campaign before Sunday snap vote",
         source="BBC", region="Europe", lat=40.4168, lon=-3.7038),
    dict(n=32, city="LIMA",
         text="IDB pledges $10bn for Peru over four years",
         source="ANSA", region="S. America", lat=-12.0464, lon=-77.0428),
]

ALSO_TODAY = [
    ("MARKETS", "Brent crude near $97.71 a barrel, first weekly gain in "
                "four weeks; S&P 500 up 1.6% in its best week in a year."),
    ("USA", "Thanksgiving storm: thousands still without power; "
           "nearly 400 flights cancelled."),
]

ALL = LEADS + FEATURES + BRIEFS

# Map badge nudges (dx, dy in px from the true dot) so crowded
# badges fan out instead of stacking. Tuned by hand for this edition.
BADGE_NUDGE = {
    1: (0, 12), 2: (1, 15), 3: (10, -14), 4: (0, 12), 5: (17, -14),
    6: (0, 12), 7: (-16, -16), 8: (-10, -12), 9: (0, 12), 10: (0, 12),
    11: (0, 12), 12: (0, 14), 13: (0, 12), 14: (0, 15), 15: (-15, 11),
    16: (0, 12), 17: (0, 12), 18: (0, 12), 19: (13, -8), 20: (0, 12),
    21: (0, 12), 22: (0, 12), 23: (0, -13), 24: (1, -13), 25: (0, -10),
    26: (-14, -13), 27: (0, 13), 28: (-11, 15), 29: (16, 12), 30: (0, 12),
    31: (-18, 15), 32: (0, 12),
}

MAP_W, MAP_H = 984, 144


def project(lon, lat):
    """Story lat/lon -> map panel coordinates (same as gen_map.py)."""
    x = (lon + 180.0) / 360.0 * MAP_W
    y = (75.0 - lat) / 127.0 * MAP_H
    return x, y


def esc(text):
    return htmlmod.escape(text)


# ------------------------------------------------------------------ pieces

def font_css():
    """@font-face rules with the woff2 files embedded as base64."""
    specs = [
        ("Playfair Display", "PlayfairDisplay-700.woff2", "700 900"),
        ("Libre Franklin", "LibreFranklin-400.woff2", "400 700"),
        ("Oswald", "Oswald-600.woff2", "500 700"),
    ]
    rules = []
    for family, fname, weight in specs:
        path = os.path.join(ENTRY, "fonts", fname)
        with open(path, "rb") as fh:
            b64 = base64.b64encode(fh.read()).decode("ascii")
        rules.append(
            "@font-face{font-family:'%s';font-style:normal;"
            "font-weight:%s;font-display:swap;"
            "src:url(data:font/woff2;base64,%s) format('woff2');}"
            % (family, weight, b64))
    return "\n".join(rules)


def pill(verify):
    colour = PILL_COLOUR[verify]
    return ('<span class="pill" style="background:%s">%s</span>'
            % (colour, verify))


def region_chip(region):
    colour = REGION_COLOUR[region]
    return ('<span class="rchip" style="background:%s">%s</span>'
            % (colour, esc(region).upper()))


def scene_block(story, height, feat=False):
    """SVG scene with the coloured stat ribbon overlaid at its base."""
    svg = SCENE_SVG[story["n"]]()
    colour = REGION_COLOUR[story["region"]]
    cls = "ribbon feat" if feat else "ribbon"
    return (
        '<div class="scene" style="height:%dpx">'
        '<svg viewBox="0 0 200 48" preserveAspectRatio="xMidYMid slice">%s</svg>'
        '<div class="%s" style="background:%s">'
        '<span class="rnum">%s</span><span class="rlabel">%s</span>'
        '</div></div>'
        % (height, svg, cls, colour, esc(story["num"]), esc(story["label"])))


def lead_card(story):
    return (
        '<div class="card lead" style="height:%dpx">'
        '%s'
        '<div class="chead"><span class="cnum">%d</span>'
        '<span class="ccity">%s</span>%s</div>'
        '<h2>%s</h2><p>%s</p>'
        '<div class="meta">%s<span class="src">%s</span></div>'
        '</div>'
        % (LEAD_H, scene_block(story, LEAD_SCENE_H), story["n"],
           esc(story["city"]), pill(story["verify"]),
           esc(story["headline"]), esc(story["body"]),
           region_chip(story["region"]), esc(story["source"])))


def feature_card(story):
    return (
        '<div class="card feat" style="height:%dpx">'
        '%s'
        '<div class="chead"><span class="cnum">%d</span>'
        '<span class="ccity">%s</span>%s</div>'
        '<h3>%s</h3><p>%s</p>'
        '<div class="meta">%s<span class="src">%s</span></div>'
        '</div>'
        % (FEAT_H, scene_block(story, FEAT_SCENE_H, feat=True), story["n"],
           esc(story["city"]), pill(story["verify"]),
           esc(story["headline"]), esc(story["body"]),
           region_chip(story["region"]), esc(story["source"])))


def brief_line(story):
    colour = REGION_COLOUR[story["region"]]
    return (
        '<div class="brief"><span class="bnum" style="color:%s">%d.</span> '
        '<b>%s</b> \u2014 %s <span class="bsrc">%s</span></div>'
        % (colour, story["n"], esc(story["city"]), esc(story["text"]),
           esc(story["source"])))


def map_panel(land_svg):
    """World map: country outlines, numbered dots, fanned-out badges."""
    dots = []
    badges = []
    placed = []  # (x, y, n) for the collision check
    for story in ALL:
        x, y = project(story["lon"], story["lat"])
        dx, dy = BADGE_NUDGE.get(story["n"], (0, 12))
        bx, by = x + dx, y + dy
        bx = min(max(bx, 10), MAP_W - 10)
        by = min(max(by, 8), MAP_H - 8)
        placed.append((bx, by, story["n"]))
        dots.append(
            '<circle cx="%.1f" cy="%.1f" r="2.2" fill="%s" '
            'stroke="#fffdf4" stroke-width="0.8"/>'
            % (x, y, REGION_COLOUR[story["region"]]))
        badges.append(
            '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" '
            'stroke="#5c5540" stroke-width="0.7"/>'
            % (x, y, bx, by))
        badges.append(
            '<g><circle cx="%.1f" cy="%.1f" r="6.5" fill="%s" '
            'stroke="#fffdf4" stroke-width="1"/>'
            '<text x="%.1f" y="%.1f" font-size="7.5" fill="#fffdf4" '
            'text-anchor="middle" font-weight="700" '
            'font-family="Libre Franklin, sans-serif">%d</text></g>'
            % (bx, by, REGION_COLOUR[story["region"]],
               bx, by + 2.7, story["n"]))
    worst = 999.0
    worst_pair = None
    for i in range(len(placed)):
        for j in range(i + 1, len(placed)):
            d = math.hypot(placed[i][0] - placed[j][0],
                           placed[i][1] - placed[j][1])
            if d < worst:
                worst, worst_pair = d, (placed[i][2], placed[j][2])
    print("min badge centre distance: %.1f px (need >= 15), pair %s"
          % (worst, worst_pair))
    if worst < 15:
        print("WARNING: badge collision below 15px")
    labels = "".join([
        '<text x="18" y="18" font-size="8" fill="#5c5540" '
        'font-weight="700" font-family="Libre Franklin, sans-serif">'
        'N. AMERICA</text>',
        '<text x="400" y="32" font-size="8" fill="#5c5540" '
        'font-weight="700" font-family="Libre Franklin, sans-serif">'
        'EUROPE</text>',
        '<text x="700" y="70" font-size="8" fill="#5c5540" '
        'font-weight="700" font-family="Libre Franklin, sans-serif">'
        'ASIA</text>',
        '<text x="880" y="120" font-size="8" fill="#5c5540" '
        'font-weight="700" font-family="Libre Franklin, sans-serif">'
        'OCEANIA</text>',
    ])
    return (
        '<div class="mapsec"><div class="maptitle">WHERE IT HAPPENED '
        '\u2014 SCENES 1\u201313</div>'
        '<svg class="map" viewBox="0 0 984 144" width="984" height="144">'
        '<rect x="0" y="0" width="984" height="144" fill="%s"/>'
        '<g fill="%s" stroke="%s" stroke-width="0.4">%s</g>'
        '%s%s%s</svg></div>'
        % (MAPBG, LAND, MAPBG, land_svg, labels,
           "".join(badges), "".join(dots)))


# ------------------------------------------------------------------ page

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{background:#e8e0c8}
.page{width:1024px;height:1024px;background:%s;color:%s;
font-family:'Libre Franklin',sans-serif;padding:0 20px 8px;overflow:hidden}
header{background:%s;margin:0 -20px;padding:8px 20px 6px;color:#fff}
.kicker{color:%s;font-size:10px;letter-spacing:3px;font-weight:700}
header h1{font-family:'Playfair Display',serif;font-weight:900;
font-size:42px;line-height:1.05;letter-spacing:0.5px}
header h1 span{border-bottom:3px solid %s}
.dateline{font-size:10.5px;letter-spacing:1.6px;color:#e8e0c8;margin-top:4px}
.strip{background:%s;color:#fff;display:flex;gap:18px;padding:4px 10px;
margin:0 -20px;font-size:10px;font-weight:700;letter-spacing:0.3px}
.strip div{white-space:nowrap}
.chips{display:flex;gap:6px;align-items:center;padding:5px 0 4px;
font-size:9px;font-weight:700}
.chips .ct{color:%s;letter-spacing:1px}
.chip{color:#fff;padding:2px 6px;border-radius:2px;letter-spacing:0.4px}
.leads{display:flex;gap:8px}
.card{background:%s;border:1px solid %s;overflow:hidden;position:relative}
.lead{width:322px;flex:0 0 322px}
.feats{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}
.scene{position:relative;overflow:hidden}
.scene svg{width:100%%;height:100%%;display:block}
.ribbon{position:absolute;left:0;right:0;bottom:0;color:#fff;
display:flex;align-items:baseline;gap:6px;padding:2px 7px}
.rnum{font-family:Oswald,sans-serif;font-weight:600;font-size:13px}
.rlabel{font-size:8.5px;font-weight:700;letter-spacing:0.8px}
.ribbon.feat{padding:1px 7px}
.ribbon.feat .rnum{font-size:11px}
.ribbon.feat .rlabel{font-size:7.5px}
.chead{display:flex;align-items:center;gap:5px;padding:3px 7px 0}
.cnum{font-family:Oswald,sans-serif;font-weight:600;font-size:12px;color:%s}
.ccity{font-size:10px;font-weight:700;letter-spacing:0.8px}
.pill{margin-left:auto;color:#fff;font-size:7.5px;font-weight:700;
padding:1.5px 5px;border-radius:2px;letter-spacing:0.6px}
.lead h2{font-family:'Playfair Display',serif;font-weight:900;
font-size:14.5px;line-height:1.12;padding:1px 7px 0}
.lead p{font-size:10px;line-height:1.3;color:%s;padding:2px 7px 0}
.feat h3{font-family:'Playfair Display',serif;font-weight:900;
font-size:11.5px;line-height:1.12;padding:1px 6px 0}
.feat p{font-size:9.5px;line-height:1.28;color:%s;padding:1px 6px 0}
.meta{display:flex;align-items:center;gap:5px;padding:2px 7px 0}
.rchip{color:#fff;font-size:7.5px;font-weight:700;padding:1.5px 5px;
border-radius:2px;letter-spacing:0.5px}
.src{margin-left:auto;font-size:8px;color:%s;font-weight:700;letter-spacing:0.5px}
.seclabel{font-size:11px;font-weight:700;letter-spacing:2px;
color:%s;padding:5px 0 3px}
.mapsec{border:1px solid %s;background:%s}
.maptitle{font-size:9.5px;font-weight:700;letter-spacing:1.6px;
color:%s;padding:3px 8px 0}
.map{display:block}
.briefcols{display:grid;grid-template-columns:1fr 1fr 1fr;gap:0 14px}
.briefcols>div{min-width:0}
.brief{font-size:9.5px;line-height:1.45;white-space:nowrap;color:%s}
.brief b{font-weight:700}
.bnum{font-family:Oswald,sans-serif;font-weight:600}
.bsrc{color:%s;font-size:8px;font-weight:700}
.also{display:flex;gap:16px;padding:4px 0 0;font-size:9.5px}
.also div{white-space:nowrap}
.also b{color:%s}
footer{margin:0 -20px}
.datecheck{background:%s;color:#fff;padding:5px 20px 4px;font-size:9px;
line-height:1.45}
.datecheck b{letter-spacing:1.4px}
.sources{background:%s;color:#fff;padding:4px 20px 5px;font-size:8.5px;
line-height:1.4}
.sources b{letter-spacing:1.2px}
""" % (PAPER, INK, NAVY, GOLD, GOLD, ACCENT, MUTED, CARD, FRAME,
       ACCENT, BODY, BODY, MUTED, NAVY, FRAME, MAPBG, NAVY, BODY,
       MUTED, ACCENT, ACCENT, NAVY)


def build():
    with open(os.path.join(HERE, "land.svg"), encoding="utf-8") as fh:
        land_svg = fh.read()
    counts = {}
    for story in ALL:
        counts[story["region"]] = counts.get(story["region"], 0) + 1
    print("region counts:", counts, "total stories:", len(ALL))
    chips = "".join(
        '<span class="chip" style="background:%s">%s %d</span>'
        % (REGION_COLOUR[r], r.upper(), counts[r])
        for r in ["Middle East", "Europe", "Africa", "Asia",
                  "N. America", "S. America", "Oceania", "World"])
    strip = "".join(
        '<div>%d. %s \u2014 %s</div>' % (n, esc(city), esc(text))
        for n, city, text in [
            (1, "GULF OF OMAN", "US disables 2nd blockade ship"),
            (2, "BRUSSELS", "EU summit ends with no deal"),
            (3, "WASHINGTON", "Hackers breach Air Force Cloud One"),
        ])
    brief_cols = []
    for chunk in (BRIEFS[0:7], BRIEFS[7:13], BRIEFS[13:19]):
        brief_cols.append(
            "<div>" + "".join(brief_line(b) for b in chunk) + "</div>")
    also = "".join(
        '<div><b>%s:</b> %s</div>' % (label, esc(text))
        for label, text in ALSO_TODAY)
    page = (
        '<!DOCTYPE html><html><head><meta charset="utf-8">'
        '<style>%s%s</style></head><body><div class="page">'
        '<header><div class="kicker">FRIDAY EDITION \u2022 WORLD NEWS '
        'IN ONE PAGE</div><h1>THE <span>WORLD TODAY</span></h1>'
        '<div class="dateline">FRIDAY 27 NOVEMBER 2026 \u2022 32 STORIES '
        '\u2022 6 CONTINENTS \u2022 13 SCENES DRAWN IN CODE</div></header>'
        '<div class="strip">%s</div>'
        '<div class="chips"><span class="ct">REGIONS</span>%s</div>'
        '<div class="leads">%s</div>'
        '<div class="seclabel">THE DAY IN 10 MORE</div>'
        '<div class="feats">%s</div>'
        '%s'
        '<div class="seclabel">THE REST OF THE DAY</div>'
        '<div class="briefcols">%s</div>'
        '<div class="also">%s</div>'
        '<footer><div class="datecheck"><b>DATE CHECK \u2014 LEFT OUT '
        'ON PURPOSE:</b> Jazan refinery strike, Kuwait drone strike, '
        'Gaza 9 killed, Ebola 12,021 cases, Kim nuclear tour, EU summit '
        'opening, ECB president pick, UK net migration, Bangkok refinery '
        'fire, Odesa grain ships, Zelensky BBC interview, Thanksgiving '
        'nor\u2019easter, Myanmar ICJ refusal and Ibiza tanker \u2014 all '
        'Thursday 26 Nov; Cairo tanker fire and Poundland \u2014 Wed 25 '
        'Nov; Bears\u2013Lions and Eagles\u2013Cowboys \u2014 Thu 26 Nov '
        'games; Duterte trial opens Mon 30 Nov; Hera/Dimorphos \u2014 '
        '25\u201326 Nov; Vietnam death-penalty vote and Trump second '
        'carrier \u2014 date unverified.</div>'
        '<div class="sources"><b>SOURCES:</b> Reuters, AP, CBS, '
        'Al Jazeera, BBC, The Guardian, Kyiv Post, Africanews/AFP, CNBC, '
        'France 24, Dawn, Japan Times, Euronews, Le Monde, RFI, Phys.org, '
        'ANSA. Pictures and map drawn in code, not photos. '
        'OFFICIAL = on the record \u2022 CONFIRMED = 2+ outlets \u2022 '
        'REPORTED = one outlet \u2022 CLAIM = one side\u2019s word only.'
        '</div></footer>'
        '</div></body></html>'
        % (font_css(), CSS, strip, chips,
           "".join(lead_card(s) for s in LEADS),
           "".join(feature_card(s) for s in FEATURES),
           map_panel(land_svg),
           "".join(brief_cols), also))
    out = os.path.join(ENTRY, "render.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(page)
    print("wrote %s (%d bytes)" % (out, len(page)))


if __name__ == "__main__":
    build()
