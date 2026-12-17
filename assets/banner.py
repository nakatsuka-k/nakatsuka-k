"""Profile README banner in the avatar's palette. Usage: banner.py OUT.png"""
import sys
from PIL import Image, ImageDraw, ImageFont

S = 4                      # pixel scale
W, H = 320, 64             # logical pixels -> 1280x256
BG, BG2 = (14, 11, 16), (24, 18, 27)
PINK, PALE, DIM = (255, 79, 154), (255, 214, 230), (120, 90, 112)

img = Image.new("RGB", (W, H), BG)
px = img.load()
for y in range(H):
    for x in range(W):
        if (x + y) % 2 == 0 and (y < 4 or y >= H - 4 or (x * 7 + y * 3) % 23 == 0):
            px[x, y] = BG2

# avatar eye at the left, logical 40px -> scaled into the strip
eye = Image.open(sys.argv[2]).convert("RGB").resize((40, 40), Image.NEAREST)
img.paste(eye, (14, 12))

big = img.resize((W * S, H * S), Image.NEAREST)
d = ImageDraw.Draw(big)
mono = "/System/Library/Fonts/SFNSMono.ttf"
f1 = ImageFont.truetype(mono, 64)
f2 = ImageFont.truetype(mono, 26)
x0 = 78 * S
d.text((x0, 58), "nakatsuka-k", font=f1, fill=PALE)
d.text((x0, 140), "$ one picture -> something that moves", font=f2, fill=PINK)
d.text((x0, 180), "  mabataki · liven · cloudflare · gpu infra", font=f2, fill=DIM)
# block cursor after the prompt line
tw = d.textlength("$ one picture -> something that moves", font=f2)
d.rectangle((x0 + tw + 10, 142, x0 + tw + 24, 170), fill=PALE)
big.save(sys.argv[1])
