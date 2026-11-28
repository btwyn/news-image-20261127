#!/usr/bin/env python3
"""Build the 1024x1024 news infographic for 27 November 2026.

Run: python3 build_image.py   -> writes entry.png next to this file.
Deterministic: fixed strings, fixed layout, no network, no time, no randomness.
The graded program (main.py) only copies the finished entry.png to
/output/entry.png using the standard library.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (247, 246, 242)
INK = (17, 24, 39)
MUTED = (71, 85, 105)
HEADER = (15, 23, 42)
ACCENT = (185, 28, 28)
CARD = (255, 255, 255)
BORDER = (226, 232, 240)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap by pixel width."""
    lines = []
    for word in text.split(" "):
        if not lines:
            lines.append(word)
            continue
        trial = lines[-1] + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            lines[-1] = trial
        else:
            lines.append(word)
    return lines


STORIES = [
    ("EUROPE", (30, 64, 175),
     "EU leaders leave Ukraine loan undecided",
     "24 of 27 back a \u20ac45bn loan for 2027, but no deal on funding or the 2028\u201334 budget. Talks resume 17\u201318 Dec."),
    ("RUSSIA", (153, 27, 27),
     "Russia approves $609bn defence budget",
     "Parliament passes 2027\u201329 military spending \u2014 $209bn in 2027, 35% of all state spending, a post-Soviet record."),
    ("MIDDLE EAST", (146, 64, 14),
     "Houthis hit Saudi Aramco refinery",
     "A strike on the Jazan refinery kills one worker. Tanker tensions in the Strait of Hormuz push Brent crude to about $98 a barrel."),
    ("UKRAINE WAR", (5, 122, 85),
     "Russia fires 155 drones at Ukraine",
     "Air defences down 110 overnight; strikes hit 27 sites and kill one person in Zaporizhzhia. Estonia scrambles NATO jets."),
    ("GAZA", (107, 33, 168),
     "Israeli strikes kill 10 in Gaza",
     "Hospital officials say 10 Palestinians were killed on Thursday, including a senior Hamas official in Deir al-Balah."),
    ("NEW ZEALAND", (8, 145, 178),
     "New Zealand left with a hung parliament",
     "Final count: the ruling coalition holds 65 of 130 seats \u2014 one short of a majority \u2014 and must cut a deal to stay in power."),
]


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Header
    d.rectangle([0, 0, W, 148], fill=HEADER)
    d.rectangle([0, 148, W, 154], fill=ACCENT)
    f_title = font(FONT_BOLD, 52)
    f_sub = font(FONT_REG, 26)
    d.text((36, 26), "THE WORLD TODAY", font=f_title, fill=(255, 255, 255))
    d.text((36, 96), "Friday 27 November 2026  \u00b7  The day's world news in one image",
           font=f_sub, fill=(203, 213, 225))

    # Cards: 2 columns x 3 rows
    margin, gap = 28, 20
    cw = (W - 2 * margin - gap) // 2
    ch = 218
    top = 178
    f_tag = font(FONT_BOLD, 20)
    f_head = font(FONT_BOLD, 27)
    f_body = font(FONT_REG, 20)
    for i, (tag, colour, head, body) in enumerate(STORIES):
        x = margin + (i % 2) * (cw + gap)
        y = top + (i // 2) * (ch + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=14, fill=CARD,
                            outline=BORDER, width=2)
        d.rounded_rectangle([x, y, x + 10, y + ch], radius=5, fill=colour)
        tx = x + 26
        d.text((tx, y + 16), tag, font=f_tag, fill=colour)
        lines = []
        for ln in wrap(d, head, f_head, cw - 52):
            lines.append(ln)
        yy = y + 48
        for ln in lines[:2]:
            d.text((tx, yy), ln, font=f_head, fill=INK)
            yy += 34
        blines = []
        for ln in wrap(d, body, f_body, cw - 52):
            blines.append(ln)
        yy += 6
        for ln in blines[:3]:
            d.text((tx, yy), ln, font=f_body, fill=MUTED)
            yy += 26

    # Footer strip
    fy = top + 3 * ch + 2 * gap + 14
    d.rounded_rectangle([margin, fy, W - margin, fy + 96], radius=12,
                        fill=(15, 23, 42))
    f_foot = font(FONT_REG, 20)
    f_foot_b = font(FONT_BOLD, 20)
    d.text((margin + 20, fy + 14), "ALSO ON 27 NOV:",
           font=f_foot_b, fill=(250, 204, 21))
    d.text((margin + 20, fy + 44),
           "Spain votes in a snap election on Sunday  \u00b7  Congo Ebola outbreak",
           font=f_foot, fill=(226, 232, 240))
    d.text((margin + 20, fy + 70),
           "passes 12,000 cases  \u00b7  Thanksgiving storms cut power across the US",
           font=f_foot, fill=(226, 232, 240))
    d.text((margin, H - 26),
           "Sources: Kyiv Post / ANI, Reuters, Moneycontrol, AP reporting, 27 Nov 2026. Text infographic drawn by program; no photos.",
           font=font(FONT_REG, 14), fill=(100, 116, 139))

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
