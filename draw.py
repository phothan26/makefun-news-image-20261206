#!/usr/bin/env python3
"""Build-time renderer for THE WORLD - Sunday 6 December 2026.

Draws the 1024x1024 newspaper front page with Pillow and saves it as
entry.png next to this file. Build time only; the shipped entrypoint
(main.py) only copies this pre-made image. Deterministic: fixed text,
fixed coordinates, no network, no randomness, no timestamps.
"""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024

PAPER = (247, 243, 232)
INK = (26, 26, 26)
RULE = (26, 26, 26)
ACCENT = (178, 34, 34)
MUTED = (90, 84, 72)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_MAST = font("DejaVuSerif-Bold.ttf", 72)
F_DATE = font("DejaVuSans-Bold.ttf", 21)
F_KICK = font("DejaVuSans-Bold.ttf", 17)
F_HEAD = font("DejaVuSerif-Bold.ttf", 24)
F_DECK = font("DejaVuSans.ttf", 16)
F_BRIEF_H = font("DejaVuSans-Bold.ttf", 18)
F_BRIEF = font("DejaVuSans.ttf", 15)
F_FOOT = font("DejaVuSans.ttf", 13)


def wrap(draw, text, fnt, width):
    """Greedy word wrap by pixel width; returns a list of lines."""
    lines = []
    for raw in text.split("\n"):
        words = raw.split()
        cur = ""
        for word in words:
            trial = (cur + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= width or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def scene_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 30, 52))
    # stars
    for sx, sy in [(18, 12), (52, 22), (90, 10), (140, 18), (180, 8),
                   (220, 20), (260, 12), (300, 22), (340, 10), (390, 16),
                   (430, 22), (120, 30), (330, 30)]:
        d.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2],
                  fill=(240, 230, 180))
    # building silhouettes
    for bx, bw, bh in [(0, 70, 46), (78, 52, 62), (140, 84, 40),
                       (232, 60, 58), (300, 66, 44), (374, 56, 66),
                       (438, 28, 52)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(12, 14, 26))
        for wy in range(y + h - bh + 8, y + h - 6, 14):
            for wx in range(x + bx + 8, x + bx + bw - 6, 14):
                d.rectangle([wx, wy, wx + 4, wy + 5], fill=(245, 200, 90))
    # explosion burst
    cx, cy = x + w // 2, y + 34
    pts = []
    import math
    for i in range(16):
        ang = math.pi * i / 8
        r = 30 if i % 2 == 0 else 13
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=(255, 140, 30))
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(255, 220, 90))
    # smoke
    for sx, sy, sr in [(cx - 46, cy + 8, 12), (cx + 48, cy + 6, 13),
                       (cx - 30, cy - 16, 9), (cx + 34, cy - 18, 10)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 118, 112))


def scene_mh370(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(168, 208, 232))
    # clouds
    for cx, cy, cr in [(60, 16, 14), (84, 20, 10), (360, 12, 12),
                       (388, 18, 9), (250, 26, 8)]:
        d.ellipse([x + cx - cr, y + cy - cr // 2, x + cx + cr, y + cy + cr // 2],
                  fill=(255, 255, 255))
    # plane silhouette
    px, py = x + 150, y + 42
    d.polygon([(px, py), (px + 150, py), (px + 168, py + 6), (px + 150, py + 10),
               (px, py + 10)], fill=(40, 48, 60))
    d.polygon([(px + 70, py - 14), (px + 96, py - 14), (px + 88, py), (px + 66, py)],
              fill=(40, 48, 60))
    d.polygon([(px + 60, py + 10), (px + 82, py + 10), (px + 76, py + 20),
               (px + 58, py + 20)], fill=(40, 48, 60))
    d.polygon([(px + 148, py + 2), (px + 168, py + 2), (px + 158, py + 12),
               (px + 146, py + 10)], fill=(40, 48, 60))
    # ocean
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(28, 92, 140))
    for wx in range(6, w, 34):
        d.arc([x + wx, y + h - 30, x + wx + 26, y + h - 12], 180, 360,
              fill=(255, 255, 255), width=2)
    # radar arcs
    rx, ry = x + w - 26, y + h - 8
    for r in (10, 20, 30):
        d.arc([rx - r, ry - r, rx + r, ry + r], 180, 270, fill=(255, 220, 90),
              width=2)
    d.ellipse([rx - 3, ry - 3, rx + 3, ry + 3], fill=(255, 220, 90))


def scene_rome(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 200, 150))
    # sun
    d.ellipse([x + w - 62, y + 8, x + w - 22, y + 48], fill=(245, 190, 70))
    # colosseum wall
    d.rectangle([x + 30, y + 46, x + w - 30, y + h - 6], fill=(196, 150, 104))
    d.rectangle([x + 30, y + 40, x + w - 30, y + 52], fill=(214, 172, 124))
    for i in range(6):
        ax = x + 46 + i * 68
        d.pieslice([ax, y + 54, ax + 44, y + h - 12], 180, 360, fill=(120, 84, 56))
        d.rectangle([ax, y + 66, ax + 44, y + h - 12], fill=(120, 84, 56))
        d.rectangle([ax + 8, y + 60, ax + 36, y + h - 12], fill=(60, 40, 26))
    # two flags on poles
    for fx, stripes in [(x + 14, [(0, 150, 90), (255, 255, 255), (205, 40, 40)]),
                        (x + w - 34, [(0, 85, 165), (255, 255, 255),
                                      (205, 40, 40)])]:
        d.rectangle([fx, y + 4, fx + 3, y + 40], fill=(70, 60, 50))
        for j, col in enumerate(stripes):
            d.rectangle([fx + 3 + j * 9, y + 4, fx + 3 + (j + 1) * 9, y + 22],
                        fill=col)


def scene_wellington(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 110, 96))
    # ballot box
    bx, by = x + w // 2 - 78, y + 30
    d.rectangle([bx, by, bx + 156, by + 50], fill=(22, 52, 46))
    d.rectangle([bx - 8, by - 10, bx + 164, by + 2], fill=(16, 40, 36))
    d.rectangle([bx + 58, by - 6, bx + 98, by - 1], fill=(247, 243, 232))
    # ballot slip going in
    d.polygon([(bx + 66, by - 32), (bx + 90, by - 32), (bx + 92, by - 4),
               (bx + 64, by - 4)], fill=(255, 255, 255))
    d.line([(bx + 70, by - 26), (bx + 86, by - 26)], fill=(26, 26, 26), width=2)
    d.line([(bx + 70, by - 18), (bx + 86, by - 18)], fill=(26, 26, 26), width=2)
    # tick mark
    d.line([(bx + 118, by - 26), (bx + 126, by - 16), (bx + 142, by - 38)],
           fill=(255, 220, 90), width=5)
    # recount papers at the base
    for i, px in enumerate([x + 20, x + 130, x + 300, x + 390]):
        d.rectangle([px, y + h - 16 - i * 2, px + 44, y + h - 6],
                    fill=(255, 255, 255))
        d.line([(px + 6, y + h - 12), (px + 38, y + h - 12)], fill=(26, 26, 26),
               width=1)


def scene_beirut(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(246, 214, 160))
    # skyline
    for bx, bw, bh in [(0, 60, 40), (66, 44, 56), (116, 70, 34),
                       (192, 52, 48), (250, 64, 38), (320, 56, 54),
                       (382, 48, 42), (436, 30, 30)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(150, 110, 78))
    # cedar tree (stacked triangles)
    cx = x + w // 2
    for ty, tw in [(8, 26), (22, 40), (36, 54)]:
        d.polygon([(cx, y + ty), (cx - tw, y + ty + 22), (cx + tw, y + ty + 22)],
                  fill=(34, 120, 60))
    d.rectangle([cx - 4, y + 58, cx + 4, y + 76], fill=(110, 74, 44))
    # sun rays of calm: soft arcs above the skyline
    for r in (56, 72):
        d.arc([cx - r, y - 6, cx + r, y + 2 * r - 6], 180, 360,
              fill=(245, 190, 70), width=3)


def scene_sydney(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 200, 235))
    # harbour water
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(24, 96, 150))
    for wx in range(10, w, 40):
        d.arc([x + wx, y + h - 18, x + wx + 28, y + h - 4], 180, 360,
              fill=(255, 255, 255), width=2)
    # opera house sails
    d.polygon([(x + 26, y + h - 22), (x + 26, y + 30), (x + 108, y + h - 22)],
              fill=(255, 255, 255))
    d.polygon([(x + 92, y + h - 22), (x + 128, y + 14), (x + 196, y + h - 22)],
              fill=(240, 240, 235))
    d.polygon([(x + 176, y + h - 22), (x + 196, y + 40), (x + 258, y + h - 22)],
              fill=(255, 255, 255))
    # phone with ban mark
    px, py = x + w - 108, y + 12
    d.rounded_rectangle([px, py, px + 64, py + 66], radius=8, fill=(30, 34, 40))
    d.rectangle([px + 6, py + 8, px + 58, py + 52], fill=(90, 170, 230))
    d.ellipse([px + 26, py + 56, px + 38, py + 62], fill=(200, 200, 200))
    d.ellipse([px + 4, py + 2, px + 60, py + 66], outline=(205, 40, 40), width=6)
    d.line([(px + 14, py + 56), (px + 50, py + 12)], fill=(205, 40, 40), width=6)


SCENES = [scene_gaza, scene_mh370, scene_rome,
          scene_wellington, scene_beirut, scene_sydney]

PANELS = [
    ("GAZA", "HAMAS MILITARY CHIEF KILLED",
     "Israel says it killed Nafez Sbeih, head of the armed wing, in an "
     "overnight strike."),
    ("MH370", "SEARCH RESUMES AFTER 12 YEARS",
     "The hunt for the missing Malaysia Airlines jet restarts, victims' "
     "families say."),
    ("ROME", "MELONI MEETS LE PEN",
     "The Italian PM and the French far-right leader talk in Rome after "
     "years of strain."),
    ("WELLINGTON", "LABOUR WINS RECOUNT",
     "A second recount hands Labour a win, a blow to Luxon's bid to form a "
     "government."),
    ("BEIRUT", "AOUN URGES CALM",
     "Lebanon's president calls for de-escalation after protests injure "
     "80-plus troops."),
    ("SYDNEY", "UNDER-16 SOCIAL BAN BITES",
     "Australia's new ban has already affected 1.5 million accounts."),
]

BRIEFS = [
    "Hormuz: five tankers on fire, Iran says; US F-16 down, pilot rescued.",
    "Gambia votes with marbles; Barrow seeks a third term, results due today.",
    "Fort Hood gunman Nidal Hasan executed by firing squad \u2014 first US "
    "military execution since 1961.",
    "Reko Diq mine attack in Pakistan: eight hostages killed.",
    "Fujian tunnel fire kills 26.",
    "Eisenkot faces Sunday deadline to form an Israeli government.",
    "India: RBI raises repo rate to 6%; mehndi joins UNESCO heritage list.",
    "Sport: Hadjar takes maiden F1 pole at Abu Dhabi finale; Canada women "
    "win the CONCACAF crown 3\u20131 over Jamaica.",
]


def draw_panel(d, box, kicker, headline, deck, scene):
    x, y, w, h = box
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    scene_h = 84
    scene(d, x + 2, y + 2, w - 4, scene_h)
    d.line([x, y + scene_h + 2, x + w, y + scene_h + 2], fill=INK, width=2)
    ty = y + scene_h + 12
    d.text((x + 12, ty), kicker, font=F_KICK, fill=ACCENT)
    ty += 22
    for line in wrap(d, headline, F_HEAD, w - 24):
        d.text((x + 12, ty), line, font=F_HEAD, fill=INK)
        ty += 27
    ty += 3
    for line in wrap(d, deck, F_DECK, w - 24):
        d.text((x + 12, ty), line, font=F_DECK, fill=MUTED)
        ty += 19


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    title = "THE WORLD"
    tw = d.textlength(title, font=F_MAST)
    d.text(((W - tw) / 2, 10), title, font=F_MAST, fill=INK)
    d.line([26, 100, W - 26, 100], fill=RULE, width=2)
    date = "SUNDAY 6 DECEMBER 2026"
    dw = d.textlength(date, font=F_DATE)
    d.text(((W - dw) / 2, 106), date, font=F_DATE, fill=INK)
    d.line([26, 134, W - 26, 134], fill=RULE, width=3)

    # 2 x 3 panel grid
    gx, gy = 26, 146
    pw, ph = 466, 216
    gap_x, gap_y = 20, 12
    for i, (kicker, headline, deck) in enumerate(PANELS):
        row, col = divmod(i, 2)
        box = (gx + col * (pw + gap_x), gy + row * (ph + gap_y), pw, ph)
        draw_panel(d, box, kicker, headline, deck, SCENES[i])

    # IN BRIEF strip
    by = 146 + 3 * ph + 2 * gap_y + 8
    d.line([26, by, W - 26, by], fill=RULE, width=3)
    d.text((26, by + 8), "IN BRIEF", font=F_BRIEF_H, fill=INK)
    col_w = 472
    for i, item in enumerate(BRIEFS):
        col, row = divmod(i, 4)
        ix = 26 + col * (col_w + 20)
        iy = by + 34 + row * 30
        d.text((ix, iy), "\u2022", font=F_BRIEF, fill=ACCENT)
        lines = wrap(d, item, F_BRIEF, col_w - 18)
        ly = iy
        for line in lines[:2]:
            d.text((ix + 16, ly), line, font=F_BRIEF, fill=INK)
            ly += 17

    # footer
    fy = H - 22
    d.line([26, fy - 10, W - 26, fy - 10], fill=RULE, width=1)
    foot = "Made for the make.fun news-image-20261206 bounty \u00b7 THE WORLD"
    fw = d.textlength(foot, font=F_FOOT)
    d.text(((W - fw) / 2, fy), foot, font=F_FOOT, fill=MUTED)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
