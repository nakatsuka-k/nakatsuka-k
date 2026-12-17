"""64x64 pixel-art avatar: jito-me girl, long black hair, blazer, light jirai accents.
Usage: jito.py OUT.png [SIZE] [bg=blue|ink]"""
import sys
import numpy as np
from PIL import Image, ImageDraw

N = 64
C = dict(
    bg=(46, 98, 214), bg2=(38, 84, 190),
    h0=(16, 13, 22), h1=(34, 29, 44), h2=(62, 54, 80), h3=(98, 88, 122),
    s0=(252, 233, 224), s1=(240, 200, 188), s2=(214, 156, 148), sl=(170, 104, 104),
    w0=(255, 248, 248), w1=(214, 206, 222),
    i0=(48, 14, 38), i1=(120, 36, 86), i2=(196, 70, 130), i3=(255, 150, 196),
    lash=(22, 10, 20),
    bl=(255, 176, 196), bl2=(244, 120, 160),
    m=(196, 96, 110),
    j0=(24, 24, 38), j1=(40, 42, 62), j2=(62, 64, 90),
    sh0=(244, 242, 248), sh1=(196, 194, 214),
    r0=(255, 92, 158), r1=(196, 44, 110), r2=(255, 170, 205),
)
bgmode = sys.argv[3] if len(sys.argv) > 3 else "blue"
if bgmode == "ink":
    C["bg"], C["bg2"] = (20, 16, 26), (30, 24, 38)

img = Image.new("RGB", (N, N), C["bg"])
px = img.load()


def mask(fn):
    m = Image.new("1", (N, N), 0)
    fn(ImageDraw.Draw(m))
    return np.array(m, dtype=bool)


def fill(m, col):
    for y, x in zip(*np.nonzero(m)):
        px[int(x), int(y)] = col


def edge(m):
    """pixels of m touching outside m (4-neighbour)"""
    p = np.pad(m, 1)
    inner = p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]
    return m & ~inner


def put(x, y, c):
    if 0 <= x < N and 0 <= y < N:
        px[x, y] = C[c] if isinstance(c, str) else c


# background: subtle dither band at the bottom
for y in range(N):
    for x in range(N):
        if y > 40 and (x + y) % 2 == 0 and (y > 52 or (x * 3 + y) % 7 == 0):
            px[x, y] = C["bg2"]

# ---- back hair (long, behind everything)
back = mask(lambda d: (
    d.ellipse((14, 6, 50, 44), fill=1),
    d.polygon([(14, 26), (50, 26), (54, 64), (10, 64)], fill=1),
))
fill(back, C["h1"])
# inner darker volume
fill(back & mask(lambda d: d.polygon([(18, 34), (46, 34), (48, 64), (16, 64)], fill=1)), C["h0"])
for y, x in zip(*np.nonzero(back)):
    if y > 30 and int(x) % 5 == 0:
        px[int(x), int(y)] = C["h2"] if y < 46 else C["h1"]

# ---- blazer + shirt
body = mask(lambda d: d.polygon([(8, 64), (12, 55), (22, 50), (42, 50), (52, 55), (56, 64)], fill=1))
fill(body, C["j1"])
fill(body & mask(lambda d: d.polygon([(8, 64), (12, 55), (20, 51), (24, 64)], fill=1)), C["j0"])
fill(body & mask(lambda d: d.polygon([(44, 51), (52, 55), (56, 64), (46, 64)], fill=1)), C["j2"])
shirt = mask(lambda d: d.polygon([(25, 50), (39, 50), (32, 62)], fill=1))
fill(shirt, C["sh0"])
for y in range(50, 62):
    put(25 + (y - 50) * 7 // 12, y, "sh1"); put(39 - (y - 50) * 7 // 12, y, "sh1")
# collar points
for (x, y) in [(24, 50), (25, 51), (26, 52), (23, 51), (40, 50), (39, 51), (38, 52), (41, 51)]:
    put(x, y, "sh0")
put(26, 53, "sh1"); put(38, 53, "sh1")
# lapels
for y in range(51, 64):
    off = (y - 51) * 7 // 12
    put(24 + off, y, "j0"); put(40 - off, y, "j0")

# ---- neck
neck = mask(lambda d: d.rectangle((28, 43, 36, 51), fill=1))
fill(neck, C["s1"])
for x in range(28, 37):
    put(x, 44, "s2"); put(x, 45, "s2" if x % 2 else "s1")

# ---- ribbon tie (jirai pink)
for (x, y, c) in [
    (29, 51, "r0"), (30, 51, "r0"), (31, 52, "r1"), (32, 52, "r1"), (33, 52, "r1"), (34, 51, "r0"), (35, 51, "r0"),
    (28, 52, "r0"), (29, 52, "r2"), (30, 52, "r0"), (34, 52, "r0"), (35, 52, "r2"), (36, 52, "r0"),
    (29, 53, "r1"), (30, 53, "r0"), (32, 53, "r1"), (34, 53, "r0"), (35, 53, "r1"),
    (31, 54, "r0"), (33, 54, "r0"), (31, 55, "r1"), (33, 55, "r1"), (30, 56, "r1"), (34, 56, "r1"),
]:
    put(x, y, c)

# ---- face
face = mask(lambda d: d.polygon(
    [(20, 22), (44, 22), (44, 34), (42, 39), (38, 43), (33, 45), (31, 45), (26, 43), (22, 39), (20, 34)], fill=1))
fill(face, C["s0"])
# cheek/jaw shading on the right (light from upper-left)
fill(face & mask(lambda d: d.polygon([(41, 30), (44, 30), (44, 34), (42, 39), (38, 43), (36, 43), (40, 37)], fill=1)), C["s1"])
for (x, y) in zip(*np.nonzero(edge(face))[::-1]):
    if y > 30:
        put(int(x), int(y), "s2")

# ---- eyes (jito-me: flat heavy upper lid covers the top half of the iris)
def eye(cx, flip):
    y_lid = 31
    # white + iris
    for dx in range(-4, 5):
        for y in range(y_lid + 1, 36):
            if dx * flip == -4:
                continue
            if abs(dx) == 4 and y > 33:
                continue
            put(cx + dx, y, "w0")
    for dx in range(-2, 3):
        for y in range(y_lid + 1, 36):
            c = "i1"
            if y >= 34: c = "i2"
            if y == 35 and abs(dx) <= 1: c = "i3"
            if abs(dx) <= 1 and y <= 33: c = "i0"
            put(cx + dx, y, c)
    put(cx - 4 * flip, 32, "w1")
    put(cx + 1 * flip, 32, "w0")   # highlight
    # heavy flat lid, slight droop toward the outer corner
    for dx in range(-5, 6):
        if dx * flip < -3:
            continue          # keep the inner corners apart (no unibrow)
        put(cx + dx, y_lid, "lash")
        if -1 <= dx * flip <= 5:
            put(cx + dx, y_lid - 1, "lash")
    put(cx - 4 * flip, y_lid + 1, "s2")
    put(cx + 6 * flip, y_lid + 1, "lash")       # outer flick, pointing down = sleepy
    put(cx + 5 * flip, y_lid + 1, "lash")
    # lid crease above
    for dx in range(-2, 3):
        put(cx + dx, y_lid - 3, "s1")
    # lower lash
    for dx in range(-3, 4):
        put(cx + dx, 36, "s2")
    put(cx + 4 * flip, 36, "lash")
    # jirai pink under-eye (namidabukuro)
    for dx in range(-3, 4):
        put(cx + dx, 37, "bl" if abs(dx) < 3 else "s1")
    for dx in range(-2, 3, 2):
        put(cx + dx + flip, 38, "s1")


eye(26, -1)
eye(38, 1)


# nose + mouth (small flat line)
put(32, 39, "s2")
for x in range(31, 34): put(x, 42, "m")
put(30, 42, "s2"); put(34, 42, "s2")

# ---- bangs + side locks
bangs = mask(lambda d: (
    d.polygon([(16, 14), (24, 8), (34, 7), (44, 10), (49, 18), (48, 26), (45, 26), (44, 23), (42, 27), (40, 24),
               (37, 27), (35, 23), (32, 25), (29, 23), (27, 27), (25, 24), (22, 27), (20, 23), (18, 26), (16, 22)], fill=1),
    # side locks framing the face
    d.polygon([(16, 20), (21, 22), (21, 34), (20, 44), (17, 52), (15, 44), (15, 30)], fill=1),
    d.polygon([(48, 20), (43, 22), (43, 34), (44, 44), (47, 52), (49, 44), (49, 30)], fill=1),
))
fill(bangs, C["h1"])
# shading: vertical strand lines toward the tips, soft lit band on top
for y, x in zip(*np.nonzero(bangs)):
    x, y = int(x), int(y)
    if y >= 19 and x % 4 == 2:
        px[x, y] = C["h0"]
    elif 10 <= y <= 15 and (x + y) % 2 == 0 and 18 < x < 47:
        px[x, y] = C["h2"]
# angel ring: thin arc, broken by strands
for x in range(21, 46):
    t = (x - 33) / 12
    y = round(13 + 3 * t * t)
    if bangs[y, x] and x not in (27, 38):
        put(x, y, "h3" if abs(x - 33) < 9 else "h2")
        put(x, y + 1, "h2")
# outline everything hairy with the darkest tone
for m in (bangs, back):
    for y, x in zip(*np.nonzero(edge(m))):
        px[int(x), int(y)] = C["h0"]

# ---- hair accessory: small black-and-pink ribbon on the left
bow = ["RR...RR", "RKR.RKR", "RKKRKKR", "RKR.RKR", "RR...RR"]
for j, row in enumerate(bow):
    for i, ch in enumerate(row):
        if ch == "R": put(13 + i, 12 + j, "r0")
        if ch == "K": put(13 + i, 12 + j, "j0")
put(16, 14, "r1")

out = sys.argv[1]
size = int(sys.argv[2]) if len(sys.argv) > 2 else 512
img.resize((size, size), Image.NEAREST).save(out)
