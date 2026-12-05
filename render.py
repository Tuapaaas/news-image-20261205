#!/usr/bin/env python3
"""Draw the front page of 5 December 2026 world news as a 1024x1024 PNG.

Newspaper style: masthead with the date, one lead story, four stories in a
2x2 grid, and an "also today" strip. All text and pictograms are drawn with
Pillow; no external assets, no network.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 229)
INK = (26, 26, 26)
RED = (185, 28, 28)
BLUE = (29, 78, 216)
ORANGE = (234, 88, 12)
TEAL = (13, 148, 136)
GREY = (90, 86, 76)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to a pixel width."""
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


def draw_centered(draw, cx, y, text, fnt, fill=INK):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)


def rule(draw, y, x0=40, x1=984, w=3, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=w)


def draw_explosion(draw, cx, cy, r, fill=ORANGE):
    pts = []
    import math
    for i in range(16):
        ang = math.pi * 2 * i / 16
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=fill)
    draw.ellipse([cx - r * 0.28, cy - r * 0.28, cx + r * 0.28, cy + r * 0.28],
                 fill=(250, 204, 21))


def draw_skyline(draw, x, y, w, h, fill=INK):
    # Simple city blocks with lit windows.
    blocks = [(0, 0.55, 0.22), (0.24, 0.35, 0.20), (0.46, 0.65, 0.24),
              (0.72, 0.45, 0.26)]
    for bx, bh, bw in blocks:
        x0 = x + bx * w
        x1 = x0 + bw * w
        y0 = y + h - bh * h
        draw.rectangle([x0, y0, x1, y + h], fill=fill)
        for wy in range(3):
            for wx in range(2):
                wx0 = x0 + 6 + wx * (bw * w - 12) / 2
                wy0 = y0 + 8 + wy * 16
                draw.rectangle([wx0, wy0, wx0 + 7, wy0 + 8], fill=(250, 204, 21))


def draw_percent_arrow(draw, x, y, s):
    fnt = font(SANS_B, s)
    draw.text((x, y), "%", font=fnt, fill=RED)
    # Up arrow beside it.
    ax = x + s * 0.95
    draw.polygon([(ax + 22, y + 8), (ax + 42, y + 34), (ax + 30, y + 34),
                  (ax + 30, y + 78), (ax + 14, y + 78), (ax + 14, y + 34),
                  (ax + 2, y + 34)], fill=TEAL)


def draw_flags(draw, x, y, w, h):
    # Two small flags side by side: China (red, stars) and North Korea.
    draw.rectangle([x, y, x + w // 2 - 6, y + h], fill=(222, 0, 0))
    draw.rectangle([x + w // 2 + 6, y, x + w, y + h], fill=(2, 74, 173))
    # China: one big star.
    cx, cy = x + (w // 2 - 6) // 2, y + h // 2
    draw.text((cx - 12, cy - 14), "*", font=font(SANS_B, 30), fill=(255, 222, 0))
    # North Korea: white circle with red star, stripe.
    nx = x + w // 2 + 6 + (w // 2 - 6) // 2
    draw.ellipse([nx - 14, cy - 14, nx + 14, cy + 14], fill=(255, 255, 255))
    draw.text((nx - 9, cy - 13), "*", font=font(SANS_B, 24), fill=RED)
    draw.rectangle([x + w // 2 + 6, y + h - 8, x + w, y + h], fill=RED)


def draw_wheat(draw, cx, y, h):
    draw.line([(cx, y), (cx, y + h)], fill=(180, 130, 20), width=5)
    for i in range(4):
        gy = y + 8 + i * 16
        draw.ellipse([cx - 22, gy, cx - 6, gy + 12], fill=(217, 160, 40))
        draw.ellipse([cx + 6, gy, cx + 22, gy + 12], fill=(217, 160, 40))
    draw.ellipse([cx - 7, y - 8, cx + 7, y + 8], fill=(217, 160, 40))


def draw_rain_tent(draw, x, y, w, h):
    # Cloud.
    draw.ellipse([x + 8, y + 6, x + 52, y + 34], fill=(100, 116, 139))
    draw.ellipse([x + 34, y, x + 82, y + 30], fill=(100, 116, 139))
    draw.ellipse([x + 60, y + 10, x + 96, y + 36], fill=(100, 116, 139))
    # Rain drops.
    for dx in (x + 18, x + 44, x + 70):
        draw.line([(dx, y + 44), (dx - 4, y + 58)], fill=BLUE, width=5)
    # Tent.
    draw.polygon([(x + 12, y + h), (x + w // 2, y + h - 34),
                  (x + w - 12, y + h)], fill=(234, 88, 12))
    draw.polygon([(x + w // 2 - 10, y + h), (x + w // 2, y + h - 20),
                  (x + w // 2 + 10, y + h)], fill=(246, 241, 229))


def draw_rook(draw, cx, y, s):
    # Chess rook: crenellated top, tapered body, base.
    u = s / 100.0
    draw.rectangle([cx - 30 * u, y, cx - 16 * u, y + 14 * u], fill=INK)
    draw.rectangle([cx - 7 * u, y, cx + 7 * u, y + 14 * u], fill=INK)
    draw.rectangle([cx + 16 * u, y, cx + 30 * u, y + 14 * u], fill=INK)
    draw.rectangle([cx - 30 * u, y + 14 * u, cx + 30 * u, y + 20 * u], fill=INK)
    draw.polygon([(cx - 24 * u, y + 20 * u), (cx + 24 * u, y + 20 * u),
                  (cx + 34 * u, y + 78 * u), (cx - 34 * u, y + 78 * u)], fill=INK)
    draw.rectangle([cx - 38 * u, y + 78 * u, cx + 38 * u, y + 92 * u], fill=INK)


def draw_paw(draw, cx, cy, s):
    u = s / 60.0
    draw.ellipse([cx - 16 * u, cy + 2 * u, cx + 16 * u, cy + 26 * u], fill=INK)
    for dx, dy in ((-24, -14), (-8, -22), (8, -22), (24, -14)):
        draw.ellipse([cx + dx * u - 7 * u, cy + dy * u - 7 * u,
                      cx + dx * u + 7 * u, cy + dy * u + 7 * u], fill=INK)


def draw_sun_wave(draw, cx, cy, r):
    import math
    for i in range(8):
        ang = math.pi * 2 * i / 8
        x0 = cx + (r + 4) * math.cos(ang)
        y0 = cy + (r + 4) * math.sin(ang)
        x1 = cx + (r + 18) * math.cos(ang)
        y1 = cy + (r + 18) * math.sin(ang)
        draw.line([(x0, y0), (x1, y1)], fill=ORANGE, width=5)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(250, 204, 21))
    for i, yy in enumerate((cy + r + 26, cy + r + 36)):
        draw.arc([cx - r - 6, yy - 8, cx + r + 6, yy + 8], 0, 180, fill=BLUE, width=4)


def story_block(draw, x, y, w, h, kicker, headline, summary, pic_fn):
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    pad = 16
    kx, ky = x + pad, y + 12
    draw.text((kx, ky), kicker, font=font(SANS_B, 22), fill=RED)
    # Headline, wrapped, up to 2 lines.
    hf = font(SANS_B, 30)
    lines = wrap(draw, headline, hf, w - pad * 2 - 110)
    hy = ky + 34
    for ln in lines[:2]:
        draw.text((kx, hy), ln, font=hf, fill=INK)
        hy += 36
    # Summary, wrapped, up to 3 lines.
    sf = font(SANS, 22)
    slines = wrap(draw, summary, sf, w - pad * 2 - 110)
    sy = hy + 6
    for ln in slines[:3]:
        draw.text((kx, sy), ln, font=sf, fill=INK)
        sy += 28
    # Pictogram on the right.
    pic_fn(x + w - 108, y + 22, 92)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    draw_centered(d, W // 2, 18, "THE WORLD TODAY", font(SERIF_B, 78))
    rule(d, 108, w=4)
    draw_centered(d, W // 2, 122, "SATURDAY  5  DECEMBER  2026",
                  font(SANS_B, 44), fill=RED)
    rule(d, 178, w=2)
    draw_centered(d, W // 2, 188,
                  "One day's world news  \u2022  World Soil Day  \u2022  International Volunteer Day",
                  font(SANS, 22), fill=GREY)

    # ---- Lead story: Kyiv ----
    lx, ly, lw, lh = 40, 224, 944, 196
    d.rectangle([lx, ly, lx + lw, ly + lh], outline=INK, width=3)
    d.text((lx + 18, ly + 12), "UKRAINE  \u2014  LEAD STORY",
           font=font(SANS_B, 22), fill=RED)
    hf = font(SANS_B, 46)
    d.text((lx + 18, ly + 44), "RUSSIAN STRIKES HIT KYIV", font=hf, fill=INK)
    d.text((lx + 18, ly + 96), "25 KILLED, GERMAN EMBASSY HIT",
           font=font(SANS_B, 34), fill=INK)
    sf = font(SANS, 24)
    for i, ln in enumerate(wrap(d, "Airstrikes kill 25 in the capital; Berlin summons Russia's envoy.",
                                sf, 620)):
        d.text((lx + 18, ly + 136 + i * 28), ln, font=sf, fill=INK)
    draw_skyline(d, lx + 660, ly + 96, 150, 84)
    draw_explosion(d, lx + 812, ly + 66, 46)

    # ---- 2x2 grid of stories ----
    gy, gh, gw = 440, 208, 462
    gx = [40, 522]
    story_block(d, gx[0], gy, gw, gh, "INDIA \u2014 ECONOMY",
                "RBI LIFTS RATE TO 6%",
                "Repo rate up 50 points to tame inflation; home loan EMIs set to rise.",
                lambda x, y, s: draw_percent_arrow(d, x, y + 18, 56))
    story_block(d, gx[1], gy, gw, gh, "CHINA \u2014 DIPLOMACY",
                "KIM ENDS CHINA VISIT",
                "North Korea's leader wraps his first state visit after talks with Xi.",
                lambda x, y, s: draw_flags(d, x, y + 34, 96, 58))
    story_block(d, gx[0], gy + gh + 16, gw, gh, "AFRICA \u2014 AID",
                "UN SEEKS $2.8BN FOR HORN",
                "Appeal to fight hunger and famine risk across the Horn of Africa.",
                lambda x, y, s: draw_wheat(d, x + 46, y + 30, 90))
    story_block(d, gx[1], gy + gh + 16, gw, gh, "GAZA \u2014 CRISIS",
                "RAINS FLOOD GAZA CAMPS",
                "Winter downpours swamp the tents of displaced families.",
                lambda x, y, s: draw_rain_tent(d, x, y + 26, 96, 96))

    # ---- Chess strip ----
    cy0 = 880
    d.rectangle([40, cy0, 984, cy0 + 54], outline=INK, width=2)
    draw_rook(d, 84, cy0 + 4, 46)
    d.text((128, cy0 + 4), "CHESS \u2014 WORLD TITLE",
           font=font(SANS_B, 22), fill=RED)
    d.text((128, cy0 + 30),
           "Gukesh draws Game 9 in 41 moves; Sindarov still leads by two.",
           font=font(SANS, 22), fill=INK)

    # ---- Also today ----
    ay = 946
    d.text((40, ay), "ALSO TODAY:", font=font(SANS_B, 20), fill=RED)
    d.text((180, ay), "Cheetah cubs at Kuno \u2014 four born; India's total now 66.",
           font=font(SANS, 20), fill=INK)
    draw_paw(d, 158, ay + 8, 22)
    d.ellipse([150, ay + 32, 166, ay + 48], fill=ORANGE)
    d.text((180, ay + 26), "El Ni\u00f1o to last into 2027, WMO warns of more extreme weather.",
           font=font(SANS, 20), fill=INK)
    d.text((40, ay + 52), "Sources: Reuters \u00b7 BBC \u00b7 Al Jazeera \u00b7 The Hindu \u00b7 Times of India",
           font=font(SANS, 16), fill=GREY)

    img.save("entry.png", "PNG", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
