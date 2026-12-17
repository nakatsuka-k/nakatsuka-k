"""Pixel-art avatar: one half-lidded jirai-style eye on near-black. Usage: eye.py OUT.png [SIZE]"""
import sys, math
from PIL import Image

N = 40
BG = (14, 11, 16)
BG2 = (24, 18, 27)
LINE = (255, 214, 230)     # pale pink lid / lashes
WHITE = (238, 228, 235)
WSHADE = (196, 180, 196)
IRIS = (255, 79, 154)
IRIS_D = (170, 34, 98)
PUPIL = (20, 8, 16)
HI = (255, 255, 255)
BLUSH = (150, 46, 96)
TEAR = (186, 226, 255)
RIBBON = (255, 79, 154)
RIBBON_D = (170, 34, 98)

img = Image.new("RGB", (N, N), BG)
px = img.load()

def put(x, y, c):
    if 0 <= x < N and 0 <= y < N:
        px[x, y] = c

# 2x2 checker dither vignette in the corners
cx0, cy0 = N / 2, N / 2
for y in range(N):
    for x in range(N):
        r = math.hypot(x - cx0, y - cy0)
        if r < 15 and (x + y) % 2 == 0:
            put(x, y, BG2)

# eye: almond between two parabolas, upper lid flatter/lower (half-lidded)
ex, ey, hw = 20, 21, 13
def upper(x):
    t = (x - ex) / hw
    return ey - 5.0 * (1 - t * t) + 1.2 * t   # slight droop to the outer corner
def lower(x):
    t = (x - ex) / hw
    return ey + 4.0 * (1 - t * t)

for x in range(ex - hw, ex + hw + 1):
    u, l = upper(x), lower(x)
    for y in range(N):
        if u < y < l:
            put(x, y, WHITE)
    # shadow under the lid
    for y in range(N):
        if u < y <= u + 1.0 and y < l:
            put(x, y, WSHADE)

# iris + pupil, clipped by lids, looking slightly down-left
ix, iy, ir = 18, 22, 5.2
for y in range(N):
    for x in range(N):
        d = math.hypot(x - ix, y - iy)
        if d <= ir and upper(x) < y < lower(x):
            c = IRIS if y > iy - 1 else IRIS_D
            if d > ir - 1.1:
                c = IRIS_D
            if d <= 2.4:
                c = PUPIL
            put(x, y, c)
for (hx,hy) in [(19,19),(20,19),(19,20),(20,20)]: put(hx,hy,HI)
put(16, 24, (255, 190, 215)); put(17, 24, (255, 190, 215))

# heavy upper liner (2px) with a wing at the outer corner
for x in range(ex - hw - 1, ex + hw + 1):
    y = round(upper(x))
    put(x, y, LINE); put(x, y - 1, LINE)
for i in range(4):  # wing
    put(ex + hw + 1 + i, round(upper(ex + hw)) - 1 - i // 2, LINE)
    put(ex + hw + 1 + i, round(upper(ex + hw)) - i // 2, LINE)
# pink eyeshadow above the liner, fading out by dither
for x in range(ex - hw + 1, ex + hw + 2):
    top = round(upper(x)) - 2
    for k in range(0, 3):
        y = top - k
        if k == 0 or (x + y) % 2 == 0:
            if px[x, y] in (BG, BG2):
                put(x, y, (120, 36, 80) if k == 0 else (78, 22, 52))
# lashes: lean outward from the centre, longer toward the outer corner
for x0, ln, lean in [(10, 3, -1), (14, 3, -1), (24, 4, 1), (28, 5, 1), (31, 5, 1)]:
    y0 = round(upper(x0)) - 2
    for k in range(ln):
        put(x0 + lean * ((k + 1) // 2), y0 - k, LINE)
# lower line: thin, fading at both ends
for x in range(ex - hw + 3, ex + hw - 1):
    put(x, round(lower(x)), (200, 130, 170) if abs(x - ex) < 8 else (120, 80, 110))
# jirai under-eye blush: light dither only, sitting under the iris
for y in range(27, 31):
    for x in range(8, 33):
        e = ((x - 19) / 10.5) ** 2 + ((y - 28.6) / 1.9) ** 2
        if e < 1 and px[x, y] in (BG, BG2) and (x + y) % 2 == 0:
            put(x, y, BLUSH)
# tear droplet from the inner corner
for (x, y) in [(8, 25), (8, 26), (7, 27), (8, 27), (7, 28), (8, 28), (9, 28), (7, 29), (8, 29), (9, 29), (8, 30)]:
    put(x, y, TEAR)
put(8, 28, HI)

# small ribbon top-right
rb = [
    "R..R",
    "RRRR",
    ".DD.",
    "R..R",
]
rx, ry = 29, 6
bow = ["RR...RR", "RRR.RRR", "RRRDRRR", "RR.D.RR", "...D...", "..D.D.."]
for j, row in enumerate(bow):
    for i, ch in enumerate(row):
        if ch == "R": put(rx + i - 3, ry + j, RIBBON)
        if ch == "D": put(rx + i - 3, ry + j, RIBBON_D)

out = sys.argv[1]
size = int(sys.argv[2]) if len(sys.argv) > 2 else 480
img.resize((size, size), Image.NEAREST).save(out)
