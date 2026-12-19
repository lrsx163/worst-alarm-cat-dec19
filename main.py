"""World's worst alarm clock: one paw, snoozed flat, cat still melted asleep.
Caption-free cartoon drawn deterministically with PIL at 2x, downscaled."""
import math, os
from PIL import Image, ImageDraw

S = 2  # supersample
W = H = 1024 * S
INK = (43, 32, 54)
CREAM = (255, 243, 214)
ORANGE = (245, 140, 44)
ORANGE_D = (214, 102, 26)
ORANGE_L = (255, 183, 102)
PINK = (255, 150, 160)
RED = (232, 62, 72)
RED_D = (178, 38, 52)
TEAL = (38, 128, 140)
TEAL_D = (26, 96, 110)
YELLOW = (255, 205, 66)
WHITE = (255, 252, 245)
BLUE = (110, 190, 235)

img = Image.new("RGB", (W, H), (255, 226, 178))
d = ImageDraw.Draw(img, "RGBA")


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def ell(x0, y0, x1, y1, fill, outline=None, width=7):
    d.ellipse(box(x0, y0, x1, y1), fill=fill,
              outline=outline, width=sc(width) if outline else 1)


def line(pts, fill=INK, width=8):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill,
           width=sc(width), joint="curve")
    for x, y in (pts[0], pts[-1]):
        r = width / 2
        ell(x - r, y - r, x + r, y + r, fill)


def arc(x0, y0, x1, y1, a0, a1, fill=INK, width=8):
    d.arc(box(x0, y0, x1, y1), a0, a1, fill=fill, width=sc(width))


def poly(pts, fill, outline=INK, width=7):
    d.polygon([(sc(x), sc(y)) for x, y in pts], fill=fill)
    if outline:
        line(pts + [pts[0]], outline, width)


def curve(pts3, fill=INK, width=8, n=40):
    p0, p1, p2 = pts3
    pts = []
    for i in range(n + 1):
        t = i / n
        x = (1-t)**2*p0[0] + 2*(1-t)*t*p1[0] + t*t*p2[0]
        y = (1-t)**2*p0[1] + 2*(1-t)*t*p1[1] + t*t*p2[1]
        pts.append((x, y))
    line(pts, fill, width)


# ---- dawn backdrop: soft bands, one big sun disc, no clutter ----
for y in range(0, 1024, 4):
    t = y / 1024
    c = (int(255 - 18*t), int(232 - 62*t), int(188 - 38*t))
    d.rectangle([0, sc(y), W, sc(y + 4)], fill=c)
ell(690, 40, 990, 340, (255, 214, 110))          # sun
ell(725, 75, 955, 305, (255, 226, 140))
for ang in (200, 235, 270, 305, 340):            # short rays, left side only
    a = math.radians(ang)
    x0, y0 = 840 + 175*math.cos(a), 190 + 175*math.sin(a)
    x1, y1 = 840 + 215*math.cos(a), 190 + 215*math.sin(a)
    line([(x0, y0), (x1, y1)], (245, 170, 60), 13)

# ---- bed: mattress slab + blanket the cat has melted into ----
poly([(0, 800), (1024, 800), (1024, 1024), (0, 1024)], TEAL_D, None)
poly([(0, 800), (1024, 800), (1024, 862), (0, 862)], TEAL, None)
line([(0, 800), (1024, 800)], INK, 8)
for x in range(70, 1000, 130):                   # blanket stitch dots
    ell(x, 920, x + 16, 936, (255, 255, 255, 70))
ell(430, 660, 1000, 845, WHITE, INK, 7)          # pillow under the cat
ell(465, 685, 965, 820, (244, 238, 226))


# ---- the cat: a melted orange mountain, blissfully asleep ----
curve([(920, 740), (1010, 620), (965, 470)], ORANGE, 62)      # tail
curve([(920, 740), (1010, 620), (965, 470)], INK, 4)
for tx, ty in [(988, 565), (975, 505)]:                        # tail stripes
    line([(tx - 26, ty + 8), (tx + 24, ty - 12)], ORANGE_D, 13)
ell(928, 418, 1002, 500, ORANGE, INK, 6)                       # tail tip
line([(945, 445), (985, 438)], ORANGE_D, 12)

ell(505, 455, 1025, 845, ORANGE, INK, 8)                       # body blob
ell(600, 600, 980, 830, ORANGE_L)                              # belly light
for sx, sy in [(760, 500), (845, 525), (915, 575)]:            # back stripes
    curve([(sx, sy), (sx + 18, sy + 42), (sx + 4, sy + 84)], ORANGE_D, 16)
ell(790, 745, 960, 845, ORANGE, INK, 7)                        # hind paw
for tx in (845, 885, 925):
    line([(tx, 790), (tx, 828)], INK, 6)

# ears (one flopped flat: even the ear has given up)
poly([(425, 330), (445, 180), (560, 270)], ORANGE)
poly([(452, 305), (462, 225), (525, 272)], PINK, None)
poly([(610, 255), (745, 300), (655, 385)], ORANGE)             # flopped ear
poly([(632, 292), (705, 312), (652, 352)], PINK, None)

ell(370, 255, 725, 610, ORANGE, INK, 8)                        # head
ell(430, 430, 665, 600, (255, 205, 150))                       # muzzle light
for sx in (500, 548, 596):                                     # forehead stripes
    curve([(sx, 272), (sx + 4, 305), (sx, 338)], ORANGE_D, 14)
arc(425, 385, 515, 455, 15, 165, INK, 11)                      # closed eye L
arc(580, 385, 670, 455, 15, 165, INK, 11)                      # closed eye R
ell(405, 455, 475, 505, (255, 150, 140, 150))                  # blush
ell(625, 455, 695, 505, (255, 150, 140, 150))
poly([(528, 462), (572, 462), (550, 490)], (215, 80, 95))      # nose
arc(495, 478, 552, 532, 0, 150, INK, 8)                        # content smile
arc(548, 478, 605, 532, 30, 180, INK, 8)
for wy, dy in [(470, -14), (498, 4), (526, 22)]:               # whiskers
    line([(445, wy), (375, wy + dy)], INK, 5)
    line([(655, wy), (755, wy + dy)], INK, 5)
# sleep bubbles drifting up (no letters, ever)
for bx, by, br in [(665, 205, 15), (700, 148, 21), (742, 88, 28)]:
    ell(bx - br, by - br, bx + br, by + br, (255, 255, 255, 90), (255, 255, 255), 5)
    ell(bx - br//2, by - br//2, bx - br//6, by - br//6, WHITE)


# ---- the clock: squashed flat, ringing with its whole body ----
for r in (52, 84):                                             # ring shockwaves
    arc(58 - r//3, 520 - r//3, 150 + r//3, 612 + r//3, 110, 300, RED, 9)
    arc(330 - r//3, 520 - r//3, 422 + r//3, 612 + r//3, 240, 70, RED, 9)
line([(150, 640), (112, 585)], INK, 12)                        # bell stalks
line([(330, 640), (368, 585)], INK, 12)
ell(38, 525, 148, 610, YELLOW, INK, 7)                         # bells
ell(340, 525, 450, 610, YELLOW, INK, 7)
ell(62, 542, 110, 574, (255, 238, 170))
ell(364, 542, 412, 574, (255, 238, 170))
curve([(240, 615), (205, 565), (240, 540)], INK, 10)           # hammer arm
ell(222, 518, 258, 554, RED, INK, 6)                           # hammer head

# flailing arms: one waving for help, one waving a tiny white flag
curve([(105, 720), (45, 660), (58, 585)], INK, 15)
for fx, fy in [(40, 560), (62, 552), (82, 568)]:               # splayed fingers
    line([(58, 588), (fx, fy)], INK, 9)
curve([(380, 735), (448, 705), (462, 640)], INK, 15)
for fx, fy in [(440, 612), (464, 606), (486, 622)]:            # splayed fingers
    line([(462, 640), (fx, fy)], INK, 9)

# kicking legs
curve([(160, 838), (130, 895), (88, 905)], INK, 15)
ell(52, 888, 112, 922, RED, INK, 6)
curve([(322, 838), (360, 890), (405, 888)], INK, 15)
ell(382, 868, 442, 902, RED, INK, 6)
for mx, my in [(70, 860), (420, 845)]:                         # kick motion ticks
    line([(mx - 18, my), (mx + 18, my)], INK, 7)

ell(92, 598, 392, 852, RED, INK, 9)                            # squashed body
ell(92, 598, 392, 852, None, RED_D, 4)
ell(126, 628, 358, 822, CREAM, INK, 6)                         # face
for k in range(12):                                            # tick marks, no numerals
    a = math.radians(k * 30)
    cx, cy = 242 + 100*math.cos(a), 725 + 82*math.sin(a)
    line([(242 + 88*math.cos(a), 725 + 72*math.sin(a)), (cx, cy)], INK, 6)
line([(242, 725), (242, 668)], INK, 9)                         # hands: straight up,
line([(242, 725), (292, 748)], RED_D, 9)                       # wake-up time, ignored
ell(232, 715, 252, 735, INK)
# squeezed-shut shouting face, squeezed into the lower half
line([(168, 742), (202, 758), (168, 774)], INK, 10)            # > eye
line([(316, 742), (282, 758), (316, 774)], INK, 10)            # < eye
ell(216, 768, 270, 818, (120, 30, 45), INK, 6)                 # screaming mouth
ell(228, 792, 258, 816, PINK)                                  # tongue
for sx, sy in [(88, 655), (400, 640), (60, 725)]:              # flying sweat
    poly([(sx, sy - 26), (sx + 15, sy + 12), (sx - 15, sy + 12)], BLUE)
    ell(sx - 15, sy - 2, sx + 15, sy + 24, BLUE, INK, 4)
# a spring has popped out of its side
spring = [(392, 790)]
for i in range(6):
    spring.append((408 + (16 if i % 2 else -2), 790 - i * 13))
line(spring, INK, 6)


# ---- one lazy paw, parked on the snooze button (the whole clock) ----
curve([(455, 585), (360, 560), (285, 600)], INK, 108)          # arm outline
curve([(455, 585), (360, 560), (285, 600)], ORANGE, 92)        # arm
ell(148, 548, 348, 668, ORANGE, INK, 8)                        # the paw itself
for tx in (198, 248, 298):                                     # toe separations
    arc(tx - 26, 598, tx + 26, 662, 20, 160, INK, 6)
ell(215, 575, 282, 622, (255, 183, 102))                       # paw highlight
# gate: 1024x1024 PNG, well under 1 MiB, no text anywhere in the picture


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.png")
    img.resize((1024, 1024), Image.LANCZOS).save(path, "PNG")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
