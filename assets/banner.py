"""Profile README banner in the avatar's palette. Usage: banner.py OUT.png AVATAR_64px_source.png"""
import sys
from PIL import Image, ImageDraw, ImageFont

S = 4                      # pixel scale
W, H = 320, 64             # logical pixels -> 1280x256
BG, BG2 = (20, 16, 26), (30, 24, 38)
PINK, PALE, DIM = (255, 120, 176), (255, 222, 234), (130, 112, 140)

img = Image.new("RGB", (W, H), BG)
px = img.load()
for y in range(H):
    for x in range(W):
        if (x + y) % 2 == 0 and (y < 3 or y >= H - 3 or (x * 7 + y * 3) % 23 == 0):
            px[x, y] = BG2

# avatar face, 1:1 logical pixels, framed
av = Image.open(sys.argv[2]).convert("RGB").resize((64, 64), Image.NEAREST).crop((8, 4, 56, 52))
img.paste(av, (14, 8))
d0 = ImageDraw.Draw(img)
d0.rectangle((13, 7, 62, 56), outline=PINK)

big = img.resize((W * S, H * S), Image.NEAREST)
d = ImageDraw.Draw(big)
mono = "/System/Library/Fonts/SFNSMono.ttf"
f1 = ImageFont.truetype(mono, 64)
f2 = ImageFont.truetype(mono, 26)
x0 = 80 * S
d.text((x0, 50), "nakatsuka-k", font=f1, fill=PALE)
line = "$ one picture -> something that moves"
d.text((x0, 136), line, font=f2, fill=PINK)
d.text((x0, 178), "  mabataki · liven · cloudflare · gpu infra", font=f2, fill=DIM)
tw = d.textlength(line, font=f2)
d.rectangle((x0 + tw + 10, 138, x0 + tw + 24, 166), fill=PALE)
big.save(sys.argv[1])
