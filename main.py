"""World's worst alarm clock vs a sleeping cat. Pure PIL, no text/numerals.

Drawn at 4x supersample, downscaled to 1024x1024 PNG at /output/entry.png.
"""
import math
import os

from PIL import Image, ImageDraw

S = 4  # supersample factor
W = H = 1024 * S


def xy(*pts):
    return [(x * S, y * S) for x, y in pts]


def box(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def lw(w):
    return max(1, int(w * S))


INK = (43, 36, 64)
SKY_TOP = (135, 206, 250)
SKY_BOT = (255, 243, 205)
FLOOR = (244, 197, 141)
RUG = (239, 121, 138)
SUN = (255, 205, 40)
CLOCK_RED = (232, 72, 72)
CLOCK_DARK = (183, 44, 54)
FACE = (255, 252, 240)
CAT = (247, 148, 49)
CAT_DARK = (217, 111, 30)
CAT_LIGHT = (255, 190, 110)
PILLOW = (126, 184, 232)
PILLOW_D = (94, 152, 205)
SWEAT = (84, 180, 240)
WOOD = (176, 118, 66)
BUCKET = (150, 162, 178)
BUCKET_D = (110, 122, 140)


def main():
    img = Image.new("RGB", (W, H), SKY_BOT)
    d = ImageDraw.Draw(img, "RGBA")

    # Sky gradient
    for y in range(int(760 * S)):
        t = y / (760 * S)
        c = tuple(int(SKY_TOP[i] + (SKY_BOT[i] - SKY_TOP[i]) * t) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    # Floor + rug
    d.rectangle(box(0, 760, 1024, 1024), fill=FLOOR)
    d.ellipse(box(60, 800, 980, 1000), fill=RUG)
    d.ellipse(box(110, 828, 930, 972), outline=(255, 255, 255, 160), width=lw(6))

    # Sun already high (top right) with rays
    sx, sy, sr = 880, 130, 72
    for a in range(0, 360, 30):
        r0, r1 = sr + 16, sr + 46
        d.line(xy((sx + r0 * math.cos(math.radians(a)), sy + r0 * math.sin(math.radians(a))),
                  (sx + r1 * math.cos(math.radians(a)), sy + r1 * math.sin(math.radians(a)))),
               fill=SUN, width=lw(13))
    d.ellipse(box(sx - sr, sy - sr, sx + sr, sy + sr), fill=SUN, outline=(240, 170, 20), width=lw(6))
    # a couple of small clouds
    for cx, cy, s in [(150, 110, 1.0), (560, 80, 0.7)]:
        for dx, dy, r in [(-55, 8, 34), (0, -12, 46), (58, 8, 36)]:
            d.ellipse(box(cx + (dx - r) * s, cy + (dy - r) * s, cx + (dx + r) * s, cy + (dy + r) * s),
                      fill=(255, 255, 255, 225))

    # ---------- Pillow + sleeping orange cat (right) ----------
    d.rounded_rectangle(box(560, 690, 985, 855), radius=70 * S, fill=PILLOW, outline=PILLOW_D, width=lw(7))
    d.rounded_rectangle(box(590, 712, 955, 832), radius=55 * S, outline=(255, 255, 255, 140), width=lw(5))
    # curled body
    d.ellipse(box(600, 585, 950, 790), fill=CAT, outline=CAT_DARK, width=lw(7))
    # body stripes
    for i, x in enumerate([700, 765, 830, 890]):
        d.arc(box(x - 55, 585 + i * 6, x + 55, 720), start=300, end=60, fill=CAT_DARK, width=lw(11))
    # tail wrapping around front
    d.arc(box(615, 640, 945, 815), start=15, end=175, fill=CAT_DARK, width=lw(30))
    d.arc(box(615, 640, 945, 815), start=15, end=175, fill=CAT, width=lw(20))
    for a in (45, 80, 115, 150):
        tx = 780 + 165 * math.cos(math.radians(a))
        ty = 727 + 87 * math.sin(math.radians(a))
        d.line(xy((tx - 7, ty - 9), (tx + 7, ty + 9)), fill=CAT_DARK, width=lw(8))
    # head resting left side of body
    hx, hy, hr = 665, 615, 92
    for sgn in (-1, 1):  # ears
        d.polygon(xy((hx + sgn * 62, hy - 55), (hx + sgn * 92, hy - 128), (hx + sgn * 18, hy - 88)),
                  fill=CAT, outline=CAT_DARK, width=lw(6))
        d.polygon(xy((hx + sgn * 58, hy - 66), (hx + sgn * 78, hy - 108), (hx + sgn * 30, hy - 84)),
                  fill=(255, 183, 197))
    d.ellipse(box(hx - hr, hy - hr, hx + hr, hy + hr), fill=CAT, outline=CAT_DARK, width=lw(7))
    for dx in (-34, 0, 34):  # forehead stripes
        d.line(xy((hx + dx, hy - 88), (hx + dx, hy - 58)), fill=CAT_DARK, width=lw(9))
    d.ellipse(box(hx - 52, hy + 18, hx + 52, hy + 82), fill=CAT_LIGHT)  # muzzle
    d.polygon(xy((hx - 13, hy + 34), (hx + 13, hy + 34), (hx, hy + 50)), fill=(232, 96, 120))  # nose
    d.arc(box(hx - 30, hy + 38, hx, hy + 68), start=10, end=110, fill=INK, width=lw(5))
    d.arc(box(hx, hy + 38, hx + 30, hy + 68), start=70, end=170, fill=INK, width=lw(5))
    # closed peaceful eye (right one visible; left covered by paw)
    d.arc(box(hx + 22, hy - 18, hx + 66, hy + 14), start=15, end=165, fill=INK, width=lw(7))
    # paw draped over left eye
    d.line(xy((hx - 95, hy + 95), (hx - 42, hy - 8)), fill=CAT_DARK, width=lw(58))  # outline pass
    d.line(xy((hx - 95, hy + 95), (hx - 42, hy - 8)), fill=CAT, width=lw(46))
    d.ellipse(box(hx - 82, hy - 46, hx + 2, hy + 26), fill=CAT_LIGHT, outline=CAT_DARK, width=lw(8))
    for dx in (-62, -42, -22):
        d.line(xy((hx + dx, hy + 16), (hx + dx, hy - 8)), fill=CAT_DARK, width=lw(6))
    # dream bubble: tiny fish (no letters allowed)
    d.ellipse(box(520, 430, 548, 458), outline=(120, 160, 200), width=lw(5), fill=(255, 255, 255, 200))
    d.ellipse(box(545, 385, 585, 425), outline=(120, 160, 200), width=lw(5), fill=(255, 255, 255, 200))
    d.ellipse(box(585, 290, 745, 400), outline=(120, 160, 200), width=lw(6), fill=(255, 255, 255, 235))
    fx, fy = 655, 345
    d.ellipse(box(fx - 52, fy - 26, fx + 34, fy + 26), fill=(96, 165, 250))
    d.polygon(xy((fx + 30, fy), (fx + 66, fy - 30), (fx + 66, fy + 30)), fill=(59, 130, 246))
    d.ellipse(box(fx - 40, fy - 10, fx - 24, fy + 6), fill=INK)

    # ---------- Exhausted alarm clock (left-centre) ----------
    cx, cy, cr = 300, 540, 185
    # legs
    for sgn in (-1, 1):
        d.line(xy((cx + sgn * 105, cy + 150), (cx + sgn * 145, cy + 245)), fill=CLOCK_DARK, width=lw(26))
        d.ellipse(box(cx + sgn * 145 - 34, cy + 232, cx + sgn * 145 + 34, cy + 262), fill=CLOCK_DARK)
    # bells + hammer
    for sgn in (-1, 1):
        bx, by = cx + sgn * 140, cy - 185
        d.line(xy((cx + sgn * 80, cy - 140), (bx, by + 30)), fill=CLOCK_DARK, width=lw(20))
        d.pieslice(box(bx - 78, by - 62, bx + 78, by + 62), start=180 if sgn < 0 else 180, end=360,
                   fill=CLOCK_RED, outline=CLOCK_DARK, width=lw(7))
        d.ellipse(box(bx - 78, by - 10, bx + 78, by + 14), fill=CLOCK_DARK)
    d.line(xy((cx, cy - 175), (cx + 26, cy - 238)), fill=CLOCK_DARK, width=lw(14))
    d.ellipse(box(cx + 8, cy - 262, cx + 48, cy - 222), fill=CLOCK_DARK)
    # body + face
    d.ellipse(box(cx - cr, cy - cr, cx + cr, cy + cr), fill=CLOCK_RED, outline=CLOCK_DARK, width=lw(8))
    fr = cr - 34
    d.ellipse(box(cx - fr, cy - fr, cx + fr, cy + fr), fill=FACE, outline=CLOCK_DARK, width=lw(6))
    # tick marks only (no numerals)
    for i in range(12):
        a = math.radians(i * 30 - 90)
        big = i % 3 == 0
        r0 = fr - (34 if big else 22)
        d.line(xy((cx + r0 * math.cos(a), cy + r0 * math.sin(a)),
                  (cx + (fr - 8) * math.cos(a), cy + (fr - 8) * math.sin(a))),
               fill=INK, width=lw(11 if big else 7))
    # hands: late morning, sun already high
    for ang, ln, wdt in [(-55, 92, 17), (58, 128, 13)]:
        a = math.radians(ang - 90)
        d.line(xy((cx, cy - 58), (cx + ln * math.cos(a), cy - 58 + ln * math.sin(a))), fill=INK, width=lw(wdt))
    d.ellipse(box(cx - 14, cy - 72, cx + 14, cy - 44), fill=CLOCK_RED, outline=INK, width=lw(4))
    # exhausted half-closed eyes with bags
    for sgn in (-1, 1):
        ex = cx + sgn * 62
        d.ellipse(box(ex - 30, cy - 6, ex + 30, cy + 40), fill=(255, 255, 255), outline=INK, width=lw(5))
        d.ellipse(box(ex - 11, cy + 8, ex + 11, cy + 34), fill=INK)  # droopy pupil low
        d.chord(box(ex - 32, cy - 14, ex + 32, cy + 34), start=180, end=360, fill=FACE, outline=INK, width=lw(5))
        d.arc(box(ex - 34, cy + 26, ex + 34, cy + 62), start=20, end=160, fill=(150, 130, 170), width=lw(6))
        # raised worried brow
        d.line(xy((ex - 34, cy - 34), (ex + 30, cy - 48)), fill=INK, width=lw(9))
    # wide shouting mouth
    d.ellipse(box(cx - 52, cy + 62, cx + 52, cy + 152), fill=(120, 30, 40), outline=INK, width=lw(6))
    d.ellipse(box(cx - 34, cy + 112, cx + 34, cy + 148), fill=(240, 110, 130))  # tongue
    d.rectangle(box(cx - 40, cy + 64, cx + 40, cy + 84), fill=(255, 255, 255))  # teeth
    # sweat drops flying off
    for dx, dy, s in [(-215, -120, 1.0), (-240, -30, 0.8), (215, -140, 0.9), (238, -40, 0.7), (-190, 60, 0.7)]:
        px, py = cx + dx, cy + dy
        d.polygon(xy((px, py - 34 * s), (px - 17 * s, py + 12 * s), (px + 17 * s, py + 12 * s)), fill=SWEAT)
        d.ellipse(box(px - 17 * s, py - 4 * s, px + 17 * s, py + 26 * s), fill=SWEAT)
    # left arm raised with drumstick
    d.line(xy((cx - 165, cy + 40), (cx - 222, cy - 60)), fill=CLOCK_DARK, width=lw(30))
    d.ellipse(box(cx - 252, cy - 92, cx - 194, cy - 34), fill=FACE, outline=INK, width=lw(5))
    d.line(xy((cx - 228, cy - 70), (cx - 252, cy - 190)), fill=WOOD, width=lw(16))
    d.ellipse(box(cx - 284, cy - 238, cx - 224, cy - 176), fill=WOOD, outline=(140, 90, 45), width=lw(5))
    # right arm holding an empty bucket (tipped, nothing inside)
    d.line(xy((cx + 165, cy + 55), (cx + 245, cy + 130)), fill=CLOCK_DARK, width=lw(30))
    d.ellipse(box(cx + 218, cy + 104, cx + 276, cy + 162), fill=FACE, outline=INK, width=lw(5))
    bx0, by0 = cx + 205, cy + 150
    d.polygon(xy((bx0, by0), (bx0 + 130, by0), (bx0 + 112, by0 + 118), (bx0 + 18, by0 + 118)),
              fill=BUCKET, outline=BUCKET_D, width=lw(6))
    d.ellipse(box(bx0, by0 - 20, bx0 + 130, by0 + 20), fill=(70, 80, 96), outline=BUCKET_D, width=lw(6))
    d.arc(box(bx0 + 8, by0 - 78, bx0 + 122, by0 + 26), start=180, end=360, fill=BUCKET_D, width=lw(8))
    d.line(xy((bx0 + 22, by0 + 42), (bx0 + 108, by0 + 42)), fill=BUCKET_D, width=lw(7))

    # Sound waves blasting from clock toward the cat
    for r, alpha in [(70, 255), (112, 210), (154, 160)]:
        d.arc(box(cx + 150 - r, cy - 30 - r, cx + 150 + r, cy - 30 + r),
              start=-48, end=48, fill=(232, 72, 72, alpha), width=lw(15))
    # motion lines by the bells
    for dx, dy in [(-255, -215), (-285, -150)]:
        d.line(xy((cx + dx, cy + dy), (cx + dx * 1.14, cy + dy - 26)), fill=CLOCK_DARK, width=lw(10))

    out = img.resize((1024, 1024), Image.LANCZOS)
    os.makedirs("/output", exist_ok=True)
    out.save("/output/entry.png", optimize=True)
    print("saved", out.size, os.path.getsize("/output/entry.png"))


if __name__ == "__main__":
    main()
