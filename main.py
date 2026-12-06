"""Render the Sunday 6 December 2026 front page.

Pure stdlib + Pillow, no network, no clock, no randomness: running this
twice writes identical bytes. Entry point: python3 main.py, output goes to
MAKEFUN_OUTPUT_DIR (default /output) as entry.png, 1024x1024.
"""
import os

from PIL import Image, ImageDraw, ImageFont

from art import draw_map, draw_scene
from stories import ADD, MAIN, NUMBERS, REGIONS, TIMELINE

W, H = 1024, 1024
NAVY = 20, 38, 74
RED = 192, 39, 43
GOLD = 212, 175, 55
PAPER = 255, 250, 238
INK = 20, 20, 20
GREY = 90, 90, 90
EDGE = 205, 205, 205
BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
PLAIN = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
TAG_FILL = {
    "OFFICIAL": (20, 110, 60),
    "CONFIRMED": (20, 80, 160),
    "REPORTED": (180, 120, 20),
    "CLAIM": (180, 40, 40),
}


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(txt, font, px):
    out, cur = [], ""
    for word in txt.split():
        nxt = (cur + " " + word).strip()
        if font.getlength(nxt) <= px:
            cur = nxt
        else:
            out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def cut(txt, font, px):
    if font.getlength(txt) <= px:
        return txt
    while txt and font.getlength(txt + "…") > px:
        txt = txt[:-1]
    return txt.rstrip(" ·-") + "…"


def badge(d, x, y, label):
    f = F(BOLD, 9)
    tw = f.getlength(label) + 8
    d.rounded_rectangle((x, y, x + tw, y + 13), 3, fill=TAG_FILL[label])
    d.text((x + 4, y + 2), label, font=f, fill=(255, 255, 255))
    return tw


def tag_w(label):
    return F(BOLD, 9).getlength(label) + 8


def masthead(d):
    d.rectangle((0, 0, W, 64), fill=NAVY)
    d.text((16, 8), "THE WORLD TODAY", font=F(SERIF, 38),
           fill=(255, 255, 255))
    d.text((16, 46), "Sunday, 6 December 2026", font=F(BOLD, 15), fill=GOLD)
    d.text((W - 16, 14), "40 STORIES", font=F(BOLD, 20),
           fill=(255, 255, 255), anchor="ra")
    d.text((W - 16, 40), "FROM AROUND THE WORLD", font=F(BOLD, 11),
           fill=(180, 200, 230), anchor="ra")


def strip(d):
    total = len(MAIN) + len(ADD)
    fields = {s[2] for s in MAIN} | {s[2] for s in ADD}
    d.rectangle((0, 64, W, 90), fill=RED)
    d.text((W // 2, 77),
           "%d STORIES  •  %d REGIONS  •  %d FIELDS"
           % (total, len(REGIONS), len(fields)),
           font=F(BOLD, 17), fill=(255, 255, 255), anchor="mm")


def hero(d):
    n, region, field, level, head, summ, chip, src, art = MAIN[0]
    d.rectangle((8, 96, W - 8, 230), fill=(255, 255, 255), outline=EDGE)
    draw_scene(d, art, 16, 104, 300, 118)
    d.text((330, 104), "#1  " + region + "  •  " + field,
           font=F(BOLD, 12), fill=RED)
    for i, ln in enumerate(wrap(head, F(BOLD, 22), 660)[:2]):
        d.text((330, 122 + i * 26), ln, font=F(BOLD, 22), fill=INK)
    for i, ln in enumerate(wrap(summ, F(PLAIN, 13), 660)[:2]):
        d.text((330, 176 + i * 17), ln, font=F(PLAIN, 13), fill=(50, 50, 50))
    d.text((330, 214), "Source: " + src, font=F(BOLD, 11), fill=GREY)
    d.text((560, 214), chip, font=F(BOLD, 11), fill=NAVY)
    badge(d, W - 16 - tag_w(level), 104, level)


def card(d, story, x, y, w, h):
    n, region, field, level, head, summ, chip, src, art = story
    d.rectangle((x, y, x + w, y + h), fill=(255, 255, 255), outline=EDGE)
    draw_scene(d, art, x + 6, y + 6, 62, h - 12)
    d.text((x + 74, y + 4), "#%d  %s" % (n, region),
           font=F(BOLD, 10), fill=RED)
    for i, ln in enumerate(wrap(head, F(BOLD, 12), w - 80)[:2]):
        d.text((x + 74, y + 18 + i * 12), ln, font=F(BOLD, 12), fill=INK)
    for i, ln in enumerate(wrap(summ, F(PLAIN, 10), w - 80)[:2]):
        d.text((x + 74, y + 44 + i * 11), ln, font=F(PLAIN, 10),
               fill=(60, 60, 60))
    d.text((x + 74, y + h - 12), src, font=F(BOLD, 9), fill=GREY)
    d.text((x + w - 6, y + h - 12), cut(chip, F(BOLD, 9), w - 170),
           font=F(BOLD, 9), fill=NAVY, anchor="ra")
    badge(d, x + w - 4 - tag_w(level), y + 4, level)


def cards(d):
    for i, story in enumerate(MAIN[1:]):
        row, col = divmod(i, 3)
        card(d, story, 8 + col * 338, 238 + row * 82, 332, 78)


def also_on(d):
    d.rectangle((0, 566, W, 588), fill=NAVY)
    d.text((12, 577), "ALSO ON SUNDAY 6 DECEMBER  —  #14–#40",
           font=F(BOLD, 13), fill=(255, 255, 255), anchor="lm")
    for col in range(3):
        x = 8 + col * 338
        for row in range(9):
            n, region, field, title, src, level, chip = ADD[col * 9 + row]
            yy = 592 + row * 22
            d.text((x, yy), cut("#%d %s" % (n, title), F(BOLD, 10), 330),
                   font=F(BOLD, 10), fill=INK)
            d.text((x, yy + 11),
                   cut("%s · %s · %s" % (src, level, chip), F(PLAIN, 9), 330),
                   font=F(PLAIN, 9), fill=GREY)


def numbers(d):
    d.rectangle((0, 792, W, 862), fill=NAVY)
    d.text((12, 800), "THE DAY IN NUMBERS", font=F(BOLD, 13), fill=GOLD)
    for i, (value, label) in enumerate(NUMBERS):
        x = 12 + i * 145
        d.text((x, 818), value, font=F(BOLD, 16), fill=(255, 255, 255))
        for j, ln in enumerate(wrap(label, F(PLAIN, 9), 138)[:2]):
            d.text((x, 840 + j * 11), ln, font=F(PLAIN, 9),
                   fill=(180, 200, 230))


def timeline(d):
    d.rectangle((0, 862, W, 902), fill=(240, 240, 235))
    d.text((12, 874), "SUNDAY IN UTC", font=F(BOLD, 12), fill=NAVY)
    d.line([(180, 882), (W - 12, 882)], fill=NAVY, width=2)
    count = len(TIMELINE)
    for i, (when, what) in enumerate(TIMELINE):
        xx = 190 + i * (W - 260) // (count - 1)
        d.ellipse((xx - 4, 878, xx + 4, 886), fill=RED)
        d.text((xx, 872), when, font=F(BOLD, 9), fill=NAVY, anchor="mb")
        d.text((xx, 888), what, font=F(PLAIN, 8), fill=(60, 60, 60),
               anchor="mt")


def datebox(d, x, y, w, h):
    d.rectangle((x, y, x + w, y + h), fill=(255, 235, 235), outline=RED)
    d.text((x + 8, y + 6), "DATE CHECK", font=F(BOLD, 13), fill=RED)
    note = ("Every story here happened or was first reported on Sunday "
            "6 December 2026. Stories from other dates were excluded — "
            "see the audit list.")
    for i, ln in enumerate(wrap(note, F(PLAIN, 10), w - 16)):
        d.text((x + 8, y + 24 + i * 13), ln, font=F(PLAIN, 10), fill=INK)
    d.text((x + 8, y + 54),
           "HOW SURE:  OFFICIAL  •  CONFIRMED  •  REPORTED  •  CLAIM",
           font=F(BOLD, 10), fill=NAVY)
    regions = "  ".join("%s %d" % (r, c) for r, c in REGIONS)
    for i, ln in enumerate(wrap(regions, F(BOLD, 10), w - 16)):
        d.text((x + 8, y + 70 + i * 12), ln, font=F(BOLD, 10),
               fill=(60, 60, 60))


def bottom(d):
    d.rectangle((8, 902, 480, 1008), fill=(235, 242, 245), outline=EDGE)
    d.text((16, 906), "WHERE IT HAPPENED — 13 MAIN STORIES",
           font=F(BOLD, 11), fill=NAVY)
    draw_map(d, 16, 922, 456, 80)
    datebox(d, 492, 902, 524, 106)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    strip(d)
    hero(d)
    cards(d)
    also_on(d)
    numbers(d)
    timeline(d)
    bottom(d)
    footer = ("Sources: Formula 1 · Kyiv Independent · TRT World · NBC "
              "Sports · Chess.com · Flashscore · Golfweek · NFL · Bureau "
              "of Meteorology · MLS · IJF · Formula 2 · FIA · Sportradar · "
              "HLTV · FIS · LiveScore · Sky Sports · Bolavip · Cricinfo · "
              "A-League · NBL · PWHL · NASA JPL")
    d.text((12, 1012), cut(footer, F(PLAIN, 8), 1000),
           font=F(PLAIN, 8), fill=GREY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    img.save(os.path.join(out, "entry.png"), "PNG", optimize=True)


if __name__ == "__main__":
    render()
