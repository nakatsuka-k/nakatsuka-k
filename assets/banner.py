"""Profile README banner in the avatar's palette. Usage: banner.py OUT.png AVATAR.png"""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 256
BG = (13, 15, 22)                 # blazer black
BLUE = (4, 138, 253)              # avatar background
WHITE, DIM = (242, 244, 250), (128, 136, 156)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
# faint grid, like a sheet of graph paper
for x in range(0, W, 32):
    d.line((x, 0, x, H), fill=(19, 22, 31))
for y in range(0, H, 32):
    d.line((0, y, W, y), fill=(19, 22, 31))
d.rectangle((0, H - 6, W, H), fill=BLUE)

# avatar, cropped to the face and framed in blue
av = Image.open(sys.argv[2]).convert("RGB")
s = av.width
av = av.crop((int(s * .20), int(s * .10), int(s * .80), int(s * .70))).resize((196, 196), Image.LANCZOS)
d.rectangle((42, 22, 42 + 196 + 7, 22 + 196 + 7), fill=BLUE)
img.paste(av, (46, 26))

mono = "/System/Library/Fonts/SFNSMono.ttf"
f1 = ImageFont.truetype(mono, 64)
f2 = ImageFont.truetype(mono, 26)
x0 = 300
d.text((x0, 46), "nakatsuka-k", font=f1, fill=WHITE)
line = "$ one picture -> something that moves"
d.text((x0, 134), line, font=f2, fill=BLUE)
d.text((x0, 178), "  mabataki · liven · cloudflare · gpu infra", font=f2, fill=DIM)
tw = d.textlength(line, font=f2)
d.rectangle((x0 + tw + 10, 136, x0 + tw + 24, 164), fill=WHITE)
img.save(sys.argv[1])
