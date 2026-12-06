"""Flat vector illustrations for the 13 main stories of Sunday 6 December
2026, plus a simplified world map with pins. Written from scratch for this
entry. Every scene draws into a box (x, y, w, h)."""
import math
from PIL import ImageFont

BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font_at(size, box_w):
    # Shrink text in the narrow grid-card art boxes (62px wide).
    scaled = int(size * min(1.0, box_w / 120.0))
    return ImageFont.truetype(BOLD, max(6, scaled))


def rect(d, box, colour):
    d.rectangle(box, fill=colour)


def oval(d, box, colour):
    d.ellipse(box, fill=colour)


def tri(d, pts, colour):
    d.polygon(pts, fill=colour)


def seg(d, pts, colour, width=2):
    d.line(pts, fill=colour, width=width)


def f1(d, x, y, w, h):
    # Formula car speeding past a chequered flag under floodlights.
    rect(d, (x, y, x + w, y + h), (18, 24, 48))
    for sx in range(x + 6, x + w - 6, 10):
        rect(d, (sx, y + 6, sx + 5, y + 11),
             (255, 255, 255) if (sx // 10) % 2 == 0 else (20, 20, 20))
        rect(d, (sx + 5, y + 6, sx + 10, y + 11),
             (20, 20, 20) if (sx // 10) % 2 == 0 else (255, 255, 255))
    rect(d, (x + 10, y + h // 2 - 4, x + w - 22, y + h // 2 + 10),
         (192, 39, 43))
    tri(d, [(x + w - 22, y + h // 2 - 8), (x + w - 8, y + h // 2 - 2),
            (x + w - 22, y + h // 2 + 6)], (192, 39, 43))
    oval(d, (x + 18, y + h // 2 + 8, x + 30, y + h // 2 + 20), (20, 20, 20))
    oval(d, (x + w - 34, y + h // 2 + 8, x + w - 22, y + h // 2 + 20),
         (20, 20, 20))
    oval(d, (x + 21, y + h // 2 + 11, x + 27, y + h // 2 + 17), (200, 200, 200))
    oval(d, (x + w - 31, y + h // 2 + 11, x + w - 25, y + h // 2 + 17),
         (200, 200, 200))
    d.text((x + w // 2, y + h - 14), "58 LAPS", font=font_at(10, w),
           fill=(255, 255, 255), anchor="mm")


def missile(d, x, y, w, h):
    # Night sky, missile trails arcing down onto a chemical plant.
    rect(d, (x, y, x + w, y + h), (12, 16, 40))
    for i, (sx, sy) in enumerate([(14, 10), (40, 6), (70, 14), (100, 8)]):
        if x + sx < x + w - 4:
            oval(d, (x + sx, y + sy, x + sx + 2, y + sy + 2),
                 (255, 255, 255))
    cx = x + w // 2
    # Two arcing trails.
    for off, col in ((-26, (255, 200, 80)), (22, (255, 150, 60))):
        pts = []
        for t in range(11):
            px = cx + off + t * (w // 6 - off) // 10
            py = y + 8 + t * t * (h - 40) // 100
            pts.append((px, py))
        seg(d, pts, col, 2)
        oval(d, (pts[-1][0] - 3, pts[-1][1] - 3, pts[-1][0] + 3,
                 pts[-1][1] + 3), (255, 220, 100))
    # Plant silhouette: chimneys and tanks.
    base = y + h - 8
    rect(d, (x + 6, base - 34, x + 22, base), (60, 60, 66))
    rect(d, (x + 26, base - 46, x + 34, base), (60, 60, 66))
    rect(d, (x + 38, base - 28, x + w - 8, base), (60, 60, 66))
    oval(d, (x + w - 22, base - 34, x + w - 12, base - 24), (255, 200, 80))
    d.text((cx, y + h - 14), "TVER", font=font_at(9, w),
           fill=(255, 255, 255), anchor="mm")


def tent(d, x, y, w, h):
    # Refugee tents battered by rain and wind under a storm sky.
    rect(d, (x, y, x + w, y + h), (70, 90, 110))
    for i in range(6):
        sx = x + 8 + i * (w - 16) // 5
        seg(d, [(sx, y + 6), (sx - 6, y + 22)], (200, 210, 225), 1)
        seg(d, [(sx + 10, y + 16), (sx + 4, y + 32)], (200, 210, 225), 1)
    # Wind streaks.
    for wy in (y + 30, y + 44):
        seg(d, [(x + 8, wy), (x + w - 20, wy)], (220, 225, 235), 2)
        seg(d, [(x + w - 20, wy), (x + w - 30, wy - 5)], (220, 225, 235), 2)
    base = y + h - 6
    # Two tents, one leaning.
    tri(d, [(x + 10, base), (x + 44, base), (x + 27, base - 30)],
        (220, 200, 160))
    seg(d, [(x + 27, base - 30), (x + 27, base)], (150, 120, 80), 1)
    tri(d, [(x + w - 52, base), (x + w - 12, base), (x + w - 26, base - 24)],
        (190, 170, 130))
    seg(d, [(x + w - 26, base - 24), (x + w - 26, base)], (140, 110, 70), 1)
    rect(d, (x, base, x + w, y + h), (90, 110, 80))
    d.text((x + w // 2, y + h - 14), "GAZA", font=font_at(9, w),
           fill=(255, 255, 255), anchor="mm")


def soccer(d, x, y, w, h):
    # Soccer ball in front of a stadium stand, floodlit.
    rect(d, (x, y, x + w, y + h), (20, 38, 74))
    for wx in range(x + 6, x + w - 6, 14):
        rect(d, (wx, y + 6, wx + 8, y + 16), (255, 220, 120))
    rect(d, (x, y + 22, x + w, y + h), (40, 120, 60))
    seg(d, [(x, y + h - 14), (x + w, y + h - 14)], (255, 255, 255), 2)
    cx, cy = x + w // 2, y + h // 2 + 6
    oval(d, (cx - 18, cy - 18, cx + 18, cy + 18), (255, 255, 255))
    tri(d, [(cx, cy - 8), (cx + 8, cy - 2), (cx + 5, cy + 8), (cx - 5, cy + 8),
            (cx - 8, cy - 2)], (20, 20, 20))
    for a in (90, 210, 330):
        ax = cx + 15 * math.cos(math.radians(a))
        ay = cy + 15 * math.sin(math.radians(a))
        oval(d, (ax - 3, ay - 3, ax + 3, ay + 3), (20, 20, 20))
    d.text((x + w // 2, y + h - 6), "DERBY", font=font_at(8, w),
           fill=(255, 255, 255), anchor="mb")


def chess(d, x, y, w, h):
    # Chessboard with two kings and a clock, championship hall.
    rect(d, (x, y, x + w, y + h), (40, 32, 60))
    bw = min(w, h) // 2 - 16
    bx, by = x + 8, y + 8
    sq = bw // 4
    for r in range(4):
        for c in range(4):
            col = (235, 228, 210) if (r + c) % 2 == 0 else (90, 60, 40)
            rect(d, (bx + c * sq, by + r * sq, bx + (c + 1) * sq,
                     by + (r + 1) * sq), col)
    # White king and black king.
    kx, ky = bx + sq, by + sq
    oval(d, (kx - 5, ky - 5, kx + 5, ky + 5), (255, 255, 255))
    rect(d, (kx - 4, ky + 4, kx + 4, ky + 12), (255, 255, 255))
    kx2, ky2 = bx + 3 * sq, by + 2 * sq
    oval(d, (kx2 - 5, ky2 - 5, kx2 + 5, ky2 + 5), (20, 20, 20))
    rect(d, (kx2 - 4, ky2 + 4, kx2 + 4, ky2 + 12), (20, 20, 20))
    # Clock.
    rect(d, (x + w - 34, y + 6, x + w - 6, y + 22), (255, 255, 255))
    d.text((x + w - 20, y + 14), "10", font=font_at(9, w), fill=(20, 20, 20),
           anchor="mm")
    d.text((x + w // 2, y + h - 12), "GENEVA", font=font_at(9, w),
           fill=(255, 255, 255), anchor="mm")


def snooker(d, x, y, w, h):
    # Green baize table, red balls racked, cue ball and spotlight.
    rect(d, (x, y, x + w, y + h), (24, 28, 40))
    oval(d, (x + w // 2 - 16, y + 8, x + w // 2 + 16, y + 20),
         (255, 240, 180))
    rect(d, (x + 8, y + h - 44, x + w - 8, y + h - 10), (20, 110, 60))
    rect(d, (x + 8, y + h - 44, x + w - 8, y + h - 40), (120, 70, 30))
    # Red balls triangle.
    cx, cy = x + w // 2 + 14, y + h - 28
    for row in range(3):
        for k in range(row + 1):
            px = cx - row * 5 + k * 10
            py = cy - row * 8
            oval(d, (px - 4, py - 4, px + 4, py + 4), (192, 39, 43))
    # Cue ball.
    oval(d, (x + 18, y + h - 32, x + 28, y + h - 22), (255, 255, 255))
    # Cue.
    seg(d, [(x + 8, y + h - 14), (x + 30, y + h - 28)], (200, 160, 100), 3)
    d.text((x + w // 2, y + 26), "YORK", font=font_at(9, w),
           fill=(255, 255, 255), anchor="mm")


def golf(d, x, y, w, h):
    # Island green by the sea, flagstick and ball, Bahamian sun.
    rect(d, (x, y, x + w, y + h), (140, 200, 230))
    oval(d, (x + w - 26, y + 6, x + w - 8, y + 24), (255, 210, 90))
    rect(d, (x, y + h - 34, x + w, y + h), (40, 140, 70))
    oval(d, (x + 6, y + h - 44, x + w - 6, y + h - 30), (90, 190, 110))
    # Flagstick and hole.
    fx = x + w // 2 + 10
    seg(d, [(fx, y + h - 44), (fx, y + h - 66)], (255, 255, 255), 2)
    tri(d, [(fx, y + h - 66), (fx + 16, y + h - 61), (fx, y + h - 56)],
        (192, 39, 43))
    oval(d, (fx - 8, y + h - 42, fx + 2, y + h - 36), (20, 20, 20))
    # Ball on the green.
    oval(d, (x + 16, y + h - 50, x + 24, y + h - 42), (255, 255, 255))
    d.text((x + w // 2, y + h - 12), "-14", font=font_at(10, w),
           fill=(255, 255, 255), anchor="mm")


def football(d, x, y, w, h):
    # American football field with yard lines, ball and a "12" marker.
    rect(d, (x, y, x + w, y + h), (40, 110, 50))
    for ly in range(y + 10, y + h - 8, 12):
        seg(d, [(x + 4, ly), (x + w - 4, ly)], (255, 255, 255), 1)
    oval(d, (x + w // 2 - 14, y + h // 2 - 8, x + w // 2 + 14, y + h // 2 + 8),
         (150, 90, 40))
    seg(d, [(x + w // 2 - 8, y + h // 2), (x + w // 2 + 8, y + h // 2)],
        (255, 255, 255), 1)
    for ly in range(y + h // 2 - 5, y + h // 2 + 6, 3):
        seg(d, [(x + w // 2, ly - 1), (x + w // 2, ly + 1)], (255, 255, 255), 1)
    rect(d, (x + 6, y + 6, x + 26, y + 18), (212, 175, 55))
    d.text((x + 16, y + 12), "12", font=font_at(10, w), fill=(40, 110, 50),
           anchor="mm")
    d.text((x + w - 6, y + h - 8), "GAMES", font=font_at(8, w),
           fill=(255, 255, 255), anchor="rb")


def heat(d, x, y, w, h):
    # Blazing sun and a thermometer climbing past 47 degrees.
    rect(d, (x, y, x + w, y + h), (255, 190, 110))
    cx, cy = x + w // 2, y + 24
    oval(d, (cx - 15, cy - 15, cx + 15, cy + 15), (255, 110, 20))
    for a in range(0, 360, 45):
        seg(d, [(cx + 17 * math.cos(math.radians(a)),
                 cy + 17 * math.sin(math.radians(a))),
                (cx + 25 * math.cos(math.radians(a)),
                 cy + 25 * math.sin(math.radians(a)))], (255, 110, 20), 2)
    rect(d, (x + w - 24, y + h - 46, x + w - 14, y + h - 8), (255, 255, 255))
    rect(d, (x + w - 21, y + h - 42, x + w - 17, y + h - 14), (220, 40, 40))
    oval(d, (x + w - 25, y + h - 14, x + w - 13, y + h - 2), (220, 40, 40))
    rect(d, (x + 8, y + h - 24, x + w - 30, y + h - 8), (200, 130, 50))
    d.text((x + 10, y + h - 16), "47°C", font=font_at(11, w),
           fill=(255, 255, 255), anchor="lm")


def judo(d, x, y, w, h):
    # Two judoka gripping on the tatami in Tokyo.
    rect(d, (x, y, x + w, y + h), (30, 90, 120))
    rect(d, (x + 4, y + h - 26, x + w - 4, y + h - 6), (60, 160, 90))
    rect(d, (x + 4, y + h - 26, x + w - 4, y + h - 22), (220, 200, 140))
    # Fighter left (white gi).
    lx, ly = x + w // 2 - 22, y + h // 2 - 6
    oval(d, (lx - 9, ly - 22, lx + 9, ly - 4), (230, 190, 160))
    rect(d, (lx - 12, ly - 4, lx + 12, ly + 22), (255, 255, 255))
    rect(d, (lx - 12, ly + 8, lx + 12, ly + 13), (20, 20, 20))
    # Fighter right (blue gi).
    rx, ry = x + w // 2 + 22, y + h // 2 - 6
    oval(d, (rx - 9, ry - 22, rx + 9, ry - 4), (210, 170, 140))
    rect(d, (rx - 12, ry - 4, rx + 12, ry + 22), (30, 90, 170))
    rect(d, (rx - 12, ry + 8, rx + 12, ry + 13), (255, 255, 255))
    # Gripping arms.
    seg(d, [(lx + 12, ly + 2), (rx - 12, ry + 2)], (255, 255, 255), 3)
    d.text((x + w // 2, y + 12), "TOKYO", font=font_at(10, w),
           fill=(255, 255, 255), anchor="mm")


def f2(d, x, y, w, h):
    # Formula 2 car under lights, title decider at Yas Marina.
    rect(d, (x, y, x + w, y + h), (16, 40, 66))
    for sx in range(x + 6, x + w - 6, 10):
        rect(d, (sx, y + 6, sx + 5, y + 11),
             (255, 255, 255) if (sx // 10) % 2 == 0 else (20, 20, 20))
        rect(d, (sx + 5, y + 6, sx + 10, y + 11),
             (20, 20, 20) if (sx // 10) % 2 == 0 else (255, 255, 255))
    rect(d, (x + 10, y + h // 2 - 4, x + w - 22, y + h // 2 + 10),
         (20, 120, 160))
    tri(d, [(x + w - 22, y + h // 2 - 8), (x + w - 8, y + h // 2 - 2),
            (x + w - 22, y + h // 2 + 6)], (20, 120, 160))
    oval(d, (x + 18, y + h // 2 + 8, x + 30, y + h // 2 + 20), (20, 20, 20))
    oval(d, (x + w - 34, y + h // 2 + 8, x + w - 22, y + h // 2 + 20),
         (20, 20, 20))
    oval(d, (x + 21, y + h // 2 + 11, x + 27, y + h // 2 + 17), (200, 200, 200))
    oval(d, (x + w - 31, y + h // 2 + 11, x + w - 25, y + h // 2 + 17),
         (200, 200, 200))
    d.text((x + w // 2, y + h - 14), "TITLE RACE", font=font_at(9, w),
           fill=(255, 255, 255), anchor="mm")


def rallycross(d, x, y, w, h):
    # Rally car kicking up dirt on a Jakarta street circuit.
    rect(d, (x, y, x + w, y + h), (150, 90, 40))
    rect(d, (x, y + h - 22, x + w, y + h), (90, 70, 50))
    rect(d, (x + 8, y + h - 40, x + w - 8, y + h - 22), (30, 120, 180))
    tri(d, [(x + w // 2 - 16, y + h - 52), (x + w // 2 + 2, y + h - 52),
            (x + w // 2 - 6, y + h - 40)], (30, 120, 180))
    oval(d, (x + 16, y + h - 28, x + 28, y + h - 16), (20, 20, 20))
    oval(d, (x + w - 28, y + h - 28, x + w - 16, y + h - 16), (20, 20, 20))
    oval(d, (x + 19, y + h - 25, x + 25, y + h - 19), (200, 200, 200))
    oval(d, (x + w - 25, y + h - 25, x + w - 19, y + h - 19), (200, 200, 200))
    oval(d, (x + w - 14, y + h - 12, x + w - 4, y + h - 2), (220, 200, 160))
    d.text((x + w // 2, y + 10), "JAKARTA", font=font_at(10, w),
           fill=(255, 255, 255), anchor="mm")


SCENES = {"f1": f1, "missile": missile, "tent": tent, "soccer": soccer,
          "chess": chess, "snooker": snooker, "golf": golf,
          "football": football, "heat": heat, "judo": judo, "f2": f2,
          "rallycross": rallycross}


def draw_scene(d, key, x, y, w, h):
    SCENES[key](d, x, y, w, h)


# Simplified world continents (lon, lat), equirectangular. Coarse outlines
# drawn from scratch for this entry.
LAND = [
[(-168, 66), (-150, 71), (-130, 71), (-115, 70), (-100, 69), (-90, 69),
 (-82, 66), (-78, 62), (-70, 58), (-60, 52), (-55, 47), (-65, 44),
 (-70, 42), (-76, 35), (-81, 26), (-84, 30), (-90, 21), (-97, 16),
 (-104, 18), (-105, 23), (-112, 29), (-117, 33), (-122, 38), (-124, 48),
 (-130, 54), (-140, 60), (-152, 58), (-162, 58), (-168, 66)],
[(-78, 9), (-72, 11), (-64, 10), (-58, 6), (-52, 4), (-50, -2), (-44, -3),
 (-35, -8), (-39, -15), (-41, -23), (-48, -27), (-55, -34), (-62, -41),
 (-66, -47), (-70, -53), (-74, -44), (-73, -32), (-71, -20), (-77, -12),
 (-81, -6), (-80, 2), (-78, 9)],
[(-10, 37), (-9, 43), (-2, 48), (-1, 51), (3, 53), (8, 57), (10, 59),
 (18, 56), (21, 55), (24, 59), (28, 62), (30, 64), (25, 66), (20, 70),
 (14, 68), (10, 64), (5, 60), (-4, 58), (-8, 53), (-10, 50), (-10, 43),
 (-10, 37)],
[(-17, 15), (-16, 21), (-15, 27), (-10, 31), (-6, 35), (-1, 36), (3, 37),
 (10, 37), (11, 34), (20, 32), (30, 31), (32, 31), (35, 28), (39, 21),
 (43, 12), (48, 11), (51, 12), (48, 7), (44, 2), (41, -2), (40, -10),
 (36, -18), (33, -26), (28, -33), (20, -35), (16, -28), (13, -19),
 (12, -10), (9, -1), (9, 4), (-7, 4), (-13, 8), (-17, 12)],
[(28, 42), (30, 46), (32, 50), (35, 54), (38, 58), (36, 62), (32, 65),
 (38, 68), (45, 68), (55, 69), (65, 69), (68, 73), (75, 73), (85, 74),
 (95, 76), (105, 77), (113, 74), (120, 73), (128, 71), (135, 72),
 (142, 72), (150, 70), (158, 69), (162, 66), (160, 60), (156, 52),
 (142, 51), (141, 44), (136, 35), (130, 33), (127, 35), (122, 39),
 (120, 32), (114, 22), (109, 18), (106, 10), (103, 7), (100, 8), (98, 12),
 (94, 17), (91, 22), (88, 22), (85, 19), (80, 14), (77, 8), (76, 10),
 (74, 15), (72, 20), (68, 23), (62, 25), (57, 26), (52, 28), (48, 30),
 (44, 29), (42, 31), (38, 33), (36, 36), (33, 36), (30, 36), (28, 41),
 (28, 45), (30, 50), (28, 55), (30, 60), (28, 62)],
[(113, -22), (114, -31), (116, -35), (120, -34), (124, -33), (129, -32),
 (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
 (153, -31), (153, -27), (150, -22), (146, -19), (143, -15), (142, -11),
 (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
 (118, -20), (113, -22)],
[(166, -35), (168, -37), (171, -40), (175, -38), (178, -38), (176, -41),
 (172, -42), (168, -46), (166, -43), (166, -39), (166, -35)]]

# (story no, lon, lat, dx, dy) — offsets keep close pins apart.
PINS = [(1, 54.4, 24.5, 11, 0), (2, 36.3, 56.6, 0, -13),
        (3, 34.5, 31.5, -13, 0), (4, -0.07, 51.6, -13, -8),
        (5, 6.14, 46.2, 0, 0), (6, -1.08, 53.96, 13, 0),
        (7, -77.42, 25.02, 0, 0), (8, -79.98, 40.44, -13, 8),
        (9, 138.06, -29.65, 0, 0), (10, -71.26, 42.09, 13, -8),
        (11, 139.69, 35.68, 0, -10), (12, 54.4, 24.5, -13, 8),
        (13, 106.8, -6.1, 0, 0)]


def draw_map(d, x, y, w, h):
    def proj(lon, lat):
        return (x + (lon + 180) / 360 * w, y + (90 - lat) / 150 * h)
    for poly in LAND:
        d.polygon([proj(lon, lat) for lon, lat in poly],
                  fill=(198, 214, 178), outline=(150, 170, 140))
    for n, lon, lat, dx, dy in PINS:
        px, py = proj(lon, lat)
        px += dx
        py += dy
        d.ellipse((px - 7, py - 7, px + 7, py + 7), fill=(192, 39, 43),
                  outline=(255, 255, 255))
        d.text((px, py), str(n), font=font_at(8, w), fill=(255, 255, 255),
               anchor="mm")
