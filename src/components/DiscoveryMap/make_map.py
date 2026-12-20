"""Draws the pixel landscape of the Discovery map (map.png) and the little walking cube (cube.png).

    uv run --no-project --with pillow python make_map.py

Units = pixels of the small picture (352 x 224); index.js uses the same numbers as its viewBox.
If you move a station here (STATIONS), move it in index.js as well.
"""
import random
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
W, H = 352, 224
GRASS, GRASS2, GRASS3 = "#a9d15c", "#9cc64e", "#8dba40"
SAND, SAND2 = "#f1dfae", "#dcc48a"
ROAD, ROAD2 = "#efd9a4", "#c9a866"
SEA, SEA2, SEA3 = "#5fb3dc", "#79c4e6", "#4b9fca"
INK = "#22303f"
NAVY, BLUE, LIME, TURQ = "#023773", "#1f6ab8", "#85b918", "#1f9c7c"
WALL, WALL2 = "#fbf6ea", "#ddd3bd"
STATIONS = dict(core=(58, 178), sign=(112, 196), elec=(52, 112), inf=(60, 48), fluo=(138, 62), light=(234, 92), galvo=(206, 34), qbox=(158, 146), holo=(224, 176), xiao=(312, 52), smear=(314, 150))

rnd = random.Random(7)
im = Image.new("RGB", (W, H), GRASS)
d = ImageDraw.Draw(im)
px = im.putpixel


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def box(x, y, w, h, fill, line=INK):
    d.rectangle((x, y, x + w - 1, y + h - 1), fill=fill, outline=line)


def poly(p, fill, line=INK):
    d.polygon(p, fill=fill, outline=line)


# -- sea with a ragged coast and two islands ------------------------------------------------------------------------
def coast(y):
    return 262 + [0, 1, 3, 4, 4, 3, 1, 0, -2, -3, -3, -1, 0, 2, 3, 5, 6, 5, 3, 1, 0, -2, -4, -5, -5, -3, -1, 1][(y // 4) % 28]


for y in range(H):
    c = int(coast(y))
    d.line((c - 7, y, W, y), fill=SAND); d.line((c - 8, y, c - 8, y), fill=SAND2); d.line((c, y, W, y), fill=SEA2); d.line((c + 3, y, W, y), fill=SEA)
for cx, cy, rx, ry in ((312, 56, 27, 20), (314, 154, 27, 19)):
    for k, col in ((5, SEA2), (2, SAND2), (1, SAND), (-5, GRASS3), (-6, GRASS)):
        d.ellipse((cx - rx - k, cy - ry - k, cx + rx + k, cy + ry + k), fill=col)
for _ in range(150):
    x, y = rnd.randrange(270, W - 8), rnd.randrange(4, H - 3)
    if all(im.getpixel((x + i, y)) == rgb(SEA) for i in range(7)):
        d.line((x, y, x + 2, y), fill=SEA2); d.line((x + 3, y + 1, x + 5, y + 1), fill=rnd.choice((SEA2, SEA3)))

# -- grass ----------------------------------------------------------------------------------------------------------
for _ in range(900):
    x, y = rnd.randrange(1, 252), rnd.randrange(1, H - 2)
    if im.getpixel((x, y)) == rgb(GRASS):
        c = rnd.choice((GRASS2, GRASS2, GRASS3)); px((x, y), rgb(c)); px((x + 1, y - 1), rgb(c)); px((x + 2, y), rgb(c))


# -- roads ----------------------------------------------------------------------------------------------------------
S = STATIONS
ROUTES = [[S["core"], (58, 150), (52, 134), S["elec"]], [S["elec"], (52, 84), (60, 70), S["inf"]], [S["inf"], (92, 52), (106, 66), S["fluo"]], [S["fluo"], (164, 74), (186, 90), (212, 98), S["light"]],
          [S["core"], (94, 182), (124, 166), S["qbox"]], [S["qbox"], (186, 160), (204, 176), S["holo"]], [(94, 182), S["sign"]], [(164, 74), (180, 58), (194, 44), S["galvo"]]]


def road(pts, w, col):
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
        for i in range(n + 1):
            x, y = x0 + (x1 - x0) * i / n, y0 + 6 + (y1 - y0) * i / n
            d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=col)


for r in ROUTES:
    road(r, 9, ROAD2)
for r in ROUTES:
    road(r, 7, ROAD)
for r in ROUTES:
    for (x0, y0), (x1, y1) in zip(r[:-1], r[1:]):
        for _ in range(5):
            t = rnd.random(); x, y = int(x0 + (x1 - x0) * t + rnd.randint(-2, 2)), int(y0 + 6 + (y1 - y0) * t + rnd.randint(-2, 2))
            if im.getpixel((x, y)) == rgb(ROAD):
                px((x, y), rgb(SAND2))


def ferry(a, b):
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1])) / 5)
    for i in range(n + 1):
        x, y = round(a[0] + (b[0] - a[0]) * i / n), round(a[1] + (b[1] - a[1]) * i / n)
        d.rectangle((x, y, x + 1, y + 1), fill="#ffffff")


ferry((262, 92), (288, 68)); ferry((262, 100), (290, 140))


# -- plants and stones ----------------------------------------------------------------------------------------------
def tree(x, y, k=0):
    """Foot of the trunk at (x, y)."""
    g = (("#3f8a3a", "#2f6d31", "#5fa84a"), ("#2f7d55", "#235f43", "#4c9c6d"))[k]
    d.ellipse((x - 6, y - 1, x + 5, y + 2), fill=GRASS3)
    d.rectangle((x - 1, y - 4, x + 1, y), fill="#7a5532", outline=INK)
    if k == 0:
        d.ellipse((x - 6, y - 15, x + 6, y - 3), fill=g[0], outline=INK); d.ellipse((x - 4, y - 13, x + 1, y - 9), fill=g[2]); d.arc((x - 5, y - 14, x + 5, y - 4), 20, 110, fill=g[1])
    else:
        poly([(x, y - 18), (x - 5, y - 10), (x + 5, y - 10)], g[2]); poly([(x, y - 13), (x - 6, y - 4), (x + 6, y - 4)], g[0]); d.line((x - 3, y - 6, x - 1, y - 6), fill=g[2])


def flower(x, y, c):
    for i, j in ((0, -1), (-1, 0), (1, 0), (0, 1)):
        px((x + i, y + j), rgb(c))
    px((x, y), rgb("#fff3b0"))


def rock(x, y, w, h, snow=True):
    """A mountain, foot line at y."""
    poly([(x - w, y), (x - w * 0.35, y - h * 0.62), (x, y - h), (x + w * 0.3, y - h * 0.7), (x + w, y)], "#a89a8c"); poly([(x, y - h), (x + w * 0.3, y - h * 0.7), (x + w, y), (x + w * 0.1, y), (x + w * 0.16, y - h * 0.45)], "#84786d", "#84786d")
    d.line([(x - w, y), (x - w * 0.35, y - h * 0.62), (x, y - h), (x + w * 0.3, y - h * 0.7), (x + w, y), (x - w, y)], fill=INK)
    if snow:
        poly([(x, y - h), (x - w * 0.2, y - h * 0.79), (x - w * 0.06, y - h * 0.74), (x + w * 0.05, y - h * 0.8), (x + w * 0.2, y - h * 0.79)], "#ffffff")


def shade(x, y, w):
    d.ellipse((x - w, y - 2, x + w, y + 3), fill=GRASS3)


items = []                                                   # (foot line, function): what stands further back is drawn first
def put(y, fn, *a):
    items.append((y, fn, a))


# -- the stations ---------------------------------------------------------------------------------------------------
def house(x, y, roof, w=20, h=11, chim=False):
    if chim:
        box(x + w // 2 - 7, y - h - 13, 4, 8, "#b86b4b")
    box(x - w // 2, y - h, w, h, WALL); d.line((x - w // 2 + 1, y - 2, x + w // 2 - 2, y - 2), fill=WALL2)
    poly([(x - w // 2 - 3, y - h), (x - w // 2 + 3, y - h - 9), (x + w // 2 - 4, y - h - 9), (x + w // 2 + 2, y - h)], roof)
    box(x - 2, y - 7, 5, 7, "#7a5532"); box(x - w // 2 + 3, y - 8, 4, 4, "#bfe6f7"); box(x + w // 2 - 7, y - 8, 4, 4, "#bfe6f7")


def st_core(x, y):
    """The start: a small town and a magnifying glass on the roof."""
    shade(x, y, 28); house(x - 15, y - 5, "#c8573d", 15, 9); house(x + 17, y - 4, BLUE, 15, 9, True); house(x, y, LIME, 22, 12)
    d.ellipse((x - 6, y - 35, x + 5, y - 24), fill="#d6f0fb", outline=INK); d.ellipse((x - 5, y - 34, x + 4, y - 25), outline=NAVY); d.line((x + 4, y - 25, x + 9, y - 20), fill=INK, width=3); d.line((x - 3, y - 31, x - 2, y - 32), fill="#ffffff")


def st_sign(x, y):
    box(x - 1, y - 13, 3, 13, "#7a5532"); poly([(x - 10, y - 16), (x + 7, y - 16), (x + 11, y - 12), (x + 7, y - 8), (x - 10, y - 8)], "#e0b878"); d.line((x - 7, y - 13, x + 4, y - 13), fill="#8a6335"); d.line((x - 7, y - 11, x + 1, y - 11), fill="#8a6335")


def st_elec(x, y):
    """Power station with a wind wheel."""
    shade(x, y, 20); box(x - 14, y - 13, 24, 13, "#d9dee4"); box(x - 16, y - 16, 28, 4, TURQ); box(x - 11, y - 10, 5, 4, "#ffe27a"); box(x - 4, y - 10, 5, 4, "#ffe27a"); box(x + 3, y - 8, 5, 8, "#5d6673")
    poly([(x - 9, y - 30), (x - 14, y - 22), (x - 10, y - 22), (x - 12, y - 17), (x - 5, y - 25), (x - 9, y - 25), (x - 6, y - 30)], "#ffd23f")
    d.line((x + 18, y, x + 18, y - 26), fill=INK, width=3); d.line((x + 18, y, x + 18, y - 26), fill="#f4f6f8"); d.line((x + 18, y - 27, x + 18, y - 39), fill=INK, width=2); d.line((x + 18, y - 27, x + 28, y - 21), fill=INK, width=2); d.line((x + 18, y - 27, x + 8, y - 21), fill=INK, width=2); box(x + 17, y - 29, 4, 4, "#ffffff")


def st_inf(x, y):
    """Observatory."""
    shade(x, y, 18); box(x - 14, y - 12, 28, 12, WALL); d.line((x - 13, y - 2, x + 12, y - 2), fill=WALL2); d.pieslice((x - 13, y - 26, x + 12, y - 1), 180, 360, fill="#8fa3b8", outline=INK); d.arc((x - 11, y - 24, x + 8, y - 3), 190, 260, fill="#c9d6e3")
    poly([(x - 1, y - 17), (x + 13, y - 31), (x + 18, y - 27), (x + 5, y - 13)], NAVY); poly([(x + 13, y - 31), (x + 15, y - 33), (x + 20, y - 28), (x + 18, y - 27)], "#bfe6f7"); box(x - 3, y - 7, 6, 7, "#7a5532")


def mushroom(x, y, c, s=1):
    d.rectangle((x - 1, y - 4 * s, x + 1, y), fill="#fdf6df", outline=INK); d.pieslice((x - 5 * s, y - 10 * s, x + 5 * s, y), 180, 360, fill=c, outline=INK); px((x - 2 * s, y - 7 * s), rgb("#ffffff")); px((x + 1, y - 8 * s), rgb("#ffffff"))


def st_fluo(x, y):
    """Dark wood with glowing mushrooms."""
    d.ellipse((x - 23, y - 22, x + 23, y + 5), fill="#2b4a3e", outline=INK); d.ellipse((x - 17, y - 14, x + 17, y + 2), fill="#35604c")
    mushroom(x - 11, y - 1, "#7dff6a"); mushroom(x + 12, y - 2, "#ff8a5c"); mushroom(x, y, "#4df0c8", 2)
    for i, j in ((-17, -10), (-6, -17), (8, -18), (18, -9), (-2, -22)):
        px((x + i, y + j), rgb("#d8ff8a"))


def st_light(x, y):
    """Lighthouse whose beam is a thin sheet."""
    poly([(x + 1, y - 39), (x + 46, y - 60), (x + 46, y - 56), (x + 1, y - 36)], "#fff6bf", "#fff6bf")
    d.ellipse((x - 13, y - 3, x + 14, y + 4), fill="#a89a8c", outline=INK); poly([(x - 7, y), (x - 4, y - 31), (x + 5, y - 31), (x + 8, y)], "#ffffff")
    for k in (0, 1):
        t = 7 + 13 * k; a = 7 - 3 * t / 31; b = 7 - 3 * (t + 6) / 31; poly([(x - a, y - t), (x - b, y - t - 6), (x + b + 1, y - t - 6), (x + a + 1, y - t)], "#d8433a")
    box(x - 5, y - 34, 12, 4, "#5d6673"); box(x - 3, y - 41, 8, 8, "#ffe27a"); poly([(x - 5, y - 41), (x + 1, y - 47), (x + 7, y - 41)], "#d8433a")


def st_galvo(x, y):
    """Two small turning mirrors on posts and a zigzag beam."""
    shade(x, y, 16); box(x - 13, y - 5, 27, 5, "#5d6673")
    d.line([(x - 18, y - 22), (x - 7, y - 10), (x + 6, y - 22), (x + 20, y - 12)], fill="#ff5a4a", width=2)
    poly([(x - 11, y - 8), (x - 4, y - 13), (x - 2, y - 10), (x - 9, y - 5)], "#bfe6f7"); poly([(x + 1, y - 25), (x + 10, y - 23), (x + 9, y - 19), (x + 1, y - 21)], "#bfe6f7"); d.line((x + 6, y - 20, x + 6, y - 6), fill=INK, width=2)


def crystal(x, y, w, h, c, c2):
    poly([(x - w, y), (x - w, y - h * 0.65), (x, y - h), (x + w, y - h * 0.65), (x + w, y)], c); poly([(x, y), (x, y - h), (x + w, y - h * 0.65), (x + w, y)], c2); d.line((x - w + 2, y - h * 0.6, x - w + 2, y - 3), fill="#ffffff")


def st_qbox(x, y):
    """Cave in the mountain with large crystals."""
    rock(x - 12, y, 26, 40); rock(x + 16, y, 22, 31, False); d.pieslice((x - 13, y - 18, x + 9, y + 8), 180, 360, fill="#1b2130", outline=INK); d.line((x - 13, y, x + 34, y), fill=INK)
    crystal(x - 6, y, 3, 12, "#b3f5d6", "#5fd6a4"); crystal(x + 3, y, 3, 9, "#e3c6ff", "#b188ea"); crystal(x + 18, y + 2, 5, 22, "#8ef0c4", "#34b98a"); crystal(x + 27, y + 2, 4, 14, "#d9b8ff", "#a678e6"); crystal(x - 22, y + 2, 4, 15, "#a7e4ff", "#4fb2e0")


def st_holo(x, y):
    """Tent with rings floating above."""
    shade(x, y, 18); poly([(x - 16, y), (x, y - 19), (x + 16, y)], "#8a5bc0"); poly([(x - 4, y), (x, y - 12), (x + 4, y)], "#22303f"); d.line((x, y - 19, x, y - 24), fill=INK)
    for r, c in ((12, "#b5f3ff"), (8, "#7ee3f7"), (4, "#ffffff")):
        d.ellipse((x - r, y - 31 - r // 2, x + r, y - 31 + r // 2), outline=c)


def st_xiao(x, y):
    """Hut on the island with a palm tree and a small microscope on the roof."""
    shade(x, y, 16); house(x - 3, y, "#f0a43a", 20, 10); box(x - 8, y - 21, 11, 3, "#5d6673"); box(x - 4, y - 29, 4, 9, "#5d6673"); box(x - 5, y - 31, 6, 3, "#aab1ba")
    d.line([(x + 15, y), (x + 16, y - 8), (x + 18, y - 15)], fill="#7a5532", width=2)
    for a in ((-7, 2), (-6, -4), (0, -6), (6, -3), (7, 3)):
        d.line((x + 18, y - 16, x + 18 + a[0], y - 16 + a[1]), fill="#2f8f4e", width=2)


def st_smear(x, y):
    """Building site: still a preview."""
    shade(x, y, 16); box(x - 13, y - 13, 22, 13, "#f7f2e4"); d.line((x - 13, y - 13, x - 13, y - 23), fill="#a0743f", width=2); d.line((x + 8, y - 13, x + 8, y - 23), fill="#a0743f", width=2); d.line((x - 15, y - 20, x + 10, y - 20), fill="#a0743f", width=2); d.line((x - 13, y - 13, x + 8, y - 23), fill="#a0743f")
    d.rectangle((x - 10, y - 9, x + 5, y - 5), fill="#d7263d", outline=INK); poly([(x + 12, y), (x + 16, y - 9), (x + 20, y)], "#f0872a"); d.line((x + 14, y - 4, x + 18, y - 4), fill="#ffffff")


for k, f in dict(core=st_core, sign=st_sign, elec=st_elec, inf=st_inf, fluo=st_fluo, light=st_light, galvo=st_galvo, qbox=st_qbox, holo=st_holo, xiao=st_xiao, smear=st_smear).items():
    put(S[k][1], f, *S[k])
for x, y, w, h in ((14, 36, 20, 30), (26, 24, 18, 20), (110, 24, 22, 26), (134, 20, 18, 18)):
    put(y, rock, x, y, w, h)

# trees where nothing else stands: rim of the map and small woods; labels and roads stay free
FREE = [(x - 34, y - 46, x + 34, y + 24) for x, y in S.values()]
road_px = {(x, y) for x in range(W) for y in range(H) if im.getpixel((x, y)) in (rgb(ROAD), rgb(ROAD2), rgb(SAND2))}
spots = []
for _ in range(1500):
    x, y = rnd.randrange(7, 246), rnd.randrange(20, H - 3)
    if any(a < x < c and b < y < e for a, b, c, e in FREE) or any(abs(x - a) < 11 and abs(y - b) < 8 for a, b in spots) or any((x + i, y + j) in road_px for i in range(-7, 8, 2) for j in range(-16, 4, 2)):
        continue
    if any(abs(x - a) < w + 6 and b - h < y < b + 6 for a, b, w, h in ((14, 36, 20, 30), (26, 24, 18, 20), (110, 24, 22, 26), (134, 20, 18, 18))):
        continue
    spots.append((x, y)); put(y, tree, x, y, int(y < 100 and rnd.random() < 0.8))
for _ in range(70):
    x, y = rnd.randrange(6, 246), rnd.randrange(8, H - 6)
    if im.getpixel((x, y)) in (rgb(GRASS), rgb(GRASS2)) and not any((x + i, y + j) in road_px for i in (-2, 0, 2) for j in (-2, 0, 2)):
        flower(x, y, rnd.choice(("#ffffff", "#ffd23f", "#f28bb1", "#ffffff")))
for y, fn, a in sorted(items, key=lambda t: t[0]):
    fn(*a)

im.quantize(96, dither=Image.Dither.NONE).save(HERE / "map.png", optimize=True)

# -- the cube that walks from station to station ----------------------------------------------------------------------
CUBE = """
...kkkkkkkk...
..kggggggggk..
.kkkkkkkkkkkk.
.kwwwwwwwwwwk.
.kwbbwwwwbbwk.
.kwbbwwwwbbwk.
.kwwwwwwwwwwk.
.kwpwbbbbwpwk.
.kwwwwwwwwwwk.
.kkkkkkkkkkkk.
...kk....kk...
..kkk...kkk...
"""
rows = CUBE.split(); c = Image.new("RGBA", (14, 12), (0, 0, 0, 0)); col = dict(k=INK, g=LIME, w="#f4f6f8", b=NAVY, p="#f6b3b3")
for j, r in enumerate(rows):
    for i, ch in enumerate(r):
        if ch in col:
            c.putpixel((i, j), rgb(col[ch]) + (255,))
c.save(HERE / "cube.png", optimize=True)
print(im.size, (HERE / "map.png").stat().st_size, "bytes")
