#!/usr/bin/env python3
"""Draw entry.png at build time only (Pillow). Scene: an orange tabby sits
perfectly calm beside a freshly tipped coffee mug, wide innocent eyes on
the viewer, a tilted halo overhead -- while one raised paw still drips
coffee and a trail of coffee paw-prints leads from the spill to the cat."""
import math
from PIL import Image, ImageDraw

S = 2                      # supersample factor; canvas is 1024 * S
W = 1024 * S
img = Image.new("RGB", (W, W), (247, 232, 201))
d = ImageDraw.Draw(img, "RGBA")

INK = (74, 44, 28)         # warm dark-brown outline
ORANGE = (242, 150, 62)
ORANGE_D = (214, 112, 38)
CREAM = (255, 240, 214)
PINK = (244, 150, 150)
TEAL = (14, 124, 134)
TEAL_D = (9, 92, 102)
COFFEE = (92, 50, 24)
COFFEE_D = (64, 33, 15)


def sc(box):
    return [v * S for v in box]


def ell(box, **kw):
    d.ellipse(sc(box), **kw)


def poly(pts, **kw):
    d.polygon([(x * S, y * S) for x, y in pts], **kw)


def line(pts, fill, width):
    d.line([(x * S, y * S) for x, y in pts], fill=fill, width=width * S,
           joint="curve")


def arc(box, a0, a1, fill, width):
    d.arc(sc(box), a0, a1, fill=fill, width=width * S)


def rrect(box, r, **kw):
    d.rounded_rectangle(sc(box), radius=r * S, **kw)


def blob(cx, cy, rx, ry, wobble, seed, **kw):
    pts = []
    for i in range(48):
        t = 2 * math.pi * i / 48
        r = 1 + wobble * math.sin(3 * t + seed) + 0.5 * wobble * math.sin(5 * t + seed * 2)
        pts.append((cx + rx * r * math.cos(t), cy + ry * r * math.sin(t)))
    poly(pts, **kw)
    return pts


# ---------- room: wall, spotlight, table ----------
for i in range(160):  # soft vertical wall gradient
    y = i * W // 160
    t = i / 160
    d.rectangle([0, y, W, y + W // 160 + 1],
                fill=(int(250 - 14 * t), int(236 - 22 * t), int(206 - 30 * t)))
ell([70, 40, 700, 670], fill=(255, 246, 205, 110))          # warm spotlight
# picture frame on the wall, far right (quiet set dressing)
rrect([812, 84, 972, 252], 10, fill=(255, 250, 238), outline=INK, width=7 * S)
ell([842, 138, 936, 206], fill=(96, 168, 178))            # framed fish
poly([(922, 172), (958, 138), (958, 206)], fill=(70, 140, 152))
ell([858, 158, 876, 176], fill=(255, 255, 255))
ell([864, 164, 874, 174], fill=INK)
arc([892, 150, 926, 196], 90, 270, (70, 140, 152), 6)
for bx, by in ((852, 116), (884, 104), (918, 120)):
    ell([bx, by, bx + 14, by + 14], outline=(150, 190, 200), width=4 * S)
# table
d.rectangle([0, 688 * S, W, W], fill=(176, 118, 66))
d.rectangle([0, 688 * S, W, 706 * S], fill=(198, 140, 82))
for yy in (770, 856, 942):
    line([(0, yy), (1024, yy)], (150, 98, 52), 5)
for xx, yy in ((120, 730), (520, 812), (880, 900), (260, 978), (700, 742)):
    arc([xx, yy, xx + 90, yy + 26], 0, 180, (150, 98, 52), 4)

# ---------- coffee spill (under everything on the table) ----------
blob(782, 884, 192, 78, 0.13, 1.7, fill=COFFEE, outline=COFFEE_D, width=5 * S)
blob(736, 858, 138, 50, 0.12, 4.1, fill=(112, 63, 30))
ell([668, 820, 830, 862], fill=(146, 90, 48, 130))          # sheen
for cx, cy, r in ((958, 806, 13), (986, 852, 9), (930, 772, 8),
                  (612, 916, 10), (566, 876, 7), (990, 916, 11)):
    ell([cx - r, cy - r * 0.7, cx + r, cy + r * 0.7], fill=COFFEE)
# splash arcs flying off the spill
for box, a0, a1 in (([884, 742, 972, 830], 300, 30), ([906, 712, 1006, 812], 305, 15)):
    arc(box, a0, a1, COFFEE, 7)

# trail of coffee paw-prints: from the spill, straight to the cat
def paw_print(cx, cy, size, ang, alpha=235):
    layer = Image.new("RGBA", (int(size * 3 * S), int(size * 3 * S)), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    c = size * 1.5 * S
    col = COFFEE + (alpha,)
    ld.ellipse([c - size * 0.52 * S, c - size * 0.10 * S,
                c + size * 0.52 * S, c + size * 0.72 * S], fill=col)
    for dx, dy, r in ((-0.62, -0.42, 0.26), (-0.22, -0.62, 0.28),
                      (0.22, -0.62, 0.28), (0.62, -0.42, 0.26)):
        ld.ellipse([c + (dx - r) * size * S, c + (dy - r) * size * S,
                    c + (dx + r) * size * S, c + (dy + r) * size * S], fill=col)
    layer = layer.rotate(ang, resample=Image.BICUBIC, expand=True)
    img.paste(layer, (int(cx * S - layer.width / 2), int(cy * S - layer.height / 2)), layer)


paw_print(664, 968, 34, 24)
paw_print(566, 982, 31, -18)
paw_print(472, 966, 28, 20)

# ---------- the cat ----------
# tail curled around the base, striped tip
arc([96, 700, 560, 958], 8, 196, ORANGE, 64)
arc([96, 700, 560, 958], 8, 196, INK, 4)
for a in (150, 172):
    x = 328 + 232 * math.cos(math.radians(a)); y = 829 + 129 * math.sin(math.radians(a))
    line([(x - 8, y - 22), (x + 14, y + 20)], ORANGE_D, 14)
# haunches + body
ell([128, 640, 356, 936], fill=ORANGE, outline=INK, width=8 * S)
ell([392, 640, 620, 936], fill=ORANGE, outline=INK, width=8 * S)
ell([158, 452, 592, 944], fill=ORANGE, outline=INK, width=8 * S)
ell([268, 540, 484, 918], fill=CREAM)                       # chest / belly
for yy in (600, 668, 736):                                 # faint chest stripes
    arc([318, yy, 434, yy + 44], 15, 165, (238, 205, 160), 9)
# body side stripes
for x0, y0 in ((206, 606), (198, 684), (544, 606), (552, 684)):
    line([(x0, y0), (x0 + (30 if x0 < 375 else -30), y0 + 14)], ORANGE_D, 15)
# left front leg, planted neatly; paw at the base
rrect([286, 700, 356, 918], 34, fill=ORANGE, outline=INK, width=7 * S)
ell([452, 884, 566, 944], fill=CREAM, outline=INK, width=7 * S)
for dx in (-20, 20):
    line([(509 + dx, 904), (509 + dx, 928)], INK, 5)
ell([262, 880, 382, 948], fill=CREAM, outline=INK, width=7 * S)
for dx in (-18, 18):
    line([(322 + dx, 906), (322 + dx, 930)], INK, 5)
# right arm raised in a "who, me?" gesture toward the mug
line([(498, 668), (618, 576)], ORANGE, 74)
line([(498, 668), (618, 576)], INK, 4)
# raised paw: cream, pink pads, coffee still dripping off it
ell([580, 512, 690, 622], fill=CREAM, outline=INK, width=8 * S)
ell([612, 560, 660, 606], fill=PINK)                        # main pad
for cx, cy in ((604, 540), (634, 528), (664, 540)):
    ell([cx - 13, cy - 16, cx + 13, cy + 16], fill=PINK)
blob(636, 612, 30, 16, 0.25, 2.0, fill=COFFEE + (210,))     # coffee-soaked paw edge
poly([(626, 620), (648, 620), (637, 672)], fill=COFFEE)    # drip
ell([622, 686, 652, 720], fill=COFFEE)                      # falling droplet

# ears
poly([(212, 268), (196, 84), (356, 168)], fill=ORANGE, outline=INK, width=8 * S)
poly([(538, 268), (554, 84), (394, 168)], fill=ORANGE, outline=INK, width=8 * S)
poly([(232, 232), (224, 130), (314, 180)], fill=PINK)
poly([(518, 232), (526, 130), (436, 180)], fill=PINK)
# head
ell([156, 150, 594, 548], fill=ORANGE, outline=INK, width=9 * S)
ell([238, 356, 512, 548], fill=CREAM)                       # muzzle blaze
# forehead + cheek stripes
for x0 in (308, 360, 412):
    line([(x0, 168), (x0 + (14 if x0 < 375 else -14), 224)], ORANGE_D, 17)
for x0, y0, x1 in ((176, 356, 238), (182, 408, 240), (574, 356, 512), (568, 408, 510)):
    line([(x0, y0), (x1, y0 + 12)], ORANGE_D, 15)
# tilted halo -- innocence, worn slightly crooked
halo = Image.new("RGBA", (340 * S, 130 * S), (0, 0, 0, 0))
hd = ImageDraw.Draw(halo)
hd.ellipse([14 * S, 34 * S, 326 * S, 96 * S], outline=(240, 178, 44, 255), width=17 * S)
hd.ellipse([14 * S, 34 * S, 326 * S, 96 * S], outline=(255, 222, 120, 255), width=7 * S)
halo = halo.rotate(9, resample=Image.BICUBIC, expand=True)
img.paste(halo, (int(375 * S - halo.width / 2), int(46 * S)), halo)
d = ImageDraw.Draw(img, "RGBA")
# raised innocent brows
arc([232, 262, 352, 330], 195, 340, INK, 10)
arc([398, 262, 518, 330], 200, 345, INK, 10)
# huge wide eyes, deadpan stare straight at the viewer
for cx in (292, 458):
    ell([cx - 62, 300, cx + 62, 442], fill=(255, 255, 255), outline=INK, width=8 * S)
    ell([cx - 30, 336, cx + 30, 424], fill=(58, 122, 74))   # green iris
    ell([cx - 15, 352, cx + 15, 408], fill=(26, 18, 14))    # pupil
    ell([cx - 20, 340, cx + 2, 368], fill=(255, 255, 255))  # highlight
    ell([cx + 8, 396, cx + 22, 412], fill=(255, 255, 255, 200))
# nose + tiny flat "not me" mouth
poly([(352, 446), (398, 446), (375, 472)], fill=(232, 110, 120), outline=INK, width=5 * S)
line([(375, 472), (375, 488)], INK, 6)
arc([336, 470, 376, 510], 20, 150, INK, 7)
arc([374, 470, 414, 510], 30, 160, INK, 7)
# whiskers
for x0, y0, x1, y1 in ((238, 452, 96, 424), (240, 478, 100, 486), (246, 502, 128, 542),
                       (512, 452, 654, 424), (510, 478, 650, 486), (504, 502, 622, 542)):
    line([(x0, y0), (x1, y1)], (255, 255, 255), 6)
    line([(x0, y0), (x1, y1)], (120, 84, 58, 120), 2)
# blush
ell([196, 452, 272, 500], fill=(250, 160, 140, 110))
ell([478, 452, 554, 500], fill=(250, 160, 140, 110))

# ---------- the mug, tipped on its side ----------
mug = Image.new("RGBA", (460 * S, 460 * S), (0, 0, 0, 0))
md = ImageDraw.Draw(mug)
# handle on the left of the upright mug (ends up on top once tipped right)
md.arc([84 * S, 182 * S, 238 * S, 338 * S], 90, 270, fill=TEAL_D, width=38 * S)
md.arc([84 * S, 182 * S, 238 * S, 338 * S], 90, 270, fill=TEAL, width=22 * S)
# body
md.rounded_rectangle([150 * S, 96 * S, 400 * S, 404 * S], radius=34 * S,
                     fill=TEAL, outline=INK, width=9 * S)
md.rectangle([150 * S, 300 * S, 400 * S, 348 * S], fill=CREAM)   # cream band
md.line([150 * S, 300 * S, 400 * S, 300 * S], fill=INK, width=5 * S)
md.line([150 * S, 348 * S, 400 * S, 348 * S], fill=INK, width=5 * S)
# a little paw print printed on the mug
design = Image.new("RGBA", (170 * S, 170 * S), (0, 0, 0, 0))
dd = ImageDraw.Draw(design)
c = 85 * S
dd.ellipse([c - 36 * S, c - 4 * S, c + 36 * S, c + 48 * S], fill=CREAM)
for dx, dy in ((-50, -36), (-17, -52), (17, -52), (50, -36)):
    dd.ellipse([c + (dx - 16) * S, c + (dy - 19) * S,
                c + (dx + 16) * S, c + (dy + 19) * S], fill=CREAM)
design = design.rotate(102, resample=Image.BICUBIC, expand=True)
mug.paste(design, (int(275 * S - design.width / 2), int(210 * S - design.height / 2)), design)
md = ImageDraw.Draw(mug)
# open top: rim + dark coffee still inside
md.ellipse([150 * S, 62 * S, 400 * S, 140 * S], fill=(255, 250, 238),
           outline=INK, width=9 * S)
md.ellipse([178 * S, 76 * S, 372 * S, 126 * S], fill=COFFEE_D)
md.ellipse([206 * S, 84 * S, 300 * S, 108 * S], fill=(146, 90, 48))
mug = mug.rotate(-102, resample=Image.BICUBIC, expand=True)   # knocked over, mouth to the right
img.paste(mug, (int(788 * S - mug.width / 2), int(742 * S - mug.height / 2)), mug)
d = ImageDraw.Draw(img, "RGBA")
# last coffee dribbling from the mug's mouth into the puddle
line([(938, 800), (952, 856)], COFFEE, 13)
ell([940, 848, 968, 878], fill=COFFEE)
# foreground lobe of the puddle, spreading toward the viewer
blob(838, 934, 148, 44, 0.14, 5.3, fill=COFFEE, outline=COFFEE_D, width=4 * S)
ell([742, 916, 896, 944], fill=(146, 90, 48, 110))
# faint steam curls over the fresh spill
for x0 in (852, 912):
    pts = [(x0 + 16 * math.sin(t / 9), 716 - t) for t in range(0, 96, 8)]
    line(pts, (255, 255, 255, 150), 8)

out = img.resize((1024, 1024), Image.LANCZOS)
out.save("entry.png", optimize=True)
print("entry.png", out.size)
