#!/usr/bin/env python3
"""Draw entry.png: 'THE WORLD TODAY' front page for Friday 27 November 2026.

Six verified stories of 27 November 2026, drawn with Pillow and DejaVu fonts.
No photos, no downloaded images. Output: 1024x1024 PNG, under 1 MiB.
Run: python3 render.py  (writes entry.png next to this file)
"""

import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 248, 241)
INK = (17, 17, 17)
BODY = (51, 51, 51)
RED = (178, 34, 34)
RULE = (120, 110, 95)

FDIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FDIR + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def star(d, cx, cy, r, color):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=color)


def pic_eu(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=(0, 51, 153))
    cx, cy, R = x + w // 2, y + h // 2, min(w, h) // 2 - 14
    for i in range(12):
        ang = -math.pi / 2 + i * math.pi / 6
        star(d, cx + R * math.cos(ang), cy + R * math.sin(ang), 7, (255, 204, 0))
    f = SANS_B(46)
    d.text((cx, cy - 4), "\u20ac", font=f, fill=(255, 255, 255), anchor="mm")


def pic_gulf(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=(16, 68, 88))
    d.ellipse([x + w - 58, y + 12, x + w - 16, y + 54], fill=(255, 176, 66))
    d.rectangle([x, y + h * 0.66, x + w, y + h], fill=(8, 42, 56))
    # tanker: hull + containers + bridge
    d.rectangle([x + 24, y + h * 0.50, x + w - 100, y + h * 0.66], fill=(32, 32, 34))
    d.rectangle([x + 36, y + h * 0.38, x + 86, y + h * 0.50], fill=(178, 34, 34))
    d.rectangle([x + 92, y + h * 0.38, x + 138, y + h * 0.50], fill=(255, 204, 0))
    d.rectangle([x + w - 96, y + h * 0.34, x + w - 70, y + h * 0.50], fill=(220, 226, 232))
    d.rectangle([x + w - 92, y + h * 0.40, x + w - 74, y + h * 0.45], fill=(16, 68, 88))


def pic_drones(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=(18, 24, 48))
    for cx, cy, s in ((x + 60, y + 40, 8), (x + 130, y + 30, 6), (x + 96, y + 62, 6)):
        d.rectangle([cx - s, cy - 3, cx + s, cy + 3], fill=(210, 212, 220))
        for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            d.ellipse([cx + dx * (s + 8) - 4, cy + dy * 6 - 4,
                       cx + dx * (s + 8) + 4, cy + dy * 6 + 4], fill=(150, 152, 165))
    ex, ey = x + w - 46, y + h - 40
    star(d, ex, ey, 24, (255, 120, 40))
    star(d, ex, ey, 12, (255, 210, 90))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(60, 60, 70))


def pic_storm(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=(70, 84, 104))
    d.ellipse([x + 22, y + 18, x + 92, y + 60], fill=(220, 226, 232))
    d.ellipse([x + 62, y + 8, x + 142, y + 56], fill=(235, 239, 243))
    d.ellipse([x + 108, y + 22, x + 168, y + 60], fill=(220, 226, 232))
    bolt = [(x + 98, y + 48), (x + 82, y + 68), (x + 94, y + 68),
            (x + 78, y + 84), (x + 106, y + 64), (x + 94, y + 64), (x + 110, y + 48)]
    d.polygon(bolt, fill=(255, 204, 0))


def pic_cyber(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=(12, 30, 58))
    d.ellipse([x + 28, y + 24, x + 84, y + 60], fill=(240, 244, 248))
    d.ellipse([x + 62, y + 12, x + 128, y + 56], fill=(250, 252, 254))
    d.ellipse([x + 104, y + 28, x + 156, y + 60], fill=(240, 244, 248))
    crack = [(x + 96, y + 28), (x + 88, y + 52), (x + 100, y + 64),
             (x + 90, y + 82), (x + 104, y + 64), (x + 112, y + 50), (x + 106, y + 28)]
    d.polygon(crack, fill=(230, 40, 40))
    # padlock, bottom right
    lx, ly = x + w - 58, y + h - 46
    d.arc([lx + 8, ly - 12, lx + 34, ly + 12], 180, 360, fill=(255, 204, 0), width=5)
    d.rounded_rectangle([lx, ly, lx + 42, ly + 30], radius=5, fill=(255, 204, 0))
    d.ellipse([lx + 17, ly + 10, lx + 25, ly + 18], fill=(12, 30, 58))


def pic_ebola(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=(242, 228, 228))
    cx, cy, R = x + w // 2, y + h // 2, 40
    for i in range(12):
        ang = i * math.pi / 6
        d.line([cx + R * math.cos(ang), cy + R * math.sin(ang),
                cx + (R + 18) * math.cos(ang), cy + (R + 18) * math.sin(ang)],
               fill=(178, 34, 34), width=6)
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(178, 34, 34))
    d.rectangle([cx - 6, cy - 20, cx + 6, cy + 20], fill=(255, 255, 255))
    d.rectangle([cx - 20, cy - 6, cx + 20, cy + 6], fill=(255, 255, 255))


PICS = {"eu": pic_eu, "gulf": pic_gulf, "drones": pic_drones,
        "storm": pic_storm, "cyber": pic_cyber, "ebola": pic_ebola}

STORIES = [
    dict(pic="eu", tag="EUROPE — BRUSSELS",
         head="EU summit fails to agree €45bn Ukraine loan",
         body="Leaders end 12 hours of talks with no deal on the 2028–2034 budget or the €45bn loan for Kyiv. 24 states backed the loan, but no final decision until December."),
    dict(pic="gulf", tag="MIDDLE EAST — GULF OF OMAN",
         head="US disables tanker in Iran blockade standoff",
         body="US forces stop the Palau-flagged tanker Pacific Archer at the Iran blockade as Brent nears $98."),
    dict(pic="drones", tag="EUROPE — UKRAINE",
         head="Russia fires 155 drones at Ukraine overnight",
         body="Air defences down 110 of the drones, including 83 jet-powered Shaheds; one man is killed in Zaporizhzhia."),
    dict(pic="storm", tag="UNITED STATES",
         head="Thanksgiving storm leaves 900,000 in the dark",
         body="More than 900,000 lose power coast to coast; New York postpones the Macy's parade for the first time."),
    dict(pic="cyber", tag="UNITED STATES — CYBER",
         head="Hackers breach US Air Force cloud system",
         body="Intruders break into Cloud One, the Air Force platform holding personnel data."),
    dict(pic="ebola", tag="AFRICA — CONGO",
         head="Congo Ebola outbreak passes 12,000 cases",
         body="Confirmed infections reach 12,021 with 5,904 deaths, health officials say — the second-largest Ebola outbreak on record."),
]


def story_block(d, x, y, w, st, head_size=25, body_size=17, pic_h=88):
    PICS[st["pic"]](d, x, y, w, pic_h)
    ty = y + pic_h + 10
    d.text((x, ty), st["tag"], font=SANS_B(15), fill=RED)
    ty += 22
    for ln in wrap(d, st["head"], SERIF_B(head_size), w):
        d.text((x, ty), ln, font=SERIF_B(head_size), fill=INK)
        ty += head_size + 5
    ty += 2
    for ln in wrap(d, st["body"], SERIF(body_size), w):
        d.text((x, ty), ln, font=SERIF(body_size), fill=BODY)
        ty += body_size + 5
    return ty


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36
    cw = W - 2 * mx

    # Masthead
    d.text((W // 2, 28), "THE WORLD TODAY", font=SERIF_B(64), fill=INK, anchor="ma")
    d.line([mx, 112, W - mx, 112], fill=INK, width=3)
    d.line([mx, 118, W - mx, 118], fill=INK, width=1)
    d.text((W // 2, 126), "FRIDAY, 27 NOVEMBER 2026  •  SIX STORIES THAT DEFINED THE DAY",
           font=SANS_B(19), fill=INK, anchor="ma")

    # Lead story: text left, pictogram right
    y = 164
    lead = STORIES[0]
    d.text((mx, y), lead["tag"], font=SANS_B(16), fill=RED)
    ty = y + 28
    for ln in wrap(d, lead["head"], SERIF_B(36), 640):
        d.text((mx, ty), ln, font=SERIF_B(36), fill=INK)
        ty += 42
    ty += 6
    for ln in wrap(d, lead["body"], SERIF(21), 640):
        d.text((mx, ty), ln, font=SERIF(21), fill=BODY)
        ty += 28
    PICS["eu"](d, W - mx - 250, 164, 250, 178)

    # Rule + two-column rows
    d.line([mx, 380, W - mx, 380], fill=RULE, width=2)
    colw = (cw - 28) // 2
    y = 394
    row_h = 224
    for i, st in enumerate(STORIES[1:5]):
        cx = mx + (i % 2) * (colw + 28)
        cy = y + (i // 2) * row_h
        story_block(d, cx, cy, colw, st, head_size=25, body_size=17, pic_h=88)

    # Bottom strip: Ebola, full width
    y = 394 + 2 * row_h + 12
    d.line([mx, y, W - mx, y], fill=RULE, width=2)
    y += 12
    st = STORIES[5]
    PICS["ebola"](d, mx, y, 150, 100)
    tx = mx + 168
    d.text((tx, y), st["tag"], font=SANS_B(15), fill=RED)
    ty = y + 24
    for ln in wrap(d, st["head"], SERIF_B(28), cw - 168):
        d.text((tx, ty), ln, font=SERIF_B(28), fill=INK)
        ty += 34
    ty += 2
    for ln in wrap(d, st["body"], SERIF(19), cw - 168):
        d.text((tx, ty), ln, font=SERIF(19), fill=BODY)
        ty += 25

    # Footer: markets ticker
    fy = H - 40
    d.line([mx, fy, W - mx, fy], fill=RULE, width=1)
    d.text((W // 2, fy + 8),
           "MARKETS:  Brent crude $97.71  •  Gold $3,565  •  Shanghai +3.74%",
           font=SANS_B(16), fill=INK, anchor="ma")

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
