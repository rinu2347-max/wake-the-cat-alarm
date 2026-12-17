#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat — flat illustration, no text.
Drawn programmatically with PIL at 2048x2048, downscaled to 1024x1024.
Deterministic: no randomness."""
import math
import os
from PIL import Image, ImageDraw, ImageFilter

S = 2048
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# palette
INK = (38, 34, 64)
WALL_TOP = (43, 52, 94)
WALL_BOT = (96, 74, 110)
FLOOR = (122, 82, 62)
FLOOR_D = (102, 66, 50)
CREAM = (255, 244, 214)
RED = (222, 62, 56)
RED_D = (178, 40, 44)
GOLD = (245, 183, 66)
GOLD_L = (255, 216, 120)
GOLD_D = (196, 132, 38)
TEAL = (42, 140, 150)
TEAL_D = (30, 108, 118)
ORANGE = (244, 140, 44)
ORANGE_L = (255, 176, 92)
ORANGE_D = (206, 102, 28)
WHITE = (255, 252, 246)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vgrad(size, top, bot):
    w, h = size
    img = Image.new("RGB", (1, h))
    px = img.load()
    for y in range(h):
        px[0, y] = lerp(top, bot, y / max(1, h - 1))
    return img.resize((w, h))


def soft_shadow(base, box, alpha=90, blur=36):
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(sh)
    d.ellipse(box, fill=(20, 16, 40, alpha))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))


def thick_line(d, pts, fill, width):
    d.line(pts, fill=fill, width=width, joint="curve")
    r = width // 2
    for x, y in (pts[0], pts[-1]):
        d.ellipse([x - r, y - r, x + r, y + r], fill=fill)


def arc_lines(d, cx, cy, radii, a0, a1, fill, width):
    # Dark under-stroke first so the pale motion arcs stay readable
    # against the bright dawn sky in the window behind the bells.
    for r in radii:
        d.arc([cx - r, cy - r, cx + r, cy + r], a0, a1, fill=INK, width=width + 12)
    for r in radii:
        d.arc([cx - r, cy - r, cx + r, cy + r], a0, a1, fill=fill, width=width)


def star(d, cx, cy, r, fill):
    d.polygon([(cx, cy - r), (cx + r * 0.28, cy - r * 0.28), (cx + r, cy),
               (cx + r * 0.28, cy + r * 0.28), (cx, cy + r),
               (cx - r * 0.28, cy + r * 0.28), (cx - r, cy),
               (cx - r * 0.28, cy - r * 0.28)], fill=fill)


def main():
    img = Image.new("RGBA", (S, S), WALL_TOP + (255,))
    # wall gradient
    img.paste(vgrad((S, 1520), WALL_TOP, WALL_BOT), (0, 0))
    d = ImageDraw.Draw(img)

    # ---- window with dawn sky (top-left, behind alarm) ----
    wx0, wy0, wx1, wy1 = 90, 80, 800, 980
    sky = vgrad((wx1 - wx0, wy1 - wy0), (30, 58, 120), (255, 140, 60))
    # warm band near horizon
    sd = ImageDraw.Draw(sky)
    for i in range(160):
        t = i / 160
        y = int((wy1 - wy0) * 0.62 + i)
        sd.line([(0, y), (wx1 - wx0, y)], fill=lerp((214, 110, 92), (255, 168, 76), t))
    # sun low on horizon
    sd.ellipse([60, 540, 300, 780], fill=(255, 214, 120))
    sd.ellipse([86, 566, 274, 754], fill=(255, 230, 160))
    # hills silhouette
    sd.polygon([(0, 760), (180, 680), (360, 740), (540, 690), (710, 750), (710, 900), (0, 900)],
               fill=(58, 52, 96))
    sd.polygon([(0, 830), (240, 770), (470, 825), (710, 785), (710, 900), (0, 900)],
               fill=(40, 38, 74))
    # fading stars up top
    for (sx, sy, sr) in [(80, 90, 16), (210, 60, 12), (330, 120, 14), (520, 80, 12),
                         (640, 150, 16), (140, 210, 11), (600, 260, 11), (420, 200, 10)]:
        star(sd, sx, sy, sr, (255, 240, 200))
    # birds: two tiny arcs
    for (bx, by) in [(250, 330), (360, 290)]:
        sd.arc([bx - 34, by - 20, bx, by + 20], 200, 340, fill=(40, 38, 74), width=7)
        sd.arc([bx, by - 20, bx + 34, by + 20], 200, 340, fill=(40, 38, 74), width=7)
    # clip sky into rounded window
    mask = Image.new("L", sky.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, sky.size[0], sky.size[1]], 46, fill=255)
    img.paste(sky, (wx0, wy0), mask)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([wx0, wy0, wx1, wy1], 46, outline=(70, 48, 52), width=34)
    d.line([(wx0 + wx1) // 2, wy0 + 10, (wx0 + wx1) // 2, wy1 - 10], fill=(70, 48, 52), width=22)
    d.line([wx0 + 10, 520, wx1 - 10, 520], fill=(70, 48, 52), width=22)
    # sill
    d.rounded_rectangle([wx0 - 34, wy1 - 6, wx1 + 34, wy1 + 44], 18, fill=(92, 62, 58), outline=INK, width=8)
    # curtain right side of window
    d.polygon([(wx1 - 8, wy0 - 10), (wx1 + 130, wy0 - 10), (wx1 + 96, 560),
               (wx1 + 130, wy1 + 30), (wx1 - 8, wy1 + 10), (wx1 + 34, 540)],
              fill=(146, 64, 84), outline=INK)
    for i in range(4):
        x = wx1 + 22 + i * 26
        d.line([(x, wy0 + 30), (x - 6, 520), (x, wy1 - 40)], fill=(118, 48, 68), width=9)

    # dawn light beam from window across room
    beam = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    bd = ImageDraw.Draw(beam)
    bd.polygon([(wx0 + 60, wy1), (wx1 - 60, wy1), (1760, 1700), (420, 1780)],
               fill=(255, 176, 92, 52))
    img.alpha_composite(beam.filter(ImageFilter.GaussianBlur(40)))
    d = ImageDraw.Draw(img)

    # ---- floor ----
    d.rectangle([0, 1520, S, S], fill=FLOOR)
    for i, y in enumerate(range(1610, S, 118)):
        d.line([(0, y), (S, y)], fill=FLOOR_D, width=8)
    for x in range(140, S, 420):
        d.line([(x, 1520), (x - 120, S)], fill=FLOOR_D, width=7)
    d.rectangle([0, 1506, S, 1532], fill=(64, 44, 58))
    # rug
    d.ellipse([180, 1580, 1960, 2030], fill=(120, 58, 78), outline=INK, width=10)
    d.ellipse([300, 1640, 1840, 1975], outline=(214, 140, 120), width=16)
    d.ellipse([430, 1695, 1710, 1925], outline=(214, 140, 120), width=10)

    # ---- bed (right side) ----
    soft_shadow(img, [820, 1560, 2060, 1780], 100, 40)
    d = ImageDraw.Draw(img)
    # headboard
    d.rounded_rectangle([1560, 620, 2030, 1520], 70, fill=(110, 70, 54), outline=INK, width=12)
    for x in (1660, 1795, 1930):
        d.rounded_rectangle([x - 34, 720, x + 34, 1420], 34, fill=(94, 58, 44))
    d.ellipse([1748, 560, 1842, 654], fill=(128, 84, 62), outline=INK, width=10)
    # mattress + blanket
    d.rounded_rectangle([880, 1240, 2050, 1560], 60, fill=WHITE, outline=INK, width=12)
    d.rounded_rectangle([880, 1330, 2050, 1600], 60, fill=TEAL, outline=INK, width=12)
    d.rectangle([880, 1330, 2050, 1406], fill=TEAL_D)
    # blanket dots + fold lines
    for (x, y) in [(1020, 1480), (1240, 1430), (1460, 1500), (1680, 1440), (1900, 1500),
                   (1130, 1545), (1570, 1550), (1980, 1435)]:
        d.ellipse([x - 26, y - 26, x + 26, y + 26], fill=(120, 205, 200))
    for x in (1120, 1400, 1680):
        d.line([(x, 1416), (x - 30, 1580)], fill=TEAL_D, width=12)
    # pillow (cat sits on it)
    d.rounded_rectangle([1170, 1010, 2010, 1370], 110, fill=(255, 248, 232), outline=INK, width=12)
    d.rounded_rectangle([1250, 1080, 1930, 1300], 80, outline=(232, 214, 186), width=10)
    soft_shadow(img, [1330, 1250, 1900, 1390], 70, 30)
    d = ImageDraw.Draw(img)

    # ---- giant alarm clock (left, standing on floor) ----
    cx, cy, R = 565, 1045, 438
    soft_shadow(img, [cx - 480, 1640, cx + 480, 1820], 110, 42)
    d = ImageDraw.Draw(img)

    # motion arcs around where bells will be (behind bells)
    arc_lines(d, cx - 330, cy - 445, [165, 230, 295], 155, 295, GOLD_L, 20)
    arc_lines(d, cx + 330, cy - 445, [165, 230, 295], 245, 25, GOLD_L, 20)
    # vibration ticks around body
    for ang in (195, 220, 245, 295, 320, 345):
        a = math.radians(ang)
        x0, y0 = cx + math.cos(a) * (R + 56), cy + math.sin(a) * (R + 56)
        x1, y1 = cx + math.cos(a) * (R + 140), cy + math.sin(a) * (R + 140)
        thick_line(d, [(x0, y0), (x1, y1)], GOLD_L, 26)

    # legs (splayed, with ball feet)
    for sx in (-1, 1):
        thick_line(d, [(cx + sx * 270, cy + 380), (cx + sx * 400, cy + 640)], INK, 64)
        thick_line(d, [(cx + sx * 270, cy + 380), (cx + sx * 400, cy + 640)], (90, 92, 120), 40)
        d.ellipse([cx + sx * 400 - 62, cy + 640 - 40, cx + sx * 400 + 62, cy + 640 + 62],
                  fill=RED, outline=INK, width=10)
    # handle arc on top
    d.arc([cx - 210, cy - R - 190, cx + 210, cy - R + 230], 180, 360, fill=INK, width=44)
    d.arc([cx - 210, cy - R - 190, cx + 210, cy - R + 230], 180, 360, fill=(120, 124, 150), width=24)

    # bells: two golden domes tilted outward
    def bell(bx, by, tilt):
        # dome as rotated half-ellipse polygon
        pts = []
        for i in range(25):
            t = math.pi * i / 24
            x, y = math.cos(t) * 188, -math.sin(t) * 152
            xr = x * math.cos(tilt) - y * math.sin(tilt)
            yr = x * math.sin(tilt) + y * math.cos(tilt)
            pts.append((bx + xr, by + yr))
        d.polygon(pts, fill=GOLD, outline=INK)
        # rim
        rx0 = bx - 188 * math.cos(tilt)
        ry0 = by - 188 * math.sin(tilt)
        rx1 = bx + 188 * math.cos(tilt)
        ry1 = by + 188 * math.sin(tilt)
        thick_line(d, [(rx0, ry0), (rx1, ry1)], GOLD_D, 34)
        # highlight
        hx = bx - 80 * math.cos(tilt) + 60 * math.sin(tilt)
        hy = by - 80 * math.sin(tilt) - 60 * math.cos(tilt)
        d.ellipse([hx - 58, hy - 34, hx + 58, hy + 34], fill=GOLD_L)
        # knob
        kx = bx + 160 * math.sin(tilt)
        ky = by - 160 * math.cos(tilt)
        d.ellipse([kx - 34, ky - 34, kx + 34, ky + 34], fill=RED, outline=INK, width=8)

    # bell support arms
    thick_line(d, [(cx - 280, cy - 320), (cx - 345, cy - 445)], INK, 38)
    thick_line(d, [(cx + 280, cy - 320), (cx + 345, cy - 445)], INK, 38)
    bell(cx - 355, cy - 432, math.radians(-30))
    bell(cx + 355, cy - 432, math.radians(30))
    # hammer between bells, mid-swing
    thick_line(d, [(cx, cy - R + 30), (cx + 120, cy - R - 190)], INK, 30)
    d.ellipse([cx + 120 - 56, cy - R - 190 - 56, cx + 120 + 56, cy - R - 190 + 56],
              fill=RED, outline=INK, width=10)
    # hammer swing arcs
    arc_lines(d, cx, cy - R + 30, [300, 380], 235, 305, GOLD_L, 22)

    # body
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=RED, outline=INK, width=14)
    d.ellipse([cx - R + 58, cy - R + 58, cx + R - 58, cy + R - 58], fill=RED_D)
    d.ellipse([cx - R + 92, cy - R + 92, cx + R - 92, cy + R - 92], fill=CREAM, outline=INK, width=10)
    # glossy highlight on rim
    d.arc([cx - R + 26, cy - R + 26, cx + R - 26, cy + R - 26], 150, 225, fill=(255, 150, 140), width=30)
    # dial dots only (no numbers) — bigger at quarters
    for i in range(12):
        a = math.radians(i * 30 - 90)
        rr = R - 168
        x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr
        rad = 30 if i % 3 == 0 else 19
        d.ellipse([x - rad, y - rad, x + rad, y + rad], fill=INK)
    # hands: exactly 5:00 — minute up, hour to 5 (lower right)
    ha = math.radians(5 * 30 - 90)
    thick_line(d, [(cx, cy), (cx + math.cos(ha) * 215, cy + math.sin(ha) * 215)], INK, 52)
    thick_line(d, [(cx, cy), (cx, cy - 315)], INK, 40)
    # arrow tip on minute hand
    d.polygon([(cx - 42, cy - 300), (cx + 42, cy - 300), (cx, cy - 392)], fill=INK)
    d.ellipse([cx - 46, cy - 46, cx + 46, cy + 46], fill=RED, outline=INK, width=10)

    # ---- cat: fat orange, bolt upright on pillow, fur puffed ----
    kx, ky = 1545, 1010  # body centre base area
    # tail: upright and puffed, smooth curve clear of the right edge
    tail_curve = [(kx + 255 + math.sin(t / 20 * 2.0) * 55 + (t / 20) * 55,
                   ky + 230 - (t / 20) * 600) for t in range(21)]
    thick_line(d, tail_curve, INK, 168)
    thick_line(d, tail_curve, ORANGE, 144)
    # tail stripes across the curve
    for t in (0.38, 0.62, 0.85):
        x = kx + 255 + math.sin(t * 2.0) * 55 + t * 55
        y = ky + 230 - t * 600
        d.line([(x - 62, y + 14), (x + 62, y - 14)], fill=ORANGE_D, width=28)
    # puffed-fur body: spiky silhouette around a fat oval
    body_cx, body_cy, brx, bry = kx, ky + 60, 300, 320
    pts = []
    spikes = 36
    for i in range(spikes * 2):
        a = math.pi * i / spikes
        rr = 1.075 if i % 2 == 0 else 0.995
        pts.append((body_cx + math.cos(a) * brx * rr, body_cy + math.sin(a) * bry * rr))
    d.polygon(pts, fill=ORANGE, outline=INK)
    d.ellipse([body_cx - brx, body_cy - bry, body_cx + brx, body_cy + bry], fill=ORANGE)
    # belly
    d.ellipse([body_cx - 168, body_cy - 60, body_cx + 168, body_cy + 300], fill=(255, 224, 178))
    # body stripes on sides
    for sx in (-1, 1):
        for j, yy in enumerate((body_cy - 120, body_cy - 10, body_cy + 100)):
            d.line([(body_cx + sx * 215, yy), (body_cx + sx * 292, yy + 34)],
                   fill=ORANGE_D, width=28)
    # front legs straight down, paws together (startled sit)
    for sx in (-1, 1):
        d.rounded_rectangle([body_cx + sx * 118 - 56, body_cy + 130,
                             body_cx + sx * 118 + 56, body_cy + 330], 52,
                            fill=ORANGE_L, outline=INK, width=9)
        for t in (-30, 0, 30):
            d.line([(body_cx + sx * 118 + t, body_cy + 296),
                    (body_cx + sx * 118 + t, body_cy + 330)], fill=INK, width=7)
    # hind paws splayed at base
    for sx in (-1, 1):
        d.ellipse([body_cx + sx * 265 - 105, body_cy + 255,
                   body_cx + sx * 265 + 105, body_cy + 360],
                  fill=ORANGE_L, outline=INK, width=9)
        for t in (-42, 0, 42):
            d.line([(body_cx + sx * 265 + t, body_cy + 322),
                    (body_cx + sx * 265 + t, body_cy + 352)], fill=INK, width=7)

    # head: round, puffed cheeks
    hx, hy, hr = kx, ky - 330, 255
    pts = []
    spikes = 30
    for i in range(spikes * 2):
        a = math.pi * i / spikes
        rr = 1.07 if i % 2 == 0 else 0.99
        pts.append((hx + math.cos(a) * hr * rr, hy + math.sin(a) * hr * 0.94 * rr))
    d.polygon(pts, fill=ORANGE, outline=INK)
    d.ellipse([hx - hr, hy - hr * 0.94, hx + hr, hy + hr * 0.94], fill=ORANGE)
    # ears: tall triangles, inner pink
    for sx in (-1, 1):
        d.polygon([(hx + sx * 205, hy - 150), (hx + sx * 235, hy - 395),
                   (hx + sx * 52, hy - 232)], fill=ORANGE, outline=INK)
        d.polygon([(hx + sx * 178, hy - 190), (hx + sx * 200, hy - 330),
                   (hx + sx * 92, hy - 228)], fill=(255, 168, 178))
    # forehead stripes
    for t in (-78, 0, 78):
        d.line([(hx + t, hy - 215), (hx + t, hy - 160)], fill=ORANGE_D, width=24)
    # muzzle
    d.ellipse([hx - 128, hy + 62, hx + 128, hy + 205], fill=(255, 236, 205))
    # huge wide eyes, tiny pupils looking at alarm (viewer left)
    for sx in (-1, 1):
        ex, ey = hx + sx * 112, hy - 42
        d.ellipse([ex - 84, ey - 96, ex + 84, ey + 96], fill=WHITE, outline=INK, width=10)
        d.ellipse([ex - 52, ey - 52, ex + 30, ey + 30], fill=(120, 190, 90))  # iris shifted left
        d.ellipse([ex - 30, ey - 30, ex + 8, ey + 8], fill=INK)               # tiny pupil
        d.ellipse([ex - 44, ey - 62, ex - 8, ey - 26], fill=WHITE)             # glint
    # nose + tiny shocked 'o' mouth
    d.polygon([(hx - 34, hy + 92), (hx + 34, hy + 92), (hx, hy + 128)], fill=(232, 96, 110), outline=INK)
    d.ellipse([hx - 30, hy + 140, hx + 30, hy + 205], fill=(120, 44, 52), outline=INK, width=8)
    d.ellipse([hx - 16, hy + 172, hx + 16, hy + 200], fill=(240, 130, 140))
    # whiskers, splayed stiff
    for sx in (-1, 1):
        for dy, tilt in ((-6, -46), (34, 0), (74, 46)):
            thick_line(d, [(hx + sx * 105, hy + 108 + dy * 0.4),
                           (hx + sx * 345, hy + 108 + dy + tilt)], INK, 9)
    # shock marks above head
    for (sx, sy) in [(-300, -430), (0, -500), (300, -430)]:
        thick_line(d, [(hx + sx * 0.82, hy + sy * 0.82), (hx + sx, hy + sy)], GOLD_L, 24)

    # ---- overturned empty food bowl on floor ----
    bx, by = 655, 1858
    soft_shadow(img, [bx - 260, by + 60, bx + 260, by + 150], 90, 30)
    d = ImageDraw.Draw(img)
    # scattered kibble
    for (x, y, r) in [(bx - 330, by + 96, 26), (bx - 258, by + 128, 22), (bx + 300, by + 110, 25),
                      (bx + 368, by + 78, 20), (bx + 190, by + 140, 21), (bx - 150, by + 146, 20)]:
        d.ellipse([x - r, y - r * 0.8, x + r, y + r * 0.8], fill=(150, 98, 58), outline=INK, width=6)
    # upside-down bowl: dome with rim at bottom
    d.pieslice([bx - 235, by - 150, bx + 235, by + 150], 180, 360, fill=(72, 160, 200), outline=INK, width=11)
    d.ellipse([bx - 252, by - 26, bx + 252, by + 62], fill=(52, 128, 168), outline=INK, width=11)
    d.ellipse([bx - 252, by - 26, bx + 252, by + 62], outline=INK, width=6)
    # paw print decoration on bowl (no text)
    d.ellipse([bx - 36, by - 86, bx + 36, by - 30], fill=(210, 240, 250))
    for (dx, dy) in [(-62, -92), (-22, -112), (22, -112), (62, -92)]:
        d.ellipse([bx + dx - 18, by + dy - 22, bx + dx + 18, by + dy + 22], fill=(210, 240, 250))
    # highlight
    d.arc([bx - 195, by - 128, bx + 60, by + 90], 170, 250, fill=(190, 232, 248), width=22)
    # one kibble rolling away with motion dots
    d.ellipse([bx + 452, by + 96, bx + 502, by + 138], fill=(150, 98, 58), outline=INK, width=6)
    for i in range(3):
        x = bx + 300 + i * 52
        d.ellipse([x, by + 118, x + 16, by + 134], fill=GOLD_L)

    # warm dawn wash top-right corner glow
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([-500, -700, 900, 500], fill=(255, 170, 90, 46))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(160)))

    final = img.convert("RGB").resize((1024, 1024), Image.LANCZOS)
    final.save(OUT, "PNG", optimize=True)
    print(f"{OUT} {final.size[0]}x{final.size[1]} {os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    main()
