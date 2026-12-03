#!/usr/bin/env python3
"""Render the 3 December 2026 world-news poster (1024x1024 PNG).

A one-page newspaper front page: masthead with the date, three lead
stories, three cards, and a region-grouped grid of short headlines.
All stories were first reported on Thursday 3 December 2026 (morning
wires) or are the week's major continuing stories carried that morning.
Drawn with PIL from the bundled DejaVu / Playfair / Inter fonts.
"""

import hashlib
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")
OUT = os.path.join(HERE, "output", "entry.png")

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (25, 25, 25)
NAVY = (22, 38, 74)
RED = (163, 30, 34)
MUTED = (90, 86, 74)
RULE = (201, 191, 166)
CARD = (255, 255, 255)
CARD_EDGE = (216, 208, 188)

LEADS = [
    (
        "CHINA · NORTH KOREA",
        "Kim in Beijing for first state visit since 1982",
        "North Korea's leader tells Xi closer ties are Pyongyang's top "
        "strategic task, as tensions over Russia and Trump shadow the alliance.",
    ),
    (
        "UKRAINE · NATO",
        "Russia faltering on the front lines, NATO says",
        "Moscow pushes the war into Ukrainian cities as Kyiv's troops "
        "retake 875 sq km and 37 communities.",
    ),
    (
        "SAUDI ARABIA",
        "Loud boom heard in Riyadh; smoke over the centre",
        "Blast rattles the Olaya district and sends in emergency crews. "
        "Officials have yet to explain the cause.",
    ),
]

CARDS = [
    (
        "UNITED NATIONS · LEBANON",
        "UN: Israel may have broken the law in Lebanon",
        "Investigators say Israeli forces possibly violated "
        "international law.",
    ),
    (
        "EUROPE · RUSSIA",
        "EU boards a shadow-fleet ship in the Gulf",
        "European forces stop a Russian shadow-fleet vessel in the "
        "Gulf of Oman.",
    ),
    (
        "GERMANY",
        "Berlin plans a \u20ac6.7bn shield in space",
        "A $7bn defence package aims to deter hostile acts in orbit, "
        "papers show.",
    ),
]

GRID = [
    ("ASIA & PACIFIC", [
        "Nvidia chief grilled in Congress over AI chips reaching China",
        "Taiwan: China's patrols off east coast break global rules",
        "PNG project businessman penalised by Chinese courts over bad loans",
        "Indian markets fall as crude rises and RBI decision looms",
    ]),
    ("MIDDLE EAST", [
        "Israel demolishes six settler outposts in rare West Bank crackdown",
        "Two MSF staff killed in Israeli strike on Gaza clinic",
        "Hezbollah supporters protest in Beirut for a second night",
        "Eisenkot's path to ousting Netanyahu narrows",
        "Trump clears Syria for US military assistance",
        "US Treasury blocks UAE branches of Pakistan bank over Iran deals",
    ]),
    ("EUROPE", [
        "Rubio warns Ukraine war spillover poses 'unimaginable' dangers",
        "Kyiv pleads for air defences as 60 Patriots await approval",
        "Russian drone kills orchestra musician; Kyiv opera halts shows",
        "Latvia tightens Russia border checks, keeps frontier open",
        "Nobel Peace Prize chief denied new term before ceremony",
        "Chile fines French runners $50,000 for damaging ancient art",
        "Slovakia evacuates 500 Roma after fire kills three children",
        "Ceuta chief named full member of EU regional committee",
    ]),
    ("AMERICAS", [
        "Epstein estate's $35m settlement with accusers approved",
        "Fort Hood gunman faces execution Thursday as court clears way",
        "Pacific storms flood Tijuana and batter Los Angeles area",
        "Mexico lawmakers camp inside electoral body; protests planned",
        "Paraguay ex-first lady charged over collapsed lender",
        "Gambia's Barrow vows term limits if re-elected",
        "Brazil: Lula likely to keep Vieira as foreign minister",
    ]),
    ("AFRICA & THE WORLD", [
        "UAE quits Sudan peace group as efforts to end war falter",
        "Senegal asks TikTok to remove migrant-boat videos",
        "41 elephants die in Botswana reserve; water blamed",
    ]),
]


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines fitting max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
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


def text_block(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def main():
    total = len(LEADS) + len(CARDS) + sum(len(items) for _, items in GRID)
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    f_mast = font("PlayfairDisplay.ttf", 62)
    f_date = font("DejaVuSans-Bold.ttf", 21)
    f_count = font("DejaVuSans-Bold.ttf", 21)
    f_kick = font("Inter.ttf", 14)
    f_lead = font("DejaVuSerif-Bold.ttf", 30)
    f_deck = font("DejaVuSans.ttf", 16)
    f_card = font("DejaVuSans-Bold.ttf", 18)
    f_cdeck = font("DejaVuSans.ttf", 14)
    f_region = font("DejaVuSans-Bold.ttf", 13)
    f_grid = font("DejaVuSans.ttf", 15)
    f_foot = font("Inter.ttf", 13)

    # --- masthead: navy band with the paper's name ---
    draw.rectangle([0, 0, W, 96], fill=NAVY)
    title = "THE WORLD"
    tw = draw.textlength(title, font=f_mast)
    draw.text(((W - tw) / 2, 12), title, font=f_mast, fill=(255, 255, 255))
    draw.rectangle([0, 96, W, 100], fill=RED)

    # --- date strip: the day this page sums up, and the story count ---
    draw.text((24, 112), "THURSDAY, 3 DECEMBER 2026", font=f_date, fill=INK)
    count = "%d STORIES" % total
    cw = draw.textlength(count, font=f_count)
    draw.text((W - 24 - cw, 112), count, font=f_count, fill=RED)
    draw.line([24, 142, W - 24, 142], fill=RULE, width=1)

    # --- lead 1: full width ---
    y = 154
    kick, head, deck = LEADS[0]
    draw.text((24, y), kick, font=f_kick, fill=RED)
    y += 22
    y = text_block(draw, 24, y, wrap(draw, head, f_lead, W - 48),
                   f_lead, INK, 36)
    y = text_block(draw, 24, y + 4, wrap(draw, deck, f_deck, W - 48),
                   f_deck, MUTED, 21)
    y += 8
    draw.line([24, y, W - 24, y], fill=RULE, width=1)
    y += 12

    # --- leads 2 and 3: side by side ---
    col_w = (W - 48 - 24) // 2
    top = y
    max_y = top
    for i, (kick, head, deck) in enumerate(LEADS[1:]):
        x = 24 + i * (col_w + 24)
        yy = top
        draw.text((x, yy), kick, font=f_kick, fill=RED)
        yy += 22
        yy = text_block(draw, x, yy, wrap(draw, head, f_lead, col_w),
                        f_lead, INK, 34)
        yy = text_block(draw, x, yy + 4, wrap(draw, deck, f_deck, col_w),
                        f_deck, MUTED, 20)
        max_y = max(max_y, yy)
    y = max_y + 10
    draw.line([24, y, W - 24, y], fill=RULE, width=1)
    y += 12

    # --- three cards ---
    card_w = (W - 48 - 2 * 12) // 3
    card_h = 118
    for i, (kick, head, deck) in enumerate(CARDS):
        x = 24 + i * (card_w + 12)
        draw.rectangle([x, y, x + card_w, y + card_h], fill=CARD,
                       outline=CARD_EDGE, width=1)
        draw.rectangle([x, y, x + card_w, y + 4], fill=NAVY)
        yy = y + 12
        draw.text((x + 12, yy), kick, font=f_kick, fill=RED)
        yy += 20
        yy = text_block(draw, x + 12, yy,
                        wrap(draw, head, f_card, card_w - 24),
                        f_card, INK, 22)
        text_block(draw, x + 12, yy + 2,
                   wrap(draw, deck, f_cdeck, card_w - 24),
                   f_cdeck, MUTED, 18)
    y += card_h + 10
    draw.line([24, y, W - 24, y], fill=RULE, width=1)
    y += 8

    # --- headline grid: flat flow across three columns, region headers
    # stay with at least one of their items; nothing may pass the footer.
    grid_top = y
    grid_bottom = H - 34
    cols = [24, 24 + 320 + 16, 24 + 2 * (320 + 16)]
    col_w = 320
    col = 0
    cy = grid_top
    bottoms = [grid_top, grid_top, grid_top]
    stream = []
    for region, items in GRID:
        stream.append(("h", region))
        for item in items:
            stream.append(("i", item))
    for kind, text in stream:
        if kind == "h":
            first = GRID[[r for r, _ in GRID].index(text)][1][0]
            need = 18 + 18 * len(wrap(draw, first, f_grid, col_w - 14)) + 3
            if cy + need > grid_bottom and col < 2:
                bottoms[col] = cy
                col += 1
                cy = grid_top
            draw.text((cols[col], cy), text, font=f_region, fill=RED)
            cy += 18
        else:
            lines = wrap(draw, text, f_grid, col_w - 14)
            need = 18 * len(lines) + 2
            if cy + need > grid_bottom and col < 2:
                bottoms[col] = cy
                col += 1
                cy = grid_top
            draw.text((cols[col], cy), "\u2022", font=f_grid, fill=RED)
            cy = text_block(draw, cols[col] + 14, cy, lines,
                            f_grid, INK, 18)
            cy += 2
    bottoms[col] = cy
    print("grid bottoms", bottoms, "limit", grid_bottom)
    if max(bottoms) > grid_bottom:
        raise SystemExit("grid overflow: %s > %s" % (max(bottoms), grid_bottom))

    # --- footer ---
    draw.line([24, H - 30, W - 24, H - 30], fill=RULE, width=1)
    foot = "ALL STORIES FIRST REPORTED THURSDAY 3 DECEMBER 2026"
    fw = draw.textlength(foot, font=f_foot)
    draw.text(((W - fw) / 2, H - 24), foot, font=f_foot, fill=MUTED)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)
    size = os.path.getsize(OUT)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    print("wrote", OUT)
    print("size", img.size, "bytes", size, "sha256", digest)
    print("stories", total)


if __name__ == "__main__":
    main()
