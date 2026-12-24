# contact sheet: py sheet.py out.jpg columns img...
import sys, pathlib
from PIL import Image, ImageDraw
out, c, fs = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
W, H = 1800//c, int(1800//c*9/16) if 'stills' in fs[0] else 1800//c
s = Image.new('RGB', (W*c, H*-(-len(fs)//c)), 'black'); d = ImageDraw.Draw(s)
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGB'); im.thumbnail((W, H)); x, y = i%c*W, i//c*H
    s.paste(im, (x, y)); d.rectangle((x, y, x+150, y+14), fill='black'); d.text((x+3, y+1), pathlib.Path(f).stem, fill='yellow')
s.save(out, quality=88)
