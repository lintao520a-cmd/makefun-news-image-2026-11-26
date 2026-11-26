#!/usr/bin/env python3
"""Build the two make.fun news-image entries (25 and 26 Nov 2026).

Renders a newspaper front page (1024x1024 PNG) with Pillow from the
verified headlines of each day. The sandbox entry program (main.py) only
copies the finished PNG: the bounty runs with no network and must be
deterministic, so the image is rendered here, at build time, and embedded
in main.py as base64.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")

W = H = 1024
M = 34  # margin
PAPER = (250, 246, 238)
INK = (18, 18, 18)
NAVY = (16, 36, 62)
RED = (185, 28, 28)
GRAY = (85, 85, 85)
TAG_COLORS = {
    "MIDDLE EAST": (185, 28, 28),
    "UNITED STATES": (29, 78, 216),
    "ASIA": (4, 120, 87),
    "EUROPE": (124, 58, 237),
    "TECH": (14, 116, 144),
    "WORLD": (180, 83, 9),
    "AFRICA": (146, 64, 14),
    "TOP STORY": (185, 28, 28),
}


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill, lh, max_lines=None):
    lines = wrap(draw, text, fnt, max_w)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def render(data, path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    cw = W - 2 * M  # 956

    # ---- masthead ----
    d.rectangle([M, 28, W - M, 116], fill=NAVY)
    d.text((M + 22, 54), "THE WORLD IN ONE DAY",
           font=font(SERIF_B, 34), fill=(255, 255, 255))
    right = data["weekday"] + ", " + data["date"]
    rw = d.textlength(right, font=font(SANS_B, 18))
    d.text((W - M - 22 - rw, 64), right, font=font(SANS_B, 18),
           fill=(255, 255, 255))
    d.rectangle([M, 124, W - M, 128], fill=RED)

    # ---- lead story ----
    y = 146
    tag = "TOP STORY  ·  " + data["lead"]["tag"]
    d.text((M, y), tag, font=font(SANS_B, 20), fill=RED)
    y += 30
    y = draw_wrapped(d, M, y, data["lead"]["headline"],
                     font(SANS_B, 40), cw, INK, 48, max_lines=3)
    y += 8
    y = draw_wrapped(d, M, y, data["lead"]["summary"],
                     font(SANS, 21), cw, (55, 55, 55), 28, max_lines=2)

    # ---- divider ----
    d.line([(M, 392), (W - M, 392)], fill=(180, 175, 165), width=2)

    # ---- story grid: 2 cols x 3 rows ----
    col_w = (cw - 24) // 2
    row_h = 160
    gx, gy = M, 408
    for i, s in enumerate(data["stories"]):
        col, row = i % 2, i // 2
        x = gx + col * (col_w + 24)
        yy = gy + row * (row_h + 12)
        d.text((x, yy), s["tag"], font=font(SANS_B, 16),
               fill=TAG_COLORS.get(s["tag"], RED))
        yy += 24
        yy = draw_wrapped(d, x, yy, s["headline"], font(SANS_B, 22),
                          col_w, INK, 27, max_lines=3)
        yy += 5
        draw_wrapped(d, x, yy, s["summary"], font(SANS, 17),
                     col_w, (70, 70, 70), 22, max_lines=2)

    # ---- bottom strip ----
    d.line([(M, 924), (W - M, 924)], fill=(180, 175, 165), width=2)
    d.text((M, 936), "ALSO IN THE NEWS", font=font(SANS_B, 15), fill=RED)
    draw_wrapped(d, M, 956, data["strip"], font(SANS, 15), cw,
                 (70, 70, 70), 19, max_lines=2)

    # ---- footer ----
    d.line([(M, 998), (W - M, 998)], fill=(180, 175, 165), width=1)
    d.text((M, 1004), data["sources"], font=font(SANS, 13), fill=GRAY)

    img.save(path, "PNG", optimize=True)
    print(path, img.size, os.path.getsize(path), "bytes")


NOV25 = {
    "weekday": "WEDNESDAY",
    "date": "25 NOVEMBER 2026",
    "lead": {
        "tag": "MIDDLE EAST",
        "headline": "Houthi strike hits Riyadh's tallest tower a second time",
        "summary": "Eleven people are injured in the second attack in under a week "
                   "on the Saudi capital's financial-district landmark.",
    },
    "stories": [
        {"tag": "MIDDLE EAST",
         "headline": "Israeli strike in Gaza kills Hamas security chief",
         "summary": "The Hamas security chief, his wife and teenage daughters are "
                    "killed in an air strike on Gaza City."},
        {"tag": "UNITED STATES",
         "headline": "Unclassified CIA system breached",
         "summary": "An unclassified CIA network is breached in the latest "
                    "US cybersecurity incident."},
        {"tag": "TECH",
         "headline": "Huawei convicted by US jury",
         "summary": "The Chinese tech giant is found guilty of Iran sanctions "
                    "breaches, theft and espionage."},
        {"tag": "UNITED STATES",
         "headline": "Trump awards Giuliani top civilian honour",
         "summary": "Rudy Giuliani receives the Medal of Freedom, the highest "
                    "US civilian honour."},
        {"tag": "WORLD",
         "headline": "Fuel-truck blaze kills at least 30 near Cairo",
         "summary": "A tanker overturns and catches fire by the Warraq tunnel in "
                    "Giza; at least 30 people die."},
        {"tag": "UNITED STATES",
         "headline": "Thanksgiving parade postponed as storm nears New York",
         "summary": "Macy's Thanksgiving Day Parade is postponed as New York "
                    "braces for a huge storm."},
    ],
    "strip": "Nvidia's Huang says he is in therapy as comeback rally fades  ·  "
             "China launches Shenzhou-24 with Pakistan's first astronaut  ·  "
             "US proposes new tariffs on 14 countries",
    "sources": "Sources: Reuters  ·  South China Morning Post  ·  Associated Press  ·  "
               "Agence France-Presse",
}

NOV26 = {
    "weekday": "THURSDAY",
    "date": "26 NOVEMBER 2026",
    "lead": {
        "tag": "UNITED STATES",
        "headline": "New York postpones Thanksgiving parade as major storm hits",
        "summary": "Macy's Thanksgiving Day Parade is called off as a major storm "
                   "lashes New York, and travellers face long airport lines.",
    },
    "stories": [
        {"tag": "ASIA",
         "headline": "Kim calls for wider use of tactical nuclear weapons",
         "summary": "North Korea's Kim Jong Un urges a diversified deployment of "
                    "tactical nuclear weapons."},
        {"tag": "EUROPE",
         "headline": "Ukraine says it struck a major Russian air base",
         "summary": "Kyiv says the strike damaged five planes; Poland plans a "
                    "no-fly zone on its eastern border."},
        {"tag": "AFRICA",
         "headline": "South African court rules Ramaphosa report unlawful",
         "summary": "A court rules the impeachment report against President "
                    "Ramaphosa unlawful."},
        {"tag": "ASIA",
         "headline": "China investigates Politburo member Chen Jining",
         "summary": "China opens an investigation into Politburo member and "
                    "Shanghai party chief Chen Jining."},
        {"tag": "EUROPE",
         "headline": "Record migrant arrival in Canary Islands",
         "summary": "Nearly 2,000 migrants reach Spain's Canary Islands in a "
                    "record single-day arrival."},
        {"tag": "WORLD",
         "headline": "NATO boosts air watch on eastern flank",
         "summary": "NATO steps up air surveillance after a missile crash; tankers "
                    "are hit by blasts in the Strait of Hormuz."},
    ],
    "strip": "Duran Duran guitarist Andy Taylor dies at 65  ·  WHO chief urges end "
             "to US fuel blockade on Cuba  ·  Trump seeks to speed up federal executions",
    "sources": "Sources: Reuters  ·  South China Morning Post  ·  Associated Press  ·  "
               "Agence France-Presse  ·  News as of the morning of 26 November 2026",
}

if __name__ == "__main__":
    render(NOV25, os.path.join(OUT, "entry-20261125.png"))
    render(NOV26, os.path.join(OUT, "entry-20261126.png"))
