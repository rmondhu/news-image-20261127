#!/usr/bin/env python3
"""The 13 code-drawn vector scenes for news-image-20261127.

Fresh for this edition (v2: wide canvas), drawn from the
ILLUSTRATION lines in news.md. Every scene is flat vector SVG in a
200x48 viewBox — the same wide aspect as the lead and feature scene
slots, so nothing is cropped at card size. Palette is 2-4 flat
colours, no gradients, no photos: a full environment background,
two or three large layered elements with contrasting scale, and one
small detail kept inside x 18..182 so the feature slot's side crop
never eats it. The stat ribbon is an HTML overlay added by
gen_entry.py, not part of the SVG.

Usage: from scenes import SCENE_SVG  # dict n -> svg fragment
"""
import math

# Each entry: a function of no arguments returning the inner SVG for
# a 200 wide x 48 tall viewBox.


def _rect(x, y, w, h, fill):
    return '<rect x="%s" y="%s" width="%s" height="%s" fill="%s"/>' % (x, y, w, h, fill)


def _circle(cx, cy, r, fill):
    return '<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (cx, cy, r, fill)


def _ellipse(cx, cy, rx, ry, fill):
    return '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s"/>' % (cx, cy, rx, ry, fill)


def _poly(points, fill):
    return '<polygon points="%s" fill="%s"/>' % (points, fill)


def _path(d, fill, stroke=None, width=None):
    extra = ""
    if stroke is not None:
        extra = ' stroke="%s" stroke-width="%s"' % (stroke, width)
    return '<path d="%s" fill="%s"%s/>' % (d, fill, extra)


def _line(x1, y1, x2, y2, stroke, width):
    return ('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" '
            'stroke-width="%s"/>' % (x1, y1, x2, y2, stroke, width))


def _text(x, y, size, fill, body, anchor="middle", weight="700"):
    return ('<text x="%s" y="%s" font-size="%s" fill="%s" '
            'text-anchor="%s" font-weight="%s" font-family="sans-serif">%s</text>'
            % (x, y, size, fill, anchor, weight, body))


def _cloud(cx, cy, fill, scale=1.0):
    s = scale
    return "".join([
        _ellipse(cx, cy, 16 * s, 5 * s, fill),
        _ellipse(cx - 11 * s, cy + 1.5 * s, 9 * s, 3.5 * s, fill),
        _ellipse(cx + 11 * s, cy + 1.5 * s, 9 * s, 3.5 * s, fill),
    ])


def _person(x, y, scale, shirt, skin="#e8b98a"):
    """Standing figure, feet at (x, y), height ~11*scale."""
    s = scale
    return "".join([
        _circle(x, y - 9 * s, 2.2 * s, skin),
        _rect(x - 2.2 * s, y - 7 * s, 4.4 * s, 5 * s, shirt),
        _rect(x - 1.9 * s, y - 2 * s, 1.5 * s, 2 * s, "#262626"),
        _rect(x + 0.4 * s, y - 2 * s, 1.5 * s, 2 * s, "#262626"),
    ])


def _waves(y, colour):
    """Two wave lines across the panel at height y."""
    return "".join([
        _path("M0,%s Q25,%s 50,%s T100,%s T150,%s T200,%s"
              % (y, y - 3, y, y, y, y), "none", colour, 1.6),
        _path("M0,%s Q25,%s 50,%s T100,%s T150,%s T200,%s"
              % (y + 4, y + 1, y + 4, y + 4, y + 4, y + 4),
              "none", colour, 1.6),
    ])


def _flag(x, y, w, h, colour):
    """Small flag on a pole at (x, y)."""
    return "".join([
        _rect(x, y, 1.6, h + 6, "#5c5540"),
        _rect(x + 1.6, y, w, h, colour),
    ])


def _star4(cx, cy, r, fill):
    """Four-point sparkle."""
    return _poly("%s,%s %s,%s %s,%s %s,%s %s,%s %s,%s %s,%s %s,%s" % (
        cx, cy - r, cx + r * 0.35, cy - r * 0.35, cx + r, cy,
        cx + r * 0.35, cy + r * 0.35, cx, cy + r,
        cx - r * 0.35, cy + r * 0.35, cx - r, cy,
        cx - r * 0.35, cy - r * 0.35), fill)


# ------------------------------------------------------------------ scenes

def scene_oman():
    """1 GULF OF OMAN — dusk gulf, smoking merchant ship, aircraft."""
    return "".join([
        _rect(0, 0, 200, 28, "#e0905a"),            # dusk sky
        _circle(168, 9, 6, "#f7e3b0"),              # low sun
        _cloud(38, 8, "#f2c49a", 0.9),
        _rect(0, 28, 200, 20, "#2e5a7a"),           # gulf water
        _rect(0, 28, 200, 2, "#7fa8bf"),
        _waves(38, "#7fa8bf"),
        _rect(12, 17, 30, 6, "#3a4a55"),            # distant tanker
        _rect(20, 13, 10, 5, "#3a4a55"),
        _rect(58, 26, 88, 10, "#5c6670"),           # merchant hull
        _rect(58, 26, 88, 2, "#3a4248"),
        _rect(74, 17, 26, 9, "#d8d2c2"),            # superstructure
        _rect(79, 19, 14, 4, "#2e5a7a"),
        _rect(108, 18, 7, 8, "#8a9298"),            # funnel
        _circle(142, 22, 5, "#8a8a8a"),             # smoke from stern
        _circle(148, 16, 6, "#9a9a9a"),
        _circle(154, 10, 5, "#ababab"),
        _poly("88,8 120,8 104,13", "#4a4a4a"),       # military aircraft
        _rect(84, 9, 40, 2.4, "#4a4a4a"),
        _flag(140, 23, 9, 5, "#4a90d9"),            # tiny Palau flag
    ])


def scene_brussels():
    """2 BRUSSELS — night square, EU banner, round table, banknotes."""
    stars = "".join([
        _circle(100 + 7 * math.cos(a),
                11 + 7 * math.sin(a), 1.2, "#d8b45a")
        for a in [i * math.pi / 6 for i in range(12)]])
    flags = "".join([
        _flag(52 + i * 11, 22, 8, 5, c)
        for i, c in enumerate(
            ["#1f5fa8", "#c0392b", "#1e8a4c", "#d8b45a", "#6a4fa3",
             "#c96a1e", "#0e7d8c", "#b03a7d", "#14264d"])])
    return "".join([
        _rect(0, 0, 200, 48, "#14264d"),            # night square
        _circle(180, 7, 3, "#f7e3b0"),
        _rect(70, 3, 60, 16, "#1f5fa8"),            # EU banner
        stars,
        _rect(0, 30, 200, 18, "#2a3a5e"),           # floor
        _ellipse(100, 33, 58, 5, "#d8cfb0"),        # round table
        _ellipse(100, 31.5, 58, 5, "#fffdf4"),
        flags,
        _rect(140, 26, 24, 6, "#7fb069"),           # euro banknotes
        _rect(140, 26, 24, 1.6, "#5d8a4c"),
        _text(152, 31.5, 6, "#14264d", "€", "middle", "900"),
        _circle(24, 11, 6, "#fffdf4"),              # clock past midnight
        _circle(24, 11, 5, "#14264d"),
        _line(24, 11, 24, 7, "#fffdf4", 1.2),
        _line(24, 11, 27, 13, "#fffdf4", 1.2),
    ])


def scene_cloudone():
    """3 WASHINGTON — server hall, warning screen, broken padlock."""
    racks = "".join([
        _rect(6 + i * 27, 12, 23, 22, "#232f45") for i in range(7)])
    lights = "".join([
        _circle(12 + i * 27, 17 + (j % 3) * 7, 1.4, c)
        for i in range(7) for j, c in enumerate(
            ["#7fb069", "#d8b45a", "#a31621"]) if (i + j) % 2 == 0])
    return "".join([
        _rect(0, 0, 200, 48, "#141c2c"),            # dark hall
        _rect(0, 38, 200, 10, "#0d1320"),
        racks,
        lights,
        _rect(72, 3, 56, 11, "#fffdf4"),            # big screen
        _poly("100,4 108,13 92,13", "#a31621"),      # warning triangle
        _text(100, 12, 6, "#fffdf4", "!", "middle", "900"),
        _rect(146, 14, 20, 12, "#d8b45a"),          # broken padlock
        _rect(151, 9, 10, 6, "#d8b45a"),
        _line(156, 9, 161, 4, "#fffdf4", 2),
        _circle(156, 20, 2, "#141c2c"),
        _poly("76,5 84,5 80,8", "#2e5a7a"),          # tiny jet on screen
        _rect(74, 6, 12, 1.4, "#2e5a7a"),
    ])


def scene_gaza():
    """4 GAZA — dusk street, damaged clinic, ambulances, tents."""
    blocks = "".join([
        _rect(8 + i * 30, 10 + (i % 2) * 3, 24, 20, "#8a6f4d")
        for i in range(3)])
    windows = "".join([
        _rect(14 + i * 30, 15 + (i % 2) * 3, 4, 4, "#f7e3b0")
        for i in range(3)])
    return "".join([
        _rect(0, 0, 200, 24, "#e8b06a"),            # dusk sky
        _circle(22, 8, 5, "#f7e3b0"),
        _cloud(120, 7, "#f2c49a", 0.8),
        blocks,
        windows,
        _rect(100, 17, 44, 13, "#fffdf4"),          # damaged clinic
        _poly("100,17 122,8 144,17", "#a31621"),
        _rect(116, 21, 11, 8, "#2e5a7a"),
        _flag(140, 10, 9, 5, "#fffdf4"),
        _rect(0, 30, 200, 18, "#c9b183"),           # street
        _rect(16, 31, 38, 8, "#fffdf4"),            # ambulance
        _rect(20, 27, 14, 5, "#fffdf4"),
        _rect(32, 33.5, 7, 5, "#a31621"),
        _circle(22, 40, 2.6, "#262626"),
        _circle(46, 40, 2.6, "#262626"),
        _poly("160,26 176,40 144,40", "#d8cfb0"),    # tent
        _rect(158, 34, 5, 5, "#a31621"),            # tiny cross on tent
        _rect(160, 32, 1.6, 8, "#a31621"),
    ])


def scene_kyiv():
    """5 KYIV — night sky, drone swarm, air-defence flashes, station."""
    drones = "".join([
        _poly("%s,%s %s,%s %s,%s %s,%s" % (
            x, y - 2.4, x + 3, y, x, y + 2.4, x - 3, y), "#262626")
        for x, y in [(24, 10), (48, 7), (72, 11), (96, 7), (120, 10),
                     (144, 7), (168, 11), (36, 17), (108, 17), (156, 17)]])
    return "".join([
        _rect(0, 0, 200, 32, "#101c33"),            # night sky
        _circle(184, 8, 5, "#f7e3b0"),
        _circle(14, 6, 1.2, "#fffdf4"),
        _circle(88, 5, 1.2, "#fffdf4"),
        _circle(136, 6, 1.2, "#fffdf4"),
        drones,
        _star4(60, 20, 5, "#f2a541"),               # air-defence flashes
        _star4(132, 22, 5, "#f2a541"),
        _rect(0, 30, 200, 18, "#1d2c4a"),           # ground
        _rect(22, 31, 44, 8, "#3a4a5e"),            # power station
        _rect(30, 25, 5, 7, "#3a4a5e"),
        _rect(50, 23, 5, 9, "#3a4a5e"),
        _line(33, 25, 56, 19, "#d8b45a", 1.4),
        _line(56, 19, 84, 23, "#d8b45a", 1.4),
        _line(84, 23, 88, 19, "#d8b45a", 1.4),
        _poly("116,13 140,13 128,17", "#d8d2c2"),    # tiny jet climbing
        _rect(112, 14, 30, 1.8, "#d8d2c2"),
    ])


def scene_islamabad():
    """6 ISLAMABAD — conference hall, three flags, signed document."""
    return "".join([
        _rect(0, 0, 200, 48, "#e8dcc0"),            # hall wall
        _rect(0, 34, 200, 14, "#c9b183"),
        _rect(14, 6, 40, 12, "#1e5a8a"),            # Red Sea map
        _rect(22, 9, 24, 6, "#7fb069"),
        _rect(42, 9, 4, 6, "#2e5a7a"),
        _flag(66, 6, 16, 9, "#1e8a4c"),             # Pakistan
        _circle(76, 10.5, 3, "#fffdf4"),
        _flag(92, 6, 16, 9, "#1e8a4c"),             # Saudi Arabia
        _circle(102, 10.5, 2.8, "#fffdf4"),         # crescent on flag
        _circle(103.4, 10.5, 2.3, "#1e8a4c"),
        _flag(118, 6, 16, 9, "#c0392b"),            # Turkey
        _circle(128, 10.5, 3, "#fffdf4"),
        _rect(38, 24, 124, 8, "#7a5230"),           # long table
        _rect(38, 24, 124, 2, "#a3764a"),
        _rect(86, 18, 28, 7, "#fffdf4"),            # signed document
        _line(89, 21, 111, 21, "#5c5540", 1),
        _line(89, 23, 105, 23, "#5c5540", 1),
        _circle(108, 19.5, 2.4, "#c96a1e"),         # tiny crescent seal
        _circle(109, 19.5, 1.9, "#fffdf4"),
        _person(56, 33, 1.0, "#14264d"),
        _person(146, 33, 1.0, "#6a4fa3"),
    ])


def scene_ottawa():
    """7 OTTAWA — courtroom, judge's bench, symbols on a table."""
    return "".join([
        _rect(0, 0, 200, 48, "#e8dcc0"),            # courtroom wall
        _rect(0, 38, 200, 10, "#a3764a"),
        _rect(58, 8, 84, 12, "#7a5230"),            # judge's bench
        _rect(58, 8, 84, 2.4, "#a3764a"),
        _rect(84, 11, 32, 7, "#14264d"),
        _flag(158, 6, 16, 9, "#fffdf4"),            # Canada flag
        _rect(158, 6, 5.3, 9, "#c0392b"),
        _rect(168.7, 6, 5.3, 9, "#c0392b"),
        _poly("166,8 168,10.5 166,13 164,10.5", "#c0392b"),
        _rect(26, 22, 148, 8, "#c9a06a"),           # table
        _rect(26, 22, 148, 1.6, "#a3764a"),
        _poly("38,24 50,24 44,30", "#6a4fa3"),       # headscarf
        _circle(62, 27, 5, "#c96a1e"),              # turban
        _ellipse(82, 28, 7, 3.4, "#262626"),        # skullcap
        _rect(100, 23, 2.4, 7, "#a31621"),          # cross
        _rect(96.4, 25.4, 9.6, 2.4, "#a31621"),
        _rect(122, 23, 13, 7, "#fffdf4"),           # document
        _line(124, 26, 133, 26, "#5c5540", 1),
        _rect(18, 10, 14, 3.4, "#7a5230"),           # tiny gavel on bench
        _rect(24, 6, 2.6, 5, "#7a5230"),
    ])


def scene_wellington():
    """8 WELLINGTON — parliament, chamber seats, one empty."""
    seats = []
    for row in range(4):
        for col in range(10):
            if row == 1 and col == 5:
                continue  # the one empty seat
            x = 62 + col * 8
            y = 14 + row * 4.2
            seats.append(_circle(x, y, 2, "#14264d"))
    return "".join([
        _rect(0, 0, 200, 48, "#dce8e4"),            # pale sky
        _cloud(30, 7, "#fffdf4", 0.9),
        _rect(0, 32, 200, 16, "#7fb069"),           # lawn
        _rect(46, 10, 108, 24, "#8a8a8a"),          # parliament
        _rect(46, 10, 108, 3, "#5c5c5c"),
        _ellipse(100, 10, 54, 4, "#6a6a6a"),
        _rect(48, 32, 104, 2, "#5c5c5c"),
        _rect(92, 32, 16, 4, "#4a4a4a"),            # steps
        _rect(38, 29, 10, 7, "#d8cfb0"),            # tiny ballot box
        _rect(40.5, 26.5, 5, 2.6, "#a31621"),
        "".join(seats),
        _flag(148, 16, 10, 6, "#0e7d8c"),           # centrist flag
    ])


def scene_juba():
    """9 JUBA — dawn street, voter registration, the Nile behind."""
    crowd = "".join([
        _person(28 + i * 16, 35, 0.95, c)
        for i, c in enumerate(["#c0392b", "#1e8a4c", "#1f5fa8", "#c96a1e",
                               "#6a4fa3", "#0e7d8c"])])
    return "".join([
        _rect(0, 0, 200, 24, "#f2c98a"),            # dawn sky
        _circle(172, 9, 6, "#f2a541"),
        _cloud(34, 8, "#fffdf4", 0.8),
        _rect(0, 24, 200, 9, "#2e7a9a"),            # the Nile
        _waves(28, "#7fb8cc"),
        _rect(0, 33, 200, 15, "#c9b183"),           # street
        _rect(66, 28, 68, 7, "#7a5230"),            # registration table
        _rect(88, 22, 24, 7, "#fffdf4"),            # ballot box
        _rect(94, 19.5, 12, 2.8, "#a31621"),
        _flag(128, 19, 12, 7, "#1e8a4c"),
        _rect(134, 19, 6, 7, "#c0392b"),
        crowd,
        _rect(178, 30, 7, 4, "#fffdf4"),            # tiny card in a hand
    ])


def scene_malindi():
    """10 MALINDI — courtroom, empty chairs, forest through window."""
    chairs = "".join([
        _rect(22 + i * 18, 30, 12, 7, "#7a5230") for i in range(7)])
    trees = "".join([
        _poly("%s,20 %s,9 %s,20" % (x, x + 5, x + 10), "#1e8a4c")
        for x in (146, 162, 178)])
    return "".join([
        _rect(0, 0, 200, 48, "#e8dcc0"),
        _rect(142, 4, 52, 18, "#bcd8e8"),           # window
        _rect(142, 4, 52, 18, "none").replace(
            'fill="none"', 'fill="none" stroke="#7a5230" stroke-width="1.6"'),
        trees,
        _rect(142, 18, 52, 4, "#7fb069"),
        _rect(14, 9, 104, 11, "#7a5230"),           # judge's bench
        _rect(14, 9, 104, 2.4, "#a3764a"),
        _rect(54, 12, 24, 6, "#14264d"),
        _rect(0, 43, 200, 5, "#a3764a"),
        chairs,
        _rect(22, 7, 12, 3, "#7a5230"),             # gavel
        _rect(27, 3, 2.6, 4.6, "#7a5230"),
        _rect(116, 7, 3.4, 5, "#f7e3b0"),           # tiny candle
        _circle(117.7, 5, 1.6, "#f2a541"),
    ])


def scene_karachi():
    """11 KARACHI — collapsed building, crane, rescue stretcher."""
    return "".join([
        _rect(0, 0, 200, 28, "#dce8e4"),            # hazy sky
        _cloud(140, 7, "#fffdf4", 0.9),
        _rect(0, 28, 200, 20, "#b8a67e"),           # street
        _rect(10, 30, 52, 8, "#8a8a8a"),            # fallen slab
        _poly("10,30 62,30 56,37 16,37", "#7a7a7a"),
        _rect(18, 25, 38, 6, "#9a9a9a"),            # tilted slab
        _poly("18,25 56,25 50,30 24,30", "#8a8a8a"),
        _rect(120, 16, 52, 14, "#a89a7a"),          # standing block
        _rect(126, 19, 7, 6, "#5c5540"),
        _rect(142, 19, 7, 6, "#5c5540"),
        _rect(162, 6, 5, 24, "#d8b45a"),            # crane mast
        _rect(162, 6, 32, 3.4, "#d8b45a"),
        _line(190, 9.4, 190, 18, "#262626", 1.2),
        _rect(187, 18, 6, 4, "#262626"),
        _person(74, 33, 1.0, "#c96a1e"),            # rescue workers
        _person(90, 33, 1.0, "#1e8a4c"),
        _rect(102, 29, 32, 4, "#fffdf4"),           # stretcher
        _rect(106, 26, 11, 4, "#e8b98a"),
        _circle(66, 32, 2.6, "#d8b45a"),            # tiny hard hat
        _rect(63, 33.6, 6, 1.6, "#d8b45a"),
    ])


def scene_starmind():
    """12 WASHINGTON — sky crowded with satellites, glowing data box."""
    sats = "".join([
        _rect(10 + col * 21, 4 + row * 6, 13, 2.6, "#d8d2c2")
        for row in range(3) for col in range(9)])
    return "".join([
        _rect(0, 0, 200, 36, "#101c33"),            # night sky
        sats,
        _rect(80, 17, 40, 9, "#7fb069"),            # data-centre box
        _rect(80, 17, 40, 2.6, "#a8d89a"),
        _circle(90, 21.5, 1.6, "#14264d"),
        _circle(100, 21.5, 1.6, "#14264d"),
        _circle(110, 21.5, 1.6, "#14264d"),
        _rect(0, 30, 200, 18, "#1d4a6a"),           # Earth below
        _circle(30, 34, 1.8, "#f7e3b0"),
        _circle(60, 36, 1.8, "#f7e3b0"),
        _circle(96, 33, 1.8, "#f7e3b0"),
        _circle(132, 36, 1.8, "#f7e3b0"),
        _circle(164, 34, 1.8, "#f7e3b0"),
        _rect(174, 31, 14, 4, "#5c5540"),           # rooftop
        _poly("177,31 182,25 185,31", "#d8d2c2"),    # tiny telescope
        _line(181, 31, 185, 26, "#d8d2c2", 1.4),
    ])


def scene_shanghai():
    """13 SHANGHAI — skyline, Pearl Tower, green ticker arrow."""
    return "".join([
        _rect(0, 0, 200, 48, "#e8dcc0"),            # hazy sky
        _rect(0, 24, 200, 24, "#3a4a6a"),           # skyline base
        _rect(10, 14, 20, 18, "#2a3a5e"),
        _rect(38, 19, 16, 13, "#2a3a5e"),
        _rect(140, 12, 20, 20, "#2a3a5e"),
        _rect(168, 18, 20, 14, "#2a3a5e"),
        _rect(95, 9, 5, 26, "#5c6a8a"),             # Pearl Tower stem
        _circle(97.5, 9, 8, "#d8b45a"),             # upper sphere
        _circle(97.5, 21, 11, "#d8b45a"),           # lower sphere
        _rect(80, 34, 40, 5, "#14264d"),
        _rect(14, 28, 66, 10, "#fffdf4"),           # ticker board
        _rect(14, 28, 66, 10, "none").replace(
            'fill="none"', 'fill="none" stroke="#14264d" stroke-width="1.6"'),
        _line(18, 36, 32, 32, "#1e8a4c", 2.4),
        _line(32, 32, 50, 34, "#1e8a4c", 2.4),
        _line(50, 34, 76, 30, "#1e8a4c", 2.4),
        _poly("76,30 68,30 76,35", "#1e8a4c"),
        _person(132, 38, 1.0, "#c0392b"),           # cheering traders
        _person(150, 38, 1.0, "#1f5fa8"),
        _rect(174, 28, 9, 8, "#c0392b"),            # tiny red lantern
        _rect(177, 25.5, 3, 2.6, "#d8b45a"),
    ])


SCENE_SVG = {
    1: scene_oman, 2: scene_brussels, 3: scene_cloudone,
    4: scene_gaza, 5: scene_kyiv, 6: scene_islamabad,
    7: scene_ottawa, 8: scene_wellington, 9: scene_juba,
    10: scene_malindi, 11: scene_karachi, 12: scene_starmind,
    13: scene_shanghai,
}
