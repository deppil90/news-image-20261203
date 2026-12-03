#!/usr/bin/env python3
"""Render the news-image-20261203 entry: one image summing up the world news
of Thursday 3 December 2026. Drawn with Pillow into entry.png (1024x1024)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (20, 33, 61)
NAVY2 = (28, 48, 88)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
GREY = (90, 90, 90)
WHITE = (255, 255, 255)
PANEL = (255, 255, 255)
LINE = (200, 192, 175)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


F_TITLE = font("DejaVuSerif-Bold.ttf", 58)
F_SUB = font("DejaVuSans-Bold.ttf", 22)
F_KICK = font("DejaVuSans-Bold.ttf", 17)
F_HEAD = font("DejaVuSans-Bold.ttf", 34)
F_HEAD_SM = font("DejaVuSans-Bold.ttf", 27)
F_BODY = font("DejaVuSans.ttf", 21)
F_BODY_SM = font("DejaVuSans.ttf", 19)
F_TICK = font("DejaVuSans-Bold.ttf", 19)
F_FOOT = font("DejaVuSans.ttf", 16)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, color, width, leading=None):
    lh = leading or int(fnt.size * 1.28)
    for ln in wrap(draw, text, fnt, width):
        draw.text((x, y), ln, font=fnt, fill=color)
        y += lh
    return y


def kicker(draw, x, y, label, color=RED):
    draw.text((x, y), label, font=F_KICK, fill=color)
    return y + 24


def star(draw, cx, cy, r, color):
    import math
    pts = []
    for i in range(10):
        ang = math.pi * i / 5 - math.pi / 2
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=color)


def flag_china(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(222, 41, 16))
    star(draw, x + w * 0.20, y + h * 0.28, h * 0.13, (255, 222, 0))
    for sx, sy in [(0.42, 0.12), (0.52, 0.26), (0.52, 0.44), (0.42, 0.56)]:
        star(draw, x + w * sx, y + h * sy, h * 0.05, (255, 222, 0))


def flag_dprk(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    draw.rectangle([x, y, x + w, y + h * 0.18], fill=(0, 44, 120))
    draw.rectangle([x, y + h * 0.82, x + w, y + h], fill=(0, 44, 120))
    draw.rectangle([x, y + h * 0.18, x + w, y + h * 0.82], fill=(237, 28, 36))
    cx, cy, r = x + w * 0.30, y + h * 0.50, h * 0.20
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255))
    star(draw, cx, cy, r * 0.78, (237, 28, 36))


def draw_flag_pole(draw, x, y, h, flag_fn, fw, fh):
    draw.line([x, y, x, y - h], fill=INK, width=4)
    draw.ellipse([x - 5, y - h - 5, x + 5, y - h + 5], fill=GOLD)
    flag_fn(draw, x + 4, y - h, fw, fh)


def great_hall(draw, x, y, w, h):
    # simple colonnaded hall: base, columns, roof
    draw.rectangle([x, y + h - 14, x + w, y + h], fill=NAVY2)
    for i in range(6):
        cx = x + 12 + i * ((w - 24) // 5)
        draw.rectangle([cx, y + 34, cx + 10, y + h - 14], fill=NAVY2)
    draw.polygon([(x - 6, y + 36), (x + w // 2, y), (x + w + 6, y + 36)], fill=RED)
    draw.rectangle([x - 6, y + 34, x + w + 6, y + 44], fill=NAVY2)


def chart_icon(draw, x, y, w, h, color=NAVY2):
    pts = [(x, y + h * 0.75), (x + w * 0.25, y + h * 0.55), (x + w * 0.5, y + h * 0.65),
           (x + w * 0.75, y + h * 0.30), (x + w, y + h * 0.15)]
    draw.line(pts, fill=color, width=6, joint="curve")
    draw.polygon([(x + w - 14, y + h * 0.15), (x + w, y + h * 0.15 - 14), (x + w + 2, y + h * 0.15 + 10)], fill=color)
    for bx, bh in [(0.05, 0.35), (0.30, 0.55), (0.55, 0.45), (0.80, 0.85)]:
        draw.rectangle([x + w * bx, y + h - h * bh, x + w * (bx + 0.14), y + h], fill=(200, 205, 215))


def burst(draw, cx, cy, r, color):
    import math
    pts = []
    for i in range(24):
        ang = math.pi * i / 12
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=color)


def skyline(draw, x, y, w, h, color=NAVY2):
    import random
    rnd = random.Random(7)
    bx = x
    while bx < x + w:
        bw = rnd.randint(18, 42)
        bh = rnd.randint(int(h * 0.35), int(h * 0.95))
        draw.rectangle([bx, y + h - bh, bx + bw, y + h], fill=color)
        bx += bw + 4


def document_icon(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=WHITE, outline=NAVY2, width=3)
    draw.rectangle([x, y, x + w, y + 26], fill=NAVY2)
    draw.text((x + 8, y + 3), "FILES", font=F_KICK, fill=WHITE)
    for i in range(4):
        ly = y + 42 + i * 20
        draw.line([x + 10, ly, x + w - 10, ly], fill=(150, 150, 150), width=3)
    draw.ellipse([x + w - 52, y + h - 52, x + w - 8, y + h - 8], outline=RED, width=4)
    draw.text((x + w - 40, y + h - 38), "★", font=font("DejaVuSans-Bold.ttf", 22), fill=RED)


def parliament_icon(draw, x, y, w, h):
    draw.pieslice([x + w * 0.30, y, x + w * 0.70, y + h * 0.55], 180, 360, fill=NAVY2)
    draw.rectangle([x + w * 0.28, y + h * 0.28, x + w * 0.72, y + h * 0.34], fill=NAVY2)
    for i in range(5):
        cx = x + w * (0.08 + i * 0.19)
        draw.rectangle([cx, y + h * 0.36, cx + w * 0.07, y + h * 0.92], fill=NAVY2)
    draw.rectangle([x, y + h * 0.92, x + w, y + h], fill=NAVY2)
    draw.rectangle([x + w * 0.47, y - 14, x + w * 0.53, y + 2], fill=GOLD)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 154], fill=GOLD)
    d.text((32, 22), "THE WORLD IN ONE DAY", font=F_TITLE, fill=WHITE)
    d.text((32, 100), "THURSDAY, 3 DECEMBER 2026  •  THE DAY'S WORLD NEWS IN ONE IMAGE",
           font=F_SUB, fill=(255, 214, 90))

    # ---- lead story: Kim in Beijing ----
    lx, ly, lw, lh = 24, 172, 976, 252
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=PANEL, outline=LINE, width=2)
    d.rectangle([lx, ly, lx + lw, ly + 6], fill=RED)
    tx = lx + 24
    y = ly + 20
    y = kicker(d, tx, y, "LEAD  •  ASIA")
    d.text((tx, y), "KIM IN BEIJING", font=F_HEAD, fill=INK)
    y += 46
    y = text_block(d, tx, y,
                   "North Korea's Kim Jong Un makes his first state visit to "
                   "China in 15 years. Xi Jinping welcomes him in Beijing as "
                   "the two pledge closer ties.", F_BODY, INK, 560)
    # illustration: flags + hall, right side
    ix = lx + 620
    draw_flag_pole(d, ix + 30, ly + 215, 120, flag_china, 92, 62)
    draw_flag_pole(d, ix + 210, ly + 215, 120, flag_dprk, 92, 62)
    great_hall(d, ix + 40, ly + 168, 250, 48)

    # ---- 2x2 grid ----
    gy, gh, gw, gap = 440, 216, 482, 12
    gx0, gx1 = 24, 24 + gw + gap

    def story(x, y, kick, head, body, icon_fn):
        d.rectangle([x, y, x + gw, y + gh], fill=PANEL, outline=LINE, width=2)
        d.rectangle([x, y, x + gw, y + 5], fill=NAVY2)
        tx2 = x + 18
        yy = y + 16
        yy = kicker(d, tx2, yy, kick)
        d.text((tx2, yy), head, font=F_HEAD_SM, fill=INK)
        yy += 38
        text_block(d, tx2, yy, body, F_BODY_SM, INK, 300)
        icon_fn(d, x + 330, y + 92, 130, 100)

    story(gx0, gy, "BUSINESS  •  OBITUARY", "BUFFETT DIES AT 96",
          "Berkshire Hathaway chief Warren Buffett dies aged 96. "
          "Tributes pour in from Obama, Clinton and world markets.",
          lambda dd, x, y, w, h: chart_icon(dd, x, y, w, h))
    story(gx1, gy, "EUROPE  •  WAR IN UKRAINE", "KYIV UNDER FIRE",
          "Russian strikes kill 25 across Ukraine. The German embassy "
          "in Kyiv is damaged in the attack.",
          lambda dd, x, y, w, h: (skyline(dd, x, y + 30, w, h - 30),
                                  burst(dd, x + w // 2, y + 22, 26, RED)))
    story(gx0, gy + gh + gap, "USA  •  POLITICS", "EPSTEIN FILES VOTE",
          "The US House approves a bill to publish more files "
          "related to Jeffrey Epstein.",
          lambda dd, x, y, w, h: document_icon(dd, x + 15, y, w - 30, h))
    story(gx1, gy + gh + gap, "INDIA  •  PARLIAMENT", "INDIA REDRAWS MAP",
          "Lok Sabha passes the Delimitation Bill: 850 seats in "
          "Parliament, a third reserved for women.",
          lambda dd, x, y, w, h: parliament_icon(dd, x + 10, y + 10, w - 20, h - 20))

    # ---- markets ticker ----
    ty = 900
    d.rectangle([0, ty, W, ty + 56], fill=NAVY)
    tick = ("MARKETS:  Yen past 160 per dollar  •  Sensex −852 to 83,630  •  "
            "Brent above $96  •  UK EVs 34.3% of sales")
    tf = F_TICK
    while d.textlength(tick, font=tf) > W - 48 and tf.size > 14:
        tf = font("DejaVuSans-Bold.ttf", tf.size - 1)
    d.text((24, ty + 15), tick, font=tf, fill=WHITE)

    # ---- footer ----
    d.text((24, 972), "Sources: Reuters, AP, national wires — 3 December 2026.",
           font=F_FOOT, fill=GREY)
    d.text((24, 994), "One-day news image • make.fun entry by @d-nagib-blog",
           font=F_FOOT, fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
