"""Festive greeting cards (Christmas 2026, New Year 2027). Brand colours only, 1080x1350 JPEG.
Drawn at 2x and scaled down for smooth shapes."""
import os, sys, math, random
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from vizz_cards import (FOREST, CARD, SAGE, OFFWHITE, DAYTINT, PINK, DEEPPINK, W, H, M,
                        font, mix, footer, pill)

S = 2  # supersample
R = os.path.join(HERE, "..", "..", "posts") + "/"


def centred(d, y, text, fnt, fill):
    w = d.textlength(text, font=fnt)
    d.text(((W * S - w) / 2, y), text, font=fnt, fill=fill)


def star(d, cx, cy, r, fill, points=5, inner=0.45, rot=-math.pi / 2):
    pts = []
    for i in range(points * 2):
        rr = r if i % 2 == 0 else r * inner
        a = rot + i * math.pi / points
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=fill)


def finish(big, path, theme):
    img = big.resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(img)
    footer(d, theme)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.convert("RGB").save(path, "JPEG", quality=95)
    print("wrote", os.path.basename(path))


def christmas(path):
    random.seed(25)
    big = Image.new("RGB", (W * S, H * S))
    d = ImageDraw.Draw(big)
    for yy in range(H * S):
        d.line([(0, yy), (W * S, yy)], fill=mix(CARD, FOREST, yy / (H * S - 1)))
    # snow: soft glow layer + crisp flakes
    glow = Image.new("RGBA", big.size, (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    flakes = [(random.uniform(0, W * S), random.uniform(0, 1150 * S), random.choice([3, 4, 5, 6, 8, 10]))
              for _ in range(260)]
    flakes = [f for f in flakes if not (600 * S < f[1] < 1120 * S and 200 * S < f[0] < 880 * S)
              and not (120 * S < f[1] < 560 * S and 380 * S < f[0] < 700 * S)][:170]
    for x, y, r in flakes:
        a = 90 if r < 6 else 140
        g.ellipse([x - r * 2, y - r * 2, x + r * 2, y + r * 2], fill=(*OFFWHITE, a // 3))
    glow = glow.filter(ImageFilter.GaussianBlur(6))
    big.paste(glow, (0, 0), glow)
    d = ImageDraw.Draw(big)
    for x, y, r in flakes:
        d.ellipse([x - r, y - r, x + r, y + r], fill=mix(FOREST, OFFWHITE, 0.55 if r < 6 else 0.85))

    # geometric tree: stacked rows of baubles
    cx, top = W * S / 2, 150 * S
    rows = 9
    for i in range(rows):
        y = top + 60 * S + i * 34 * S
        n = i + 1
        span = 30 * S * i
        for j in range(n):
            x = cx - span / 2 + (span / (n - 1) if n > 1 else 0) * j
            r = 11 * S
            col = PINK if (i + j) % 3 == 0 else (OFFWHITE if (i + j) % 3 == 1 else SAGE)
            d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    # trunk
    ty = top + 60 * S + rows * 34 * S - 6 * S
    d.rounded_rectangle([cx - 12 * S, ty, cx + 12 * S, ty + 34 * S], radius=4 * S, fill=DEEPPINK)
    # star on top with glow
    sg = Image.new("RGBA", big.size, (0, 0, 0, 0))
    star(ImageDraw.Draw(sg), cx, top + 14 * S, 46 * S, (*PINK, 170))
    sg = sg.filter(ImageFilter.GaussianBlur(14 * S))
    big.paste(sg, (0, 0), sg)
    d = ImageDraw.Draw(big)
    star(d, cx, top + 14 * S, 34 * S, PINK)

    # words
    y = 610 * S
    centred(d, y, "Merry", font("700", 132 * S), OFFWHITE)
    centred(d, y + 150 * S, "Christmas", font("700", 132 * S), PINK)
    # small divider with stars
    ly = y + 345 * S
    d.rectangle([cx - 170 * S, ly, cx - 40 * S, ly + 2 * S], fill=mix(FOREST, OFFWHITE, 0.4))
    d.rectangle([cx + 40 * S, ly, cx + 170 * S, ly + 2 * S], fill=mix(FOREST, OFFWHITE, 0.4))
    star(d, cx, ly + S, 14 * S, PINK)
    centred(d, ly + 40 * S, "from all of us at Vizz Ads", font("600", 44 * S), OFFWHITE)
    centred(d, ly + 104 * S, "Thank you for a brilliant first year.", font("400", 36 * S),
            mix(FOREST, OFFWHITE, 0.75))
    finish(big, path, "navy")


def new_year(path):
    random.seed(2027)
    big = Image.new("RGB", (W * S, H * S), FOREST)
    d = ImageDraw.Draw(big)
    for yy in range(H * S):
        d.line([(0, yy), (W * S, yy)], fill=mix(FOREST, CARD, yy / (H * S - 1) * 0.8))

    # fireworks: radial bursts with glow
    def burst(cx, cy, r, col, rays=22):
        layer = Image.new("RGBA", big.size, (0, 0, 0, 0))
        l = ImageDraw.Draw(layer)
        for k in range(rays):
            a = 2 * math.pi * k / rays + random.uniform(-0.05, 0.05)
            r0, r1 = r * 0.28, r * random.uniform(0.8, 1.0)
            l.line([(cx + r0 * math.cos(a), cy + r0 * math.sin(a)),
                    (cx + r1 * math.cos(a), cy + r1 * math.sin(a))], fill=(*col, 255), width=4 * S)
            ex, ey = cx + (r1 + 12 * S) * math.cos(a), cy + (r1 + 12 * S) * math.sin(a)
            l.ellipse([ex - 5 * S, ey - 5 * S, ex + 5 * S, ey + 5 * S], fill=(*col, 255))
        gl = layer.filter(ImageFilter.GaussianBlur(10 * S))
        big.paste(gl, (0, 0), gl)
        big.paste(layer, (0, 0), layer)

    burst(250 * S, 250 * S, 150 * S, PINK)
    burst(820 * S, 190 * S, 115 * S, OFFWHITE, 18)
    burst(880 * S, 520 * S, 90 * S, PINK, 16)
    burst(170 * S, 560 * S, 70 * S, mix(PINK, OFFWHITE, 0.5), 14)
    d = ImageDraw.Draw(big)
    # confetti
    for _ in range(90):
        x, y = random.uniform(0, W * S), random.uniform(0, 1180 * S)
        if 630 * S < y < 1150 * S and 150 * S < x < 930 * S:
            continue
        if any(math.hypot(x - bx, y - by) < br for bx, by, br in
               [(250 * S, 250 * S, 175 * S), (820 * S, 190 * S, 140 * S), (880 * S, 520 * S, 115 * S), (170 * S, 560 * S, 95 * S)]):
            continue
        col = random.choice([PINK, DEEPPINK, OFFWHITE, SAGE])
        w, h = random.uniform(8, 16) * S, random.uniform(16, 30) * S
        a = random.uniform(0, math.pi)
        pts = [(x + dx * math.cos(a) - dy * math.sin(a), y + dx * math.sin(a) + dy * math.cos(a))
               for dx, dy in [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]]
        d.polygon(pts, fill=col)

    cx = W * S / 2
    centred(d, 640 * S, "Happy New Year", font("700", 92 * S), OFFWHITE)
    f = font("700", 300 * S)
    centred(d, 720 * S, "2027", f, PINK)
    centred(d, 1080 * S, "Here's to ads that pay their way.", font("600", 40 * S), OFFWHITE)
    finish(big, path, "navy")


if __name__ == "__main__":
    christmas(R + "2026-12-25-merry-christmas/25dec-merry-christmas.jpg")
    new_year(R + "2027-01-01-happy-new-year/01jan-happy-new-year.jpg")
